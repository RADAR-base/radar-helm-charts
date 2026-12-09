"""Generate Kafka Connect source offsets for a Lenses S3 source so that it skips every
file uploaded before a given time.

Usage: seed-offsets.py <connector.json> <timestamp> [initial-offsets.json]

  <connector.json>        the connector config ({"name":..., "config": {...}} or the bare config)
  <timestamp>             ISO 8601 time, e.g. 2026-11-30T00:00:00Z
  [initial-offsets.json]  optional explicit offsets ({"offsets": [...]}); these win over
                          generated ones for the same partition

Prints {"offsets": [...]} for the Connect `PATCH /connectors/<name>/offsets` API.

The bucket is listed once and every file is assigned to the source partition (directory)
that the connector's partition discovery will create for it, mirroring
`connect.s3.source.partition.search.recurse.levels` and `...partition.search.excludes`.
Each partition is seeded at its newest file (`LastModified` ordering) or its highest key
(`AlphaNumeric` ordering) among the files last modified before the timestamp. Partitions
without such a file are left out, so they are read from the beginning. Only static
credentials are supported (`connect.s3.aws.auth.mode: Credentials`, or AWS_ACCESS_KEY_ID /
AWS_SECRET_ACCESS_KEY / AWS_SESSION_TOKEN in the environment).

Uses only the Python standard library, since the Kafka Connect image has no AWS SDK.
"""
import datetime
import hashlib
import hmac
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

NS = "{http://s3.amazonaws.com/doc/2006-03-01/}"
# Index of the last record read from the seeded file. On start the connector re-opens that
# file and skips records up to and including this one; a line past the end of the file
# fails the task (NoSuchElementException), and the record count is unknown without reading
# the file. "0" is exact for files holding one record each (such as Empatica uploads); for
# files with more records, the rest of each seeded file is sent once more.
LAST_LINE = "0"


def log(msg):
    print(msg, file=sys.stderr)


def parse_time(value):
    t = datetime.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    if t.tzinfo is None:
        t = t.replace(tzinfo=datetime.timezone.utc)
    return t


def csv(value):
    return [x.strip() for x in (value or "").split(",") if x.strip()]


class S3:
    def __init__(self, cfg):
        mode = cfg.get("connect.s3.aws.auth.mode", "Default").lower()
        if mode == "credentials":
            self.ak = cfg["connect.s3.aws.access.key"]
            self.sk = cfg["connect.s3.aws.secret.key"]
            self.token = None
        elif os.environ.get("AWS_ACCESS_KEY_ID") and os.environ.get("AWS_SECRET_ACCESS_KEY"):
            self.ak = os.environ["AWS_ACCESS_KEY_ID"]
            self.sk = os.environ["AWS_SECRET_ACCESS_KEY"]
            self.token = os.environ.get("AWS_SESSION_TOKEN")
        else:
            sys.exit("seed-offsets: only static credentials are supported "
                     "(connect.s3.aws.auth.mode=Credentials or AWS_* environment variables)")
        self.region = cfg.get("connect.s3.aws.region") or "us-east-1"
        self.endpoint = (cfg.get("connect.s3.custom.endpoint")
                         or f"https://s3.{self.region}.amazonaws.com").rstrip("/")
        self.vhost = str(cfg.get("connect.s3.vhost.bucket", "false")).lower() == "true"
        self.requests = 0

    def _get(self, bucket, params):
        url = urllib.parse.urlparse(self.endpoint)
        host, path = url.netloc, "/" + bucket
        if self.vhost:
            host, path = f"{bucket}.{url.netloc}", "/"
        now = datetime.datetime.now(datetime.timezone.utc)
        amz, day = now.strftime("%Y%m%dT%H%M%SZ"), now.strftime("%Y%m%d")
        query = "&".join(f"{urllib.parse.quote(k, safe='-_.~')}={urllib.parse.quote(v, safe='-_.~')}"
                         for k, v in sorted(params.items()))
        payload = hashlib.sha256(b"").hexdigest()
        headers = {"host": host, "x-amz-content-sha256": payload, "x-amz-date": amz}
        if self.token:
            headers["x-amz-security-token"] = self.token
        signed = ";".join(sorted(headers))
        canonical = "\n".join(["GET", path, query,
                               "".join(f"{k}:{headers[k]}\n" for k in sorted(headers)), signed, payload])
        scope = f"{day}/{self.region}/s3/aws4_request"
        to_sign = "\n".join(["AWS4-HMAC-SHA256", amz, scope, hashlib.sha256(canonical.encode()).hexdigest()])
        key = ("AWS4" + self.sk).encode()
        for part in (day, self.region, "s3", "aws4_request"):
            key = hmac.new(key, part.encode(), hashlib.sha256).digest()
        signature = hmac.new(key, to_sign.encode(), hashlib.sha256).hexdigest()
        headers["Authorization"] = (f"AWS4-HMAC-SHA256 Credential={self.ak}/{scope}, "
                                    f"SignedHeaders={signed}, Signature={signature}")
        request = urllib.request.Request(f"{url.scheme}://{host}{path}?{query}", headers=headers)
        self.requests += 1
        with urllib.request.urlopen(request, timeout=60) as response:
            return ET.fromstring(response.read())

    def list(self, bucket, prefix, delimiter=None):
        """Yield ("dir", prefix) for common prefixes and ("file", key, last_modified)."""
        params = {"list-type": "2", "prefix": prefix}
        if delimiter:
            params["delimiter"] = delimiter
        while True:
            root = self._get(bucket, params)
            for cp in root.findall(NS + "CommonPrefixes"):
                yield ("dir", cp.findtext(NS + "Prefix"))
            for c in root.findall(NS + "Contents"):
                yield ("file", c.findtext(NS + "Key"), parse_time(c.findtext(NS + "LastModified")))
            if root.findtext(NS + "IsTruncated") != "true":
                return
            params["continuation-token"] = root.findtext(NS + "NextContinuationToken")


def partition_of(key, prefix, levels):
    """Directory the connector's partition discovery assigns `key` to, or None.

    Discovery lists the directories that start with the KCQL prefix and then recurses
    `levels` more levels: a prefix ending in "/" yields one partition per sub-directory
    (`<prefix><a>/`, or `<prefix><a>/<b>/` with levels=1), a prefix without it yields the
    directory `<prefix>/` itself (or its sub-directories with levels >= 1).
    """
    end = len(prefix)
    for _ in range(levels + 1):
        end = key.find("/", end)
        if end < 0:
            return None
        end += 1
    return key[:end] if end < len(key) else None


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cfg = json.load(open(sys.argv[1]))
    cfg = cfg.get("config", cfg)
    cutoff = parse_time(sys.argv[2])
    explicit = json.load(open(sys.argv[3])).get("offsets", []) if len(sys.argv) > 3 else []

    ordering = cfg.get("connect.s3.ordering.type", "AlphaNumeric").lower()
    levels = int(cfg.get("connect.s3.source.partition.search.recurse.levels", "0") or 0)
    excludes = csv(cfg.get("connect.s3.source.partition.search.excludes"))
    includes_ext = [e.lstrip(".") for e in csv(cfg.get("connect.s3.source.extension.includes"))]
    excludes_ext = [e.lstrip(".") for e in csv(cfg.get("connect.s3.source.extension.excludes"))]
    sources = re.findall(r"FROM\s+`?([^`\s:]+)(?::([^`\s]*))?`?", cfg["connect.s3.kcql"], re.IGNORECASE)
    if not sources:
        sys.exit("seed-offsets: no FROM <bucket>:<prefix> found in connect.s3.kcql")

    s3 = S3(cfg)
    best = {}  # (bucket, partition) -> (sort key, key, last modified)
    for bucket, prefix in sources:
        prefix = prefix or ""
        # Skip excluded directories without listing them: list the first level below a
        # prefix that ends in "/" and only descend into the directories that are kept.
        roots = [prefix]
        if prefix.endswith("/") and excludes:
            roots = [p for kind, p, *_ in s3.list(bucket, prefix, "/")
                     if kind == "dir" and not any(p.startswith(x) for x in excludes)]
        files = 0
        for root in roots:
            for _, key, modified in s3.list(bucket, root):
                ext = key.rsplit(".", 1)[-1] if "." in key.rsplit("/", 1)[-1] else ""
                if (includes_ext and ext not in includes_ext) or ext in excludes_ext:
                    continue
                part = partition_of(key, prefix, levels)
                if part is None or any(part.startswith(x) or key.startswith(x) for x in excludes):
                    continue
                files += 1
                if modified >= cutoff:
                    continue
                rank = (modified, key) if ordering == "lastmodified" else (key,)
                current = best.get((bucket, part))
                if current is None or rank > current[0]:
                    best[(bucket, part)] = (rank, key, modified)
        log(f"seed-offsets: {bucket}:{prefix} - {files} files listed")

    offsets = {}
    for (bucket, part), (_, key, modified) in best.items():
        partition = {"container": bucket, "prefix": part}
        offsets[json.dumps(partition, sort_keys=True)] = {
            "partition": partition,
            "offset": {"path": key, "line": LAST_LINE,
                       "ts": str(int(modified.timestamp() * 1000)), "last": "t"},
        }
    for entry in explicit:
        offsets[json.dumps(entry["partition"], sort_keys=True)] = entry
    log(f"seed-offsets: {len(best)} partitions seeded before {cutoff.isoformat()} "
        f"({len(explicit)} explicit), {s3.requests} S3 requests")
    json.dump({"offsets": list(offsets.values())}, sys.stdout)


if __name__ == "__main__":
    main()
