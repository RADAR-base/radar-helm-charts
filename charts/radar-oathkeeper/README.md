

# radar-oathkeeper
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-oathkeeper)](https://artifacthub.io/packages/helm/radar-base/radar-oathkeeper)

![Version: 0.1.0](https://img.shields.io/badge/Version-0.1.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: v26.2.0](https://img.shields.io/badge/AppVersion-v26.2.0-informational?style=flat-square)

An Ory Oathkeeper Helm chart for RADAR-base. Oathkeeper is the gateway in front of the Management Portal, Kratos and platform-backend.

**Homepage:** <https://radar-base.org>

## ORY Oathkeeper

This chart deploys [ORY Oathkeeper](https://www.ory.sh/oathkeeper/) (`oryd/oathkeeper:v26.2.0`) via a dependency to this chart. Configuration to the ORY Oathkeeper chart is passed via the `oathkeeper:` key in the values.yaml file; the Oathkeeper config is under `oathkeeper.oathkeeper.config`.
Consult the [documentation](https://artifacthub.io/packages/helm/ory/oathkeeper) of the Ory Oathkeeper chart for additional information.

[Architecture diagram](docs/architecture.html): ingress, Oathkeeper, services, JWKS and Keto.

### Rules

One file per area is shipped in `files/rules/` and rendered into the ConfigMap `radar-oathkeeper-rules`:

| File | Source | Routes |
|------|--------|--------|
| `mp.yaml` | ManagementPortal `src/main/docker/etc/oathkeeper/` | Management Portal, `noop` + `allow` (MP validates tokens itself). MP protects `/management` and swagger itself. |
| `kratos.yaml` | same | Kratos public: login, logout, recovery, settings, verification, errors, methods, sessions, health, schemas, `.well-known`. Registration and the admin API are not routed. |
| `platform-backend.yaml` | radar-platform-backend `deploy/oathkeeper/` | platform-backend services, JWT from Hydra. |
| `platform-backend-provisioning.yaml` | same | Provisioning endpoints of project-service and user-service (create organizations, projects and accounts; look them up by name, identity or email) for service clients. Mounted but **not loaded by default**: add `file:///etc/rules/platform-backend-provisioning.yaml` to `oathkeeper.oathkeeper.config.access_rules.repositories`, and list the calling clients in the services' `gateway.clients` (project-service) and `serviceClients` (user-service). |

Unmatched paths get 404 (deny by default). The files are copied as text: only the upstream hosts are replaced from `upstreams`; the Go template text in them is never templated by Helm. Add your own files with `extraRules` and list them in `oathkeeper.oathkeeper.config.access_rules.repositories`.

> **Hardening.** `platform-backend.yaml` uses `[^/;]+` for every path segment (as `mp.yaml` and `kratos.yaml` do), so `;` path parameters do not match.

### Tokens and JWKS

- Hydra access tokens are verified with Hydra's JWKS (`jwks_urls`), issuer `<protocol>://<server_name>/hydra/` (must equal radar-hydra `urls.self.issuer`), audience `platform-backend`, RS256. A `hydra-jwks-sync` sidecar keeps the last good copy of the JWKS on an `emptyDir`; if Hydra is down, Oathkeeper still validates with that copy. The JWKS URL appears in the config and in the sidecar: keep them equal. The sidecar only checks that the response contains a key (`busybox` has no `jq`).
- Install radar-hydra before this chart.
- The `id_token` mutator signs a short token for the services with a private RS256 key. It is read from an existing Secret `radar-oathkeeper-id-token` (key `mutator.id_token.jwks.json`) that this chart never creates:

  ```
  docker run --rm oryd/oathkeeper:v26.2.0 credentials generate --alg RS256 > jwks.json
  kubectl create secret generic radar-oathkeeper-id-token --from-file=mutator.id_token.jwks.json=jwks.json
  ```

  The services fetch the public keys from `http://radar-oathkeeper-api:4456/.well-known/jwks.json`. To rotate: generate a new key, put both keys in the Secret (new first), restart Oathkeeper, wait for the services' JWKS cache to refresh, then remove the old key.
- The API port 4456 has no Ingress. Admit only the platform-backend services, for example in the platform-backend namespace:

  ```yaml
  kind: NetworkPolicy
  spec:
    podSelector: {matchLabels: {app.kubernetes.io/part-of: platform-backend}}
    ingress:
    - from:
      - podSelector: {matchLabels: {app.kubernetes.io/name: oathkeeper}}
      - podSelector: {matchLabels: {app.kubernetes.io/name: delegate-api}}
  ```

  The pod labels used in the chart `networkpolicy` and in this example are assumptions: check them.
- `serviceClients` (client ids that may call platform-backend as a service) is read by the platform-backend user-service (`USER_SERVICE_SERVICE_CLIENTS`). It is not configured here.

### Exposure

`oathkeeper.ingress.proxy` (nginx) and `gatewayAPI.proxy` (HTTPRoute) are off by default. When on, the anonymous `GET /api/v2/delegate/projects/<name>/status` path gets its own Ingress with `limit-rps` (`statusRateLimit.rps`). With Gateway API the rate limit has to be set with your implementation's own policy.

### NetworkPolicy callers

Callers are matched by pod label in the release namespace. platform-backend pods must carry these `app.kubernetes.io/name` labels, or the policy blocks them (and their JWKS fetch on 4456).

| Caller | Pod label `app.kubernetes.io/name` | Namespace | Port |
|---|---|---|---|
| ingress controller (proxy) | `ingress-nginx` | release namespace | 4455 |
| platform-backend services (id_token JWKS) | `delegate-api`, `user-service`, `project-service`, `config-service`, `data-sources-service` | release namespace | 4456 |

If the ingress controller runs in another namespace (the usual ingress-nginx install does), override the rule. Helm replaces lists, so copy the full default `networkpolicy.ingress` from `values.yaml` and change the first entry:

```yaml
networkpolicy:
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: ingress-nginx
          podSelector:
            matchLabels:
              app.kubernetes.io/name: ingress-nginx
      ports:
        - port: 4455
          protocol: TCP
    # ... the 4456 rule for platform-backend from values.yaml
```

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Yatharth Ranjan |  | <https://www.kcl.ac.uk/people/yatharth-ranjan> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-oathkeeper>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+
* When `gatewayAPI.enabled=true`: the Gateway API CRDs and a Gateway Controller (e.g. NGINX Gateway Fabric) must already be installed in the cluster, and the shared parent Gateway `radar-base-k8s-gateway` must exist — it can be created via the [gateway-api](https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/gateway-api) chart

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| file://../../external/oathkeeper | oathkeeper | 0.65.0 |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| upstreams | object | `{"configService":"http://config-service:8083","dataSourcesService":"http://data-sources-service:8084","delegateApi":"http://delegate-api:8080","kratos":"http://radar-kratos-public:80","managementPortal":"http://management-portal:8080","projectService":"http://project-service:8082","userService":"http://user-service:8081"}` | In-cluster upstream URLs the rules in `files/rules/` route to. They replace the hostnames the rule files ship with (plain text replace, the rules are not templated). |
| extraRules | object | `{}` | Extra rule files of this deployment (file name -> content), mounted beside the three shipped ones. They are copied as is. Add `file:///etc/rules/<name>` to `oathkeeper.oathkeeper.config.access_rules.repositories` to load them. |
| statusRateLimit | object | `{"rps":5}` | Rate limit of the anonymous enrolment status endpoint (nginx Ingress only; it is rendered with the proxy Ingress). For Gateway API the rate limit has to come from the implementation's own policy. |
| oathkeeper | object | check `values.yaml` | Ory Oathkeeper configuration, passed to the upstream `oathkeeper` chart. The API port (4456, serves the id_token JWKS to platform-backend services) is never exposed publicly: there is no Ingress or HTTPRoute for it. |
| oathkeeper.server_name | string | `"localhost"` | Public hostname and protocol: the Hydra issuer is `<protocol>://<server_name>/hydra/`. |
| gatewayAPI.proxy.enabled | bool | `false` |  |
| gatewayAPI.proxy.annotations | object | `{}` |  |
| gatewayAPI.proxy.parentRef.name | string | `"radar-base-k8s-gateway"` |  |
| gatewayAPI.proxy.parentRef.namespace | string | `""` |  |
| gatewayAPI.proxy.hostnames[0] | string | `"{{ .Values.oathkeeper.server_name }}"` |  |
| gatewayAPI.proxy.https.port | int | `443` |  |
| gatewayAPI.proxy.https.sectionName | string | `""` |  |
| gatewayAPI.proxy.paths | list | `["/managementportal","/kratos","/api/v2/delegate","/user-service","/project-service","/config-service","/data-sources-service"]` | One PathPrefix match per prefix (at most 8 per rule) |
| gatewayAPI.proxy.port | int | `4455` | Port of the radar-oathkeeper-proxy Service |
| gatewayAPI.proxy.httpsRedirect.enabled | bool | `true` |  |
| gatewayAPI.proxy.httpsRedirect.port | int | `80` |  |
| gatewayAPI.proxy.httpsRedirect.sectionName | string | `""` |  |
| gatewayAPI.proxy.httpsRedirect.statusCode | int | `301` |  |
| networkpolicy | object | `{"egress":[{"ports":[{"port":8080,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"management-portal"}}}]},{"ports":[{"port":4433,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"kratos"}}}]},{"ports":[{"port":4444,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"hydra"}}}]},{"ports":[{"endPort":8084,"port":8080,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"delegate-api"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"user-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"project-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"config-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"data-sources-service"}}}]},{"ports":[{"port":53,"protocol":"UDP"},{"port":53,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"kube-system"}},"podSelector":{"matchLabels":{"k8s-app":"kube-dns"}}}]}],"ingress":[{"from":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"ingress-nginx"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"delegate-api"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-self-enrolment-ui"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-self-enrolment-ui-auth"}}}],"ports":[{"port":4455,"protocol":"TCP"}]},{"from":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"delegate-api"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"user-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"project-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"config-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"data-sources-service"}}}],"ports":[{"port":4456,"protocol":"TCP"}]}],"policyTypes":["Ingress","Egress"]}` | NetworkPolicy for the Oathkeeper pods. Proxy port: the ingress controller, delegate-api and the enrolment UI apps. API port (id_token JWKS): the platform-backend services only. Set to `null` to render no policy. |
