

# radar-graylog
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-graylog)](https://artifacthub.io/packages/helm/radar-base/radar-graylog)

![Version: 0.1.0](https://img.shields.io/badge/Version-0.1.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: 4.3.8](https://img.shields.io/badge/AppVersion-4.3.8-informational?style=flat-square)

A Graylog Helm chart for RADAR-base. Graylog is the centralized log management solution built to open standards for capturing, storing, and enabling real-time analysis of terabytes of machine data.

**Homepage:** <https://radar-base.org>

## Graylog

This chart deploys [Graylog](https://www.graylog.org) via a dependency to this chart. Configuration to the Graylog chart is passed via the `graylog:` key in the values.yaml file.
Since the vendored Graylog chart itself nests its own configuration under a `graylog:` key, the full override path is `graylog.graylog.<key>` (e.g. `graylog.graylog.ingress.enabled`).
Consult the [documentation](https://github.com/KongZ/charts/tree/master/graylog) of the Graylog chart for additional information on how to configure this service if needed.

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Pim van Nierop | <pim@thehyve.nl> | <https://www.thehyve.nl/experts/pim-van-nierop> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-graylog>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+
* When `gatewayAPI.enabled=true`: the Gateway API CRDs and a Gateway Controller (e.g. NGINX Gateway Fabric) must already be installed in the cluster, and the shared parent Gateway `radar-base-k8s-gateway` must exist — it can be created via the [gateway-api](https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/gateway-api) chart

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| file://../../external/graylog | graylog | 2.2.2 |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| graylog | object | check `values.yaml` | Graylog Helm Chart configuration. Forwarded unchanged to the vendored graylog chart (external/graylog). Since that chart nests its own values under a `graylog:` key too, override paths look like `graylog.graylog.<key>`. |
| gatewayAPI | object | `{"annotations":{},"enabled":false,"filters":[],"hostnames":[],"https":{"port":443,"sectionName":""},"httpsRedirect":{"enabled":true,"port":80,"sectionName":"","statusCode":301},"parentRef":{"name":"radar-base-k8s-gateway","namespace":""},"path":"/","pathType":"PathPrefix","port":9000}` | Gateway API HTTPRoute for the Graylog web UI (alternative to ingress). Rendered by this chart's own templates (not the vendored graylog/ dependency), so the graylog/ chart stays identical to upstream. Opt-in: requires the Gateway API CRDs and a Gateway Controller to be installed, and the shared parent Gateway to exist. |
| gatewayAPI.enabled | bool | `false` | Enable the Gateway API HTTPRoute for the Graylog web UI |
| gatewayAPI.annotations | object | `{}` | Annotations to add to the HTTPRoute |
| gatewayAPI.parentRef | object | `{"name":"radar-base-k8s-gateway","namespace":""}` | Parent Gateway that the HTTPRoute attaches to. The Gateway itself is a shared resource and must be created separately (not by this chart). |
| gatewayAPI.hostnames | list | `[]` | HTTPRoute hostnames. Must be provided if gatewayAPI.enabled is true |
| gatewayAPI.https | object | `{"port":443,"sectionName":""}` | HTTPS listener on the Gateway that the main route attaches to |
| gatewayAPI.pathType | string | `"PathPrefix"` | Path match type (PathPrefix, Exact or RegularExpression) |
| gatewayAPI.path | string | `"/"` | Path to match |
| gatewayAPI.port | int | `9000` | Port of the radar-graylog-web Service |
| gatewayAPI.filters | list | `[]` | Additional HTTPRoute filters (e.g. URLRewrite, RequestHeaderModifier) |
| gatewayAPI.httpsRedirect | object | `{"enabled":true,"port":80,"sectionName":"","statusCode":301}` | HTTP->HTTPS redirect route |
