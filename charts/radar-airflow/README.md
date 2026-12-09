

# radar-airflow

![Version: 0.1.1](https://img.shields.io/badge/Version-0.1.1-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: 1.0.0](https://img.shields.io/badge/AppVersion-1.0.0-informational?style=flat-square)

A Helm chart for Airflow used by RADAR-base

**Homepage:** <https://radar-base.org>

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Heet Sankesara | <heet.sankesara@kcl.ac.uk> | <https://phidatalab.org/team/heet-sankesara/> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-airflow>

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| file://../../external/airflow | airflow | 1.20.0 |
| https://radar-base.github.io/radar-helm-charts | common | 2.x.x |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| fernetKey | string | `""` |  |
| jwtSecret | string | `""` |  |
| apiSecretKey | string | `""` |  |
| connectionSeeder.enabled | bool | `true` |  |
| connections | list | `[]` |  |
| airflow.airflowHome | string | `"/opt/airflow"` |  |
| airflow.defaultAirflowRepository | string | `"apache/airflow"` |  |
| airflow.defaultAirflowTag | string | `"3.1.8"` |  |
| airflow.airflowVersion | string | `"3.1.8"` |  |
| airflow.executor | string | `"CeleryExecutor"` |  |
| airflow.nodeSelector | object | `{}` |  |
| airflow.affinity | object | `{}` |  |
| airflow.tolerations | list | `[]` |  |
| airflow.topologySpreadConstraints | list | `[]` |  |
| airflow.labels | object | `{}` |  |
| airflow.imagePullSecrets | list | `[]` |  |
| airflow.ingress.apiServer.enabled | bool | `true` |  |
| airflow.ingress.apiServer.annotations."cert-manager.io/cluster-issuer" | string | `"self-signed-issuer"` |  |
| airflow.ingress.apiServer.path | string | `"/"` |  |
| airflow.ingress.apiServer.pathType | string | `"ImplementationSpecific"` |  |
| airflow.ingress.apiServer.hosts[0].name | string | `"airflow.localhost"` |  |
| airflow.ingress.apiServer.hosts[0].tls.enabled | bool | `true` |  |
| airflow.ingress.apiServer.hosts[0].tls.secretName | string | `"airflow-tls"` |  |
| airflow.ingress.flower.enabled | bool | `false` |  |
| airflow.ingress.statsd.enabled | bool | `false` |  |
| airflow.ingress.pgbouncer.enabled | bool | `false` |  |
| airflow.env | list | `[]` |  |
| airflow.volumes | list | `[]` |  |
| airflow.volumeMounts | list | `[]` |  |
| airflow.secret[0].envName | string | `"AIRFLOW__API_AUTH__JWT_SECRET"` |  |
| airflow.secret[0].secretName | string | `"airflow-jwt-secret"` |  |
| airflow.secret[0].secretKey | string | `"jwt-secret"` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__CORE__FERNET_KEY | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__DATABASE__SQL_ALCHEMY_CONN | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW_CONN_AIRFLOW_DB | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__API__SECRET_KEY | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__API_AUTH__JWT_SECRET | bool | `false` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__WEBSERVER__SECRET_KEY | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__CELERY__RESULT_BACKEND | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__CELERY__BROKER_URL | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__ELASTICSEARCH__HOST | bool | `true` |  |
| airflow.enableBuiltInSecretEnvVars.AIRFLOW__OPENSEARCH__HOST | bool | `true` |  |
| airflow.data.metadataSecretName | string | `nil` |  |
| airflow.data.resultBackendSecretName | string | `nil` |  |
| airflow.data.brokerUrlSecretName | string | `nil` |  |
| airflow.data.metadataConnection.user | string | `"postgres"` |  |
| airflow.data.metadataConnection.pass | string | `"postgres"` |  |
| airflow.data.metadataConnection.protocol | string | `"postgresql"` |  |
| airflow.data.metadataConnection.host | string | `nil` |  |
| airflow.data.metadataConnection.port | int | `5432` |  |
| airflow.data.metadataConnection.db | string | `"postgres"` |  |
| airflow.data.metadataConnection.sslmode | string | `"disable"` |  |
| airflow.data.metadataConnection.secretAnnotations | object | `{}` |  |
| airflow.data.resultBackendConnection | string | `nil` |  |
| airflow.data.resultBackendConnectionSecretAnnotations | object | `{}` |  |
| airflow.data.brokerUrl | string | `"redis://radar-redis-replication-master:6379"` |  |
| airflow.data.brokerUrlSecretAnnotations | object | `{}` |  |
| airflow.workers.replicas | int | `1` |  |
| airflow.workers.kubernetes.resources | object | `{}` |  |
| airflow.workers.logGroomerSidecar.enabled | bool | `true` |  |
| airflow.workers.logGroomerSidecar.retentionDays | int | `5` |  |
| airflow.workers.logGroomerSidecar.frequencyMinutes | int | `15` |  |
| airflow.workers.logGroomerSidecar.maxSizePercent | int | `80` |  |
| airflow.scheduler.enabled | bool | `true` |  |
| airflow.scheduler.replicas | int | `1` |  |
| airflow.apiServer.enabled | bool | `true` |  |
| airflow.apiServer.replicas | int | `1` |  |
| airflow.apiServer.hpa.enabled | bool | `false` |  |
| airflow.apiServer.hpa.minReplicaCount | int | `1` |  |
| airflow.apiServer.hpa.maxReplicaCount | int | `5` |  |
| airflow.apiServer.hpa.metrics[0].type | string | `"Resource"` |  |
| airflow.apiServer.hpa.metrics[0].resource.name | string | `"cpu"` |  |
| airflow.apiServer.hpa.metrics[0].resource.target.type | string | `"Utilization"` |  |
| airflow.apiServer.hpa.metrics[0].resource.target.averageUtilization | int | `50` |  |
| airflow.apiServer.hpa.behavior | object | `{}` |  |
| airflow.triggerer.enabled | bool | `true` |  |
| airflow.triggerer.replicas | int | `1` |  |
| airflow.triggerer.logGroomerSidecar.enabled | bool | `true` |  |
| airflow.triggerer.logGroomerSidecar.retentionDays | int | `5` |  |
| airflow.triggerer.logGroomerSidecar.frequencyMinutes | int | `15` |  |
| airflow.triggerer.logGroomerSidecar.maxSizePercent | int | `80` |  |
| airflow.dagProcessor.enabled | string | `nil` |  |
| airflow.dagProcessor.dagBundleConfigList[0].name | string | `"dags-folder"` |  |
| airflow.dagProcessor.dagBundleConfigList[0].classpath | string | `"airflow.dag_processing.bundles.local.LocalDagBundle"` |  |
| airflow.dagProcessor.dagBundleConfigList[0].kwargs | object | `{}` |  |
| airflow.dagProcessor.replicas | int | `1` |  |
| airflow.statsd.configMapAnnotations | object | `{}` |  |
| airflow.statsd.enabled | bool | `true` |  |
| airflow.ports.flowerUI | int | `5555` |  |
| airflow.ports.airflowUI | int | `8080` |  |
| airflow.ports.workerLogs | int | `8793` |  |
| airflow.ports.triggererLogs | int | `8794` |  |
| airflow.ports.redisDB | int | `6379` |  |
| airflow.ports.statsdIngest | int | `9125` |  |
| airflow.ports.statsdScrape | int | `9102` |  |
| airflow.ports.pgbouncer | int | `6543` |  |
| airflow.ports.pgbouncerScrape | int | `9127` |  |
| airflow.ports.apiServer | int | `8080` |  |
| airflow.config.core.dags_folder | string | `"{{ include \"airflow_dags\" . }}"` |  |
| airflow.config.core.test_connection | string | `"Enabled"` |  |
| airflow.config.core.dagbag_import_timeout | string | `"420"` |  |
| airflow.config.core.executor | string | `"{{ .Values.executor }}"` |  |
| airflow.config.core.auth_manager | string | `"airflow.providers.fab.auth_manager.fab_auth_manager.FabAuthManager"` |  |
| airflow.dags.mountPath | string | `nil` |  |
| airflow.dags.persistence.annotations | object | `{}` |  |
| airflow.dags.persistence.enabled | bool | `false` |  |
| airflow.dags.persistence.size | string | `"1Gi"` |  |
| airflow.dags.persistence.storageClassName | string | `nil` |  |
| airflow.dags.persistence.accessMode | string | `"ReadWriteOnce"` |  |
| airflow.dags.persistence.existingClaim | string | `nil` |  |
| airflow.dags.persistence.subPath | string | `nil` |  |
| airflow.dags.gitSync.enabled | bool | `true` |  |
| airflow.dags.gitSync.repo | string | `"https://github.com/RADAR-base/radar-airflow-dynamic-config"` |  |
| airflow.dags.gitSync.branch | string | `"main"` |  |
| airflow.dags.gitSync.rev | string | `"HEAD"` |  |
| airflow.dags.gitSync.depth | int | `1` |  |
| airflow.dags.gitSync.maxFailures | int | `0` |  |
| airflow.dags.gitSync.subPath | string | `"airflow-dynamic-config/"` |  |
| airflow.dags.gitSync.resources.requests.cpu | string | `"10m"` |  |
| airflow.dags.gitSync.resources.requests.memory | string | `"32Mi"` |  |
| airflow.dags.gitSync.resources.limits.memory | string | `"128Mi"` |  |
| gatewayAPI.enabled | bool | `false` | Enable a Gateway API HTTPRoute for the Airflow API Server (alternative to ingress) |
| gatewayAPI.annotations | object | `{}` |  |
| gatewayAPI.parentRef | object | `{"name":"radar-base-k8s-gateway","namespace":""}` | Name/namespace of the Gateway that the HTTPRoute attaches to. The Gateway itself is a shared resource and must be created separately (not by this chart). |
| gatewayAPI.hostnames | list | `["airflow.localhost"]` | HTTPRoute hostnames. Must be provided if gatewayAPI.enabled is true |
| gatewayAPI.https.port | int | `443` |  |
| gatewayAPI.https.sectionName | string | `""` |  |
| gatewayAPI.pathType | string | `"PathPrefix"` |  |
| gatewayAPI.path | string | `"/"` |  |
| gatewayAPI.port | int | `8080` | Port of the radar-airflow-api-server Service |
| gatewayAPI.filters | list | `[]` |  |
| gatewayAPI.httpsRedirect.enabled | bool | `true` |  |
| gatewayAPI.httpsRedirect.port | int | `80` |  |
| gatewayAPI.httpsRedirect.sectionName | string | `""` |  |
| gatewayAPI.httpsRedirect.statusCode | int | `301` |  |

----------------------------------------------
Autogenerated from chart metadata using [helm-docs v1.14.2](https://github.com/norwoodj/helm-docs/releases/v1.14.2)
