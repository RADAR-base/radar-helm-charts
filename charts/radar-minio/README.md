

# radar-minio
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-minio)](https://artifacthub.io/packages/helm/radar-base/radar-minio)

![Version: 0.1.0](https://img.shields.io/badge/Version-0.1.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: 2024.8.3](https://img.shields.io/badge/AppVersion-2024.8.3-informational?style=flat-square)

A MinIO(R) Helm chart for RADAR-base. MinIO is an object storage server, compatible with Amazon S3 cloud storage service, mainly used for storing unstructured data (such as photos, videos, log files, etc.).

**Homepage:** <https://radar-base.org>

## MinIO(R)

This chart deploys [MinIO](https://min.io) via a dependency to this chart. Configuration to the MinIO chart is passed via the `minio:` key in the values.yaml file.
Consult the [documentation](https://github.com/bitnami/charts/tree/main/bitnami/minio) of the Bitnami MinIO chart for additional information on how to configure this service if needed.

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Pim van Nierop | <pim@thehyve.nl> | <https://www.thehyve.nl/experts/pim-van-nierop> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-minio>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+
* When `gatewayAPI.console.enabled=true`: the Gateway API CRDs and a Gateway Controller (e.g. NGINX Gateway Fabric) must already be installed in the cluster, and the shared parent Gateway `radar-base-k8s-gateway` must exist — it can be created via the [gateway-api](https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/gateway-api) chart
* When `gatewayAPI.api.enabled=true`: the Gateway API CRDs and a Gateway Controller (e.g. NGINX Gateway Fabric) must already be installed in the cluster, and the shared parent Gateway `radar-base-k8s-gateway` must exist — it can be created via the [gateway-api](https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/gateway-api) chart

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| file://../../external/minio | minio | 14.6.32 |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| minio | object | check `values.yaml` | MinIO(R) Helm Chart configuration. Forwarded unchanged to the vendored minio chart (external/minio). |
| gatewayAPI | object | `{"api":{"annotations":{},"enabled":false,"filters":[],"hostnames":[],"https":{"port":443,"sectionName":""},"httpsRedirect":{"enabled":true,"port":80,"sectionName":"","statusCode":301},"parentRef":{"name":"radar-base-k8s-gateway","namespace":""},"path":"/","pathType":"PathPrefix","port":9000},"console":{"annotations":{},"enabled":false,"filters":[],"hostnames":[],"https":{"port":443,"sectionName":""},"httpsRedirect":{"enabled":true,"port":80,"sectionName":"","statusCode":301},"parentRef":{"name":"radar-base-k8s-gateway","namespace":""},"path":"/","pathType":"PathPrefix","port":9001}}` | Gateway API HTTPRoutes for the MinIO Console and API (alternative to ingress). Both routes target the same Service (radar-minio) on different named ports. Rendered by this chart's own templates (not the vendored minio/ dependency), so the minio/ chart stays identical to upstream. Opt-in: requires the Gateway API CRDs and a Gateway Controller to be installed, and the shared parent Gateway to exist. |
| gatewayAPI.console | object | `{"annotations":{},"enabled":false,"filters":[],"hostnames":[],"https":{"port":443,"sectionName":""},"httpsRedirect":{"enabled":true,"port":80,"sectionName":"","statusCode":301},"parentRef":{"name":"radar-base-k8s-gateway","namespace":""},"path":"/","pathType":"PathPrefix","port":9001}` | Gateway API HTTPRoute for the MinIO Console |
| gatewayAPI.console.port | int | `9001` | Port of the minio-console named port on the radar-minio Service |
| gatewayAPI.api | object | `{"annotations":{},"enabled":false,"filters":[],"hostnames":[],"https":{"port":443,"sectionName":""},"httpsRedirect":{"enabled":true,"port":80,"sectionName":"","statusCode":301},"parentRef":{"name":"radar-base-k8s-gateway","namespace":""},"path":"/","pathType":"PathPrefix","port":9000}` | Gateway API HTTPRoute for the MinIO API |
| gatewayAPI.api.port | int | `9000` | Port of the minio-api named port on the radar-minio Service |
