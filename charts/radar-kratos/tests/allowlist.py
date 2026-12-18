#!/usr/bin/env python3
"""Check the nginx public path of radar-kratos against allowed and blocked request paths.

Run from the chart directory:  python3 tests/allowlist.py
nginx matches a regex location case-insensitively, against the decoded and normalised URI,
and anchors it at the start (^); the pattern has no end anchor.
"""
import posixpath, re, subprocess, sys, urllib.parse, yaml

out = subprocess.run(["helm", "template", "r", ".", "--show-only", "charts/kratos/templates/ingress-public.yaml"],
                     capture_output=True, text=True, check=True).stdout
pattern = yaml.safe_load(out)["spec"]["rules"][0]["http"]["paths"][0]["path"]
rx = re.compile("^" + pattern, re.I)

def routed(raw):
    """Return the rewritten upstream path (/$1), or None when the request is not routed."""
    p = urllib.parse.unquote(raw)
    p = re.sub(r"/+", "/", p)           # merge_slashes (default on)
    p = posixpath.normpath(p) + ("/" if p.endswith("/") and p != "/" else "")
    m = rx.match(p)
    return "/" + m.group(1) if m else None

allowed = ["/kratos/self-service/login/browser", "/kratos/self-service/login/flows", "/kratos/self-service/recovery/browser",
           "/kratos/self-service/settings/browser", "/kratos/sessions/whoami", "/kratos/health/alive",
           "/kratos/schemas/subject", "/kratos/.well-known/ory/webauthn.js", "/kratos/self-service/logout/browser",
           "/kratos/self-service/verification/browser", "/kratos/self-service/errors", "/kratos/self-service/methods/oidc/callback/x"]
blocked = ["/kratos/self-service/registration/browser", "/kratos/self-service/registration/api",
           "/kratos//self-service/registration/browser", "/kratos/self-service//registration/browser",
           "/kratos/self-service%2Fregistration/browser", "/kratos/self-service/registration%2Fapi",
           "/kratos/SELF-SERVICE/REGISTRATION/browser", "/kratos/self-service/Registration",
           "/kratos/self-service/registration/", "/kratos/self-service/registration",
           "/kratos/self-service/login/../registration/browser", "/kratos/self-service/login/%2e%2e/registration/browser",
           "/kratos/admin/identities", "/kratos/admin/", "/kratos/", "/kratos", "/kratos/self-service", "/kratos/identities"]
bad = [p for p in allowed if routed(p) is None] + [p for p in blocked if routed(p) is not None]
for p in allowed: print("ALLOW", p, "->", routed(p))
for p in blocked: print("BLOCK", p, "->", routed(p))
if bad:
    print("FAIL:", bad); sys.exit(1)
print("ok:", len(allowed), "allowed,", len(blocked), "blocked")
