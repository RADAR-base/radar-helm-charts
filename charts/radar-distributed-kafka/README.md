

# radar-distributed-kafka
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-distributed-kafka)](https://artifacthub.io/packages/helm/radar-base/radar-distributed-kafka)

![Version: 0.1.3](https://img.shields.io/badge/Version-0.1.3-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: 7.8.5](https://img.shields.io/badge/AppVersion-7.8.5-informational?style=flat-square)

A Helm chart for running distributed Kafka source connectors with per-source configuration blocks.

**Homepage:** <https://radar-base.org>

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Pim van Nierop | <pim@thehyve.nl> | <https://www.thehyve.nl/experts/pim-van-nierop> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-distributed-kafka>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| https://radar-base.github.io/radar-helm-charts | common | 2.x.x |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| replicaCount | int | `1` | Default number of replicas per connector deployment. Individual entries in `connectors` may override this with their own `replicaCount`. Replicas are Connect workers: they provide failover and headroom for tasks, but a connector's parallelism is set by its `maxTasks`, not by this value. |
| image.registry | string | `"docker.io"` | Image registry |
| image.repository | string | `"confluentinc/cp-server-connect"` | Image repository Default uses Confluent's Kafka Connect image. For production, use a custom image that already contains the connector plugins you enable in `connectors`. |
| image.tag | string | `"7.8.0"` | Image tag (immutable tags are recommended) Overrides the image tag whose default is the chart appVersion. |
| image.digest | string | `""` | Image digest in the way sha256:aa.... Please note this parameter, if set, will override the tag |
| image.pullPolicy | string | `"IfNotPresent"` | Image pull policy |
| image.pullSecrets | list | `[]` | Optionally specify an array of imagePullSecrets. |
| nameOverride | string | `""` | String to partially override radar-distributed-kafka.fullname template with a string (will prepend the release name) |
| fullnameOverride | string | `""` | String to fully override radar-distributed-kafka.fullname template with a string |
| podSecurityContext | object | `{}` | Configure connector pods' Security Context |
| kafkaHeapOpts | string | `"-Xms1g -Xmx2g"` | JVM options for Kafka Connect |
| pluginDiscovery | string | `""` | Kafka Connect plugin discovery mode (`plugin.discovery`). Empty keeps Connect's default (`hybrid_warn`). `service_load` skips the slow reflective class scan, but only finds plugins that ship ServiceLoader manifests -- the Lenses stream-reactor plugins do not. |
| securityContext | object | `{}` | Configure connector containers' Security Context |
| service.type | string | `"ClusterIP"` | Kubernetes Service type |
| service.port | int | `8083` | Connector REST API port |
| resources.requests | object | `{"cpu":"100m","memory":"1Gi"}` | CPU/Memory resource requests |
| nodeSelector | object | `{}` | Node labels for pod assignment |
| tolerations | list | `[]` | Toleration labels for pod assignment |
| affinity | object | `{}` | Affinity labels for pod assignment |
| podDisruptionBudget.enabled | bool | `false` | Create a PodDisruptionBudget per connector. Worth enabling wherever nodes are drained automatically (cluster autoscaler, Karpenter consolidation, node upgrades), so that the replicas of one connector are not evicted at the same time. |
| podDisruptionBudget.maxUnavailable | int | `1` | How many pods of a single connector may be unavailable during a voluntary disruption. |
| extraEnvVars | list | `[]` | Additional environment variables to pass to all connectors |
| pluginInstallation.enabled | bool | `true` | Install connector plugins at startup using an init container. |
| pluginInstallation.pluginPath | string | `"/opt/connect-plugins"` | Directory where plugins are installed and then mounted into the Kafka Connect container. |
| pluginInstallation.confluentHubPackages | list | `[]` | Confluent Hub package coordinates to install (for example `confluentinc/kafka-connect-s3:latest`). |
| pluginInstallation.archiveUrls | list | `["https://github.com/lensesio/stream-reactor/releases/download/11.7.8/kafka-connect-aws-s3-11.7.8.zip"]` | URLs of connector plugin zip archives to download and extract into the plugin directory (for example Lenses stream-reactor releases from GitHub). |
| pluginInstallation.initContainerImage | object | `{}` | Optional image override for the plugin installer init container. By default the chart uses the same image as `image`. |
| pluginInstallation.persistence.enabled | bool | `false` | Store installed plugins on a PersistentVolumeClaim shared by all connector pods instead of a per-pod emptyDir, so they are downloaded once rather than on every pod start. Plugins are kept in a sub-directory keyed on the configured package list, so changing `confluentHubPackages` or `archiveUrls` triggers a fresh install. The volume must be writable by the installer, e.g. set `podSecurityContext.fsGroup: 1000` for the Confluent image. |
| pluginInstallation.persistence.existingClaim | string | `""` |  |
| pluginInstallation.persistence.accessMode | string | `"ReadWriteMany"` |  |
| pluginInstallation.persistence.size | string | `"2Gi"` |  |
| customLivenessProbe | object | `{}` | Custom livenessProbe that overrides the default one |
| livenessProbe.enabled | bool | `true` | Enable livenessProbe |
| livenessProbe.initialDelaySeconds | int | `5` | Initial delay seconds for livenessProbe |
| livenessProbe.periodSeconds | int | `30` | Period seconds for livenessProbe |
| livenessProbe.timeoutSeconds | int | `5` | Timeout seconds for livenessProbe |
| livenessProbe.successThreshold | int | `1` | Success threshold for livenessProbe |
| livenessProbe.failureThreshold | int | `3` | Failure threshold for livenessProbe |
| customReadinessProbe | object | `{}` | Custom readinessProbe that overrides the default one |
| readinessProbe.enabled | bool | `true` | Enable readinessProbe |
| readinessProbe.initialDelaySeconds | int | `5` | Initial delay seconds for readinessProbe |
| readinessProbe.periodSeconds | int | `30` | Period seconds for readinessProbe |
| readinessProbe.timeoutSeconds | int | `5` | Timeout seconds for readinessProbe |
| readinessProbe.successThreshold | int | `1` | Success threshold for readinessProbe |
| readinessProbe.failureThreshold | int | `3` | Failure threshold for readinessProbe |
| customStartupProbe | object | `{}` | Custom startupProbe that overrides the default one |
| startupProbe.enabled | bool | `true` | Enable startupProbe |
| startupProbe.initialDelaySeconds | int | `5` | Initial delay seconds for startupProbe |
| startupProbe.periodSeconds | int | `10` | Period seconds for startupProbe |
| startupProbe.timeoutSeconds | int | `10` | Timeout seconds for startupProbe |
| startupProbe.successThreshold | int | `1` | Success threshold for startupProbe |
| startupProbe.failureThreshold | int | `30` | Failure threshold for startupProbe |
| kafka_num_brokers | int | `3` | Number of deployed Kafka broker instances. Sets the replication factor of the Connect internal config/offset/status topics, capped at 3. |
| kafka.url | string | `"SASL_PLAINTEXT://radar-kafka-kafka-bootstrap:9094"` | Kafka broker URLs |
| kafka.security | object | `{"env":[{"name":"CONNECT_SECURITY_PROTOCOL","value":"SASL_PLAINTEXT"},{"name":"CONNECT_SASL_MECHANISM","value":"SCRAM-SHA-512"},{"name":"CONNECT_PRODUCER_SECURITY_PROTOCOL","value":"SASL_PLAINTEXT"},{"name":"CONNECT_PRODUCER_SASL_MECHANISM","value":"SCRAM-SHA-512"},{"name":"CONNECT_CONSUMER_SECURITY_PROTOCOL","value":"SASL_PLAINTEXT"},{"name":"CONNECT_CONSUMER_SASL_MECHANISM","value":"SCRAM-SHA-512"}],"jaasSecret":{"key":"sasl.jaas.config","name":"shared-service-user"}}` | Security related env vars set in pods. |
| kafka.security.env | list | `[{"name":"CONNECT_SECURITY_PROTOCOL","value":"SASL_PLAINTEXT"},{"name":"CONNECT_SASL_MECHANISM","value":"SCRAM-SHA-512"},{"name":"CONNECT_PRODUCER_SECURITY_PROTOCOL","value":"SASL_PLAINTEXT"},{"name":"CONNECT_PRODUCER_SASL_MECHANISM","value":"SCRAM-SHA-512"},{"name":"CONNECT_CONSUMER_SECURITY_PROTOCOL","value":"SASL_PLAINTEXT"},{"name":"CONNECT_CONSUMER_SASL_MECHANISM","value":"SCRAM-SHA-512"}]` | Env vars set for authentication with Kafka brokers. |
| kafka.security.jaasSecret | object | `{"key":"sasl.jaas.config","name":"shared-service-user"}` | Secret for the Kafka SASL JAAS configuration |
| schemaRegistry.url | string | `"http://radar-kafka-schema-registry:8081"` | Schema registry URL |
| commonConnectorProperties."errors.retry.timeout" | string | `"1800000"` |  |
| commonConnectorProperties."errors.retry.delay.max.ms" | string | `"60000"` |  |
| connectorRegistration.enabled | bool | `true` | Automatically register/update connector config at pod startup |
| connectorRegistration.maxWaitSeconds | int | `120` | Maximum time in seconds to wait for Connect REST API before failing startup |
| connectorRegistration.retryIntervalSeconds | int | `3` | Interval in seconds between readiness checks for Connect REST API |
| connectors | list | Check values.yaml | List of connector definitions, source or sink. Each enabled entry is deployed as a separate Kafka Connect worker. |
| connectors[0].enabled | bool | `true` | Whether this connector entry should be deployed |
| connectors[0].type | string | `"s3-source"` | Source connector type. Currently only `s3` is supported. |
| connectors[0].topic | string | `"connect_s3_default"` | Kafka topic where this source writes records. |
| connectors[0].replicaCount | int | `1` | Number of Connect workers for this connector. Overrides the top-level `replicaCount`. Adds failover, not throughput -- raise `maxTasks` for throughput. |
| connectors[0].maxTasks | int | `1` | Number of tasks for this connector |
| connectors[0].connectorClass | string | `"io.lenses.streamreactor.connect.aws.s3.source.S3SourceConnector"` | Extra connector properties specific to this connector entry |
| connectors[0].properties | object | `{"connect.s3.aws.auth.mode":"Credentials","connect.s3.aws.region":"us-east-1","connect.s3.kcql":"INSERT INTO connect_s3_default SELECT * FROM s3-source-bucket:input STOREAS `AVRO`","connect.s3.source.extension.includes":"avro"}` | Connector properties |
| connectors[0].secretProperties | object | `{"connect.s3.aws.access.key":"","connect.s3.aws.secret.key":""}` | Sensitive connector properties, such as credentials. These are merged into `properties` (taking precedence on duplicate keys) to form the final connector config, which is stored in a Kubernetes Secret instead of the ConfigMap. |
| connectors[0].startFromTimestamp | string | `""` | Optional ISO 8601 time (e.g. `2026-11-30T00:00:00Z`). When the connector is first created, the bucket is listed and every source partition is seeded at its newest file last modified before this time, so only files uploaded later are read; entries in `initialOffsets` take precedence. Partitions are derived the way the connector's partition discovery creates them (`connect.s3.source.partition.search.recurse.levels` and `...excludes`). Requires `connect.s3.aws.auth.mode: Credentials`. Seeded files are assumed to hold one record each: for files with more records the rest of each seeded file is read once more. Only applied when the connector does not yet exist. |
| networkpolicy | object | `{"egress":[{"to":[{"ipBlock":{"cidr":"0.0.0.0/0","except":["10.0.0.0/8","192.168.0.0/16","172.16.0.0/12"]}}]},{"ports":[{"port":53,"protocol":"UDP"},{"port":53,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-kafka-kafka-bootstrap"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-kafka-schema-registry"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"kube-system"}},"podSelector":{"matchLabels":{"k8s-app":"kube-dns"}}}]}],"policyTypes":["Egress"]}` | Network policy defines who can access this application and who this application has access to |
