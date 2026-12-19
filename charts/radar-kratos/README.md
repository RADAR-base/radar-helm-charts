

# radar-kratos
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-kratos)](https://artifacthub.io/packages/helm/radar-base/radar-kratos)

![Version: 0.2.0](https://img.shields.io/badge/Version-0.2.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: v1.3.0](https://img.shields.io/badge/AppVersion-v1.3.0-informational?style=flat-square)

A ORY Kratos Helm chart for RADAR-base. ORY Kratos is a cloud native Identity and User Management system.

**Homepage:** <https://radar-base.org>

## ORY Kratos

This chart deploys [ORY Kratos](https://www.ory.sh/kratos/) via a dependency to this chart. Configuration to the ORY Kratos chart is passed via the `Kratos:` key in the values.yaml file.
Consult the [documentation](https://artifacthub.io/packages/helm/ory/kratos) of the Ory Kratos chart for additional information on how to configure this service if needed.

### Public exposure: allow-list, registration is not routed

The public ingress (nginx) and the Gateway API route (one rule per prefix, `gatewayAPI.public.allowedPrefixes`) publish only:
`sessions`, `health`, `schemas`, `.well-known`, and `self-service/{login,logout,recovery,settings,verification,errors,methods}`.
`self-service/registration` is **not** routed: subjects register through the self-enrolment UI auth app, which calls the in-cluster `radar-kratos-public` Service.
Nothing else in RADAR-base registers through Kratos public (searched RADAR-base and the SEP/MP/platform repos).
`python3 tests/allowlist.py` renders the chart and checks allowed and blocked paths (double slash, encoded slash, dot segments, upper case, trailing slash).
nginx normalises the URI (`//`, `%2e`, `..`) before matching; the regex has no end anchor, so only the listed prefixes can be a first path segment after `/kratos/`.

### Optional second factor (authenticator app)

The `totp` method is enabled and `selfservice.flows.settings.required_aal` is `highest_available`, so an identity can add an authenticator app in account settings.
Apps that need the second factor (for example the self-enrolment UI auth app when a client sends `acr_values=aal2`) start the sign-in with `?aal=aal2`: it works with these values.
Nobody is asked for a second factor until they have set one up, and `session.whoami.required_aal` stays at Kratos' default `highest_available`.
To let those apps read a session that has only proven the password (and ask for the second factor themselves), set `kratos.kratos.config.session.whoami.required_aal: aal1`.
Hydra's `urls.logout` already points at the auth app's `/logout` page; no extra Hydra setting is needed for it.

### Admin API has no authentication

Kratos admin (`radar-kratos-admin`, port 4434) has **no authentication**. `kratos.ingress.admin` and `gatewayAPI.admin` are off and must stay off on any reachable host.
Reach it only in-cluster (for example from the self-enrolment UI auth app) and restrict it with a NetworkPolicy.

### Webhooks to ManagementPortal

Kratos calls ManagementPortal directly in-cluster (`http://management-portal:8080/managementportal/api/webhook/kratos/...`), never through Oathkeeper or the public host.
Each hook sends the shared key as a bare `Authorization` header. The key is **not** in the config file: it is read from Secret `radar-kratos-webhook-key`, key `api-key` (at least 32 printable ASCII characters, must not start with `change-me`)
through the `SELFSERVICE_FLOWS_*_AUTH_CONFIG_VALUE` env variables. The management-portal chart reads the same Secret. If the Secret is missing, the pods do not start (and Kratos refuses a hook without a value).
Create it once:

```sh
kubectl create secret generic radar-kratos-webhook-key --from-literal=api-key="$(openssl rand -hex 32)"
```

Registration hooks run in this order: `validate` (parse response), `subjects` (create the subject, failure aborts registration), `session`.

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Pim van Nierop | <pim@thehyve.nl> | <https://www.thehyve.nl/experts/pim-van-nierop> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-kratos>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+
* When `gatewayAPI.enabled=true`: the Gateway API CRDs and a Gateway Controller (e.g. NGINX Gateway Fabric) must already be installed in the cluster, and the shared parent Gateway `radar-base-k8s-gateway` must exist — it can be created via the [gateway-api](https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/gateway-api) chart

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| file://../../external/kratos | kratos | 0.52.1 |
| https://radar-base.github.io/radar-helm-charts | common | 2.x.x |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| kratos | object | check `values.yaml` | Ory Kratos configuration |
| kratos.server_name | string | `"localhost"` | Hostname for the Kratos service |
| kratos.advertised_protocol | string | `"https"` | Protocol for the Kratos service (allowed values: http, https) |
| kratos.ingress.admin | object | `{"annotations":{"cert-manager.io/cluster-issuer":"letsencrypt-prod","nginx.ingress.kubernetes.io/rewrite-target":"/admin/$2"},"className":"nginx","enabled":false,"hosts":[{"host":"{{ .Values.server_name }}","paths":[{"path":"/admin/kratos(/|$)(.*)","pathType":"ImplementationSpecific"}]}],"tls":[{"hosts":["{{ .Values.server_name }}"],"secretName":"radar-base-tls"}]}` | The Kratos admin API has NO authentication. Never expose it: keep this disabled. |
| kratos.kratos.automigration | object | `{"enabled":true}` | Enables database migration |
| kratos.kratos.identitySchemas | object | `{"identity.schema.admin.json":"{\n  \"$schema\": \"http://json-schema.org/draft-07/schema#\",\n  \"$id\": \"admin\",\n  \"title\": \"admin\",\n  \"type\": \"object\",\n  \"properties\": {\n    \"traits\": {\n      \"type\": \"object\",\n      \"properties\": {\n        \"email\": {\n          \"type\": \"string\",\n          \"format\": \"email\",\n          \"title\": \"E-Mail\",\n          \"minLength\": 5,\n          \"ory.sh/kratos\": {\n            \"credentials\": {\n              \"password\": {\n                \"identifier\": true\n              },\n              \"totp\": {\n                \"account_name\": true\n              }\n            },\n            \"verification\": {\n              \"via\": \"email\"\n            },\n            \"recovery\": {\n              \"via\": \"email\"\n            }\n          }\n        }\n      },\n      \"required\": [\"email\"]\n    }\n  },\n  \"additionalProperties\": false\n}\n","identity.schema.researcher.json":"{\n  \"$schema\": \"http://json-schema.org/draft-07/schema#\",\n  \"$id\": \"researcher\",\n  \"title\": \"researcher\",\n  \"type\": \"object\",\n  \"properties\": {\n    \"traits\": {\n      \"type\": \"object\",\n      \"properties\": {\n        \"email\": {\n          \"type\": \"string\",\n          \"format\": \"email\",\n          \"title\": \"E-Mail\",\n          \"minLength\": 5,\n          \"ory.sh/kratos\": {\n            \"credentials\": {\n              \"password\": {\n                \"identifier\": true\n              },\n              \"totp\": {\n                \"account_name\": true\n              }\n            },\n            \"verification\": {\n              \"via\": \"email\"\n            },\n            \"recovery\": {\n              \"via\": \"email\"\n            }\n          }\n        }\n      },\n      \"required\": [\"email\"]\n    }\n  },\n  \"additionalProperties\": false\n}\n","identity.schema.subject.json":"{\n  \"$schema\": \"http://json-schema.org/draft-07/schema#\",\n  \"$id\": \"subject\",\n  \"title\": \"subject\",\n  \"type\": \"object\",\n  \"properties\": {\n    \"traits\": {\n      \"type\": \"object\",\n      \"properties\": {\n        \"email\": {\n          \"type\": \"string\",\n          \"format\": \"email\",\n          \"title\": \"E-Mail\",\n          \"minLength\": 5,\n          \"ory.sh/kratos\": {\n            \"credentials\": {\n              \"password\": {\n                \"identifier\": true\n              },\n              \"totp\": {\n                \"account_name\": true\n              }\n            },\n            \"verification\": {\n              \"via\": \"email\"\n            },\n            \"recovery\": {\n              \"via\": \"email\"\n            }\n          }\n        }\n      },\n      \"required\": [\"email\"]\n    }\n  },\n  \"additionalProperties\": false\n}\n"}` | You can add multiple identity schemas here. You can pass JSON schema using `--set-file` Helm CLI argument. |
| kratos.pdb | object | `{"enabled":false,"spec":{"maxUnavailable":null,"minAvailable":1}}` | Pod Disruption Budget configuration (covers kratos deployment only, not courier) |
| kratos.pdb.enabled | bool | `false` | Enable Pod Disruption Budget |
| kratos.pdb.spec.minAvailable | int | `1` | Minimum number of pods that must be available during disruptions |
| kratos.pdb.spec.maxUnavailable | string | `nil` | Maximum number of pods that can be unavailable during disruptions |
| kratos.autoscaling | object | `{"enabled":false,"maxReplicas":5,"minReplicas":1,"targetCPU":{"averageUtilization":80,"type":"Utilization"},"targetMemory":{}}` | Horizontal Pod Autoscaler configuration |
| kratos.autoscaling.enabled | bool | `false` | Enable HPA |
| kratos.autoscaling.minReplicas | int | `1` | Minimum number of replicas |
| kratos.autoscaling.maxReplicas | int | `5` | Maximum number of replicas |
| kratos.autoscaling.targetCPU | object | `{"averageUtilization":80,"type":"Utilization"}` | Target CPU utilization percentage |
| kratos.autoscaling.targetMemory | object | `{}` | Target Memory utilization percentage |
| gatewayAPI.public.enabled | bool | `false` |  |
| gatewayAPI.public.annotations | object | `{}` |  |
| gatewayAPI.public.parentRef.name | string | `"radar-base-k8s-gateway"` |  |
| gatewayAPI.public.parentRef.namespace | string | `""` |  |
| gatewayAPI.public.hostnames[0] | string | `"{{ .Values.kratos.server_name }}"` |  |
| gatewayAPI.public.https.port | int | `443` |  |
| gatewayAPI.public.https.sectionName | string | `""` |  |
| gatewayAPI.public.path | string | `"/kratos"` | Prefix under which Kratos public is published; it is stripped before the request reaches Kratos. |
| gatewayAPI.public.allowedPrefixes | list | `["sessions","health","schemas",".well-known","self-service/login","self-service/logout","self-service/recovery","self-service/settings","self-service/verification","self-service/errors","self-service/methods"]` | Allow-list of Kratos public paths (one HTTPRoute rule each). Registration is not routed. Keep in sync with the nginx ingress path and the Oathkeeper kratos.yaml rule. |
| gatewayAPI.public.port | int | `80` | Port of the radar-kratos-public Service |
| gatewayAPI.public.httpsRedirect.enabled | bool | `true` |  |
| gatewayAPI.public.httpsRedirect.port | int | `80` |  |
| gatewayAPI.public.httpsRedirect.sectionName | string | `""` |  |
| gatewayAPI.public.httpsRedirect.statusCode | int | `301` |  |
| gatewayAPI.admin.enabled | bool | `false` |  |
| gatewayAPI.admin.annotations | object | `{}` |  |
| gatewayAPI.admin.parentRef.name | string | `"radar-base-k8s-gateway"` |  |
| gatewayAPI.admin.parentRef.namespace | string | `""` |  |
| gatewayAPI.admin.hostnames[0] | string | `"{{ .Values.kratos.server_name }}"` |  |
| gatewayAPI.admin.https.port | int | `443` |  |
| gatewayAPI.admin.https.sectionName | string | `""` |  |
| gatewayAPI.admin.pathType | string | `"PathPrefix"` |  |
| gatewayAPI.admin.path | string | `"/admin/kratos"` | Equivalent to the ingress path "/admin/kratos(/|$)(.*)" with rewrite-target "/admin/$2": strips the /kratos segment, keeping /admin. |
| gatewayAPI.admin.port | int | `80` | Port of the radar-kratos-admin Service |
| gatewayAPI.admin.filters[0].type | string | `"URLRewrite"` |  |
| gatewayAPI.admin.filters[0].urlRewrite.path.type | string | `"ReplacePrefixMatch"` |  |
| gatewayAPI.admin.filters[0].urlRewrite.path.replacePrefixMatch | string | `"/admin"` |  |
| gatewayAPI.admin.httpsRedirect.enabled | bool | `true` |  |
| gatewayAPI.admin.httpsRedirect.port | int | `80` |  |
| gatewayAPI.admin.httpsRedirect.sectionName | string | `""` |  |
| gatewayAPI.admin.httpsRedirect.statusCode | int | `301` |  |
