

# radar-kratos
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-kratos)](https://artifacthub.io/packages/helm/radar-base/radar-kratos)

![Version: 0.1.6](https://img.shields.io/badge/Version-0.1.6-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: v1.3.0](https://img.shields.io/badge/AppVersion-v1.3.0-informational?style=flat-square)

A ORY Kratos Helm chart for RADAR-base. ORY Kratos is a cloud native Identity and User Management system.

**Homepage:** <https://radar-base.org>

## ORY Kratos

This chart deploys [ORY Kratos](https://www.ory.sh/kratos/) via a dependency to this chart. Configuration to the ORY Kratos chart is passed via the `Kratos:` key in the values.yaml file.
Consult the [documentation](https://artifacthub.io/packages/helm/ory/kratos) of the Ory Kratos chart for additional information on how to configure this service if needed.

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
| kratos.gatewayAPI | object | `{"admin":{"enabled":false,"filters":[{"type":"URLRewrite","urlRewrite":{"path":{"replacePrefixMatch":"/admin","type":"ReplacePrefixMatch"}}}],"hostnames":["{{ .Values.server_name }}"],"parentRef":{"name":"radar-base-k8s-gateway"},"path":"/admin/kratos","pathType":"PathPrefix"},"public":{"enabled":false,"filters":[{"type":"URLRewrite","urlRewrite":{"path":{"replacePrefixMatch":"/","type":"ReplacePrefixMatch"}}}],"hostnames":["{{ .Values.server_name }}"],"parentRef":{"name":"radar-base-k8s-gateway"},"path":"/kratos","pathType":"PathPrefix"}}` | Gateway API HTTPRoutes (alternative to ingress). Opt-in: requires the Gateway API CRDs and a Gateway controller to be installed. |
| kratos.gatewayAPI.admin.path | string | `"/admin/kratos"` | Equivalent to the ingress path "/admin/kratos(/|$)(.*)" with rewrite-target "/admin/$2": strips the /kratos segment, keeping /admin. |
| kratos.gatewayAPI.public.path | string | `"/kratos"` | Equivalent to the ingress path "/kratos/?(.*)" with rewrite-target "/$1": strips the /kratos prefix entirely. |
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
