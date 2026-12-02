

# radar-rest-sources-backend
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-rest-sources-backend)](https://artifacthub.io/packages/helm/radar-base/radar-rest-sources-backend)

![Version: 1.6.2](https://img.shields.io/badge/Version-1.6.2-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: 4.5.2](https://img.shields.io/badge/AppVersion-4.5.2-informational?style=flat-square)

A Helm chart for the backend application of RADAR-base Rest Sources Authorizer

**Homepage:** <https://radar-base.org>

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Pim van Nierop | <pim@thehyve.nl> | <https://www.thehyve.nl/experts/pim-van-nierop> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-rest-sources-backend>
* <https://github.com/RADAR-base/RADAR-Rest-Source-Auth>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+
* When `gatewayAPI.enabled=true`: the Gateway API CRDs and a Gateway Controller (e.g. NGINX Gateway Fabric) must already be installed in the cluster, and the shared parent Gateway `radar-base-k8s-gateway` must exist — it can be created via the [gateway-api](https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/gateway-api) chart

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| https://radar-base.github.io/radar-helm-charts | common | 2.x.x |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| replicaCount | int | `2` | Number of radar-rest-sources-backend replicas to deploy |
| image.registry | string | `"ghcr.io"` | Image registry |
| image.repository | string | `"radar-base/radar-rest-source-auth/radar-rest-source-auth-backend"` | Image repository |
| image.tag | string | `nil` | Image tag (immutable tags are recommended) Overrides the image tag whose default is the chart appVersion. |
| image.digest | string | `""` | Image digest in the way sha256:aa.... Please note this parameter, if set, will override the tag |
| image.pullPolicy | string | `"IfNotPresent"` | Image pull policy |
| image.pullSecrets | list | `[]` | Optionally specify an array of imagePullSecrets. Secrets must be manually created in the namespace. e.g: pullSecrets:   - myRegistryKeySecretName  |
| imagePullSecrets | list | `[]` | Docker registry secret names as an array |
| nameOverride | string | `""` | String to partially override radar-rest-sources-backend.fullname template with a string (will prepend the release name) |
| fullnameOverride | string | `""` | String to fully override radar-rest-sources-backend.fullname template with a string |
| podSecurityContext | object | `{}` | Configure radar-rest-sources-backend pods' Security Context |
| securityContext | object | `{}` | Configure radar-rest-sources-backend containers' Security Context |
| service.type | string | `"ClusterIP"` | Kubernetes Service type |
| service.port | int | `8080` | radar-rest-sources-backend port |
| disable_tls | bool | `false` | Disable TLS (reconfigures Ingress) |
| advertised_protocol | string | `"https"` | The protocol in advertised URIs (https, http) |
| ingress.enabled | bool | `true` | Enable ingress controller resource |
| ingress.annotations | object | check values.yaml | Annotations that define default ingress class, certificate issuer and session configuration |
| ingress.path | string | `"/rest-sources/backend"` | Path within the url structure |
| ingress.pathType | string | `"ImplementationSpecific"` | Ingress Path type |
| ingress.ingressClassName | string | `"nginx"` | IngressClass that will be used to implement the Ingress (Kubernetes 1.18+) |
| ingress.hosts | list | `["localhost"]` | Hosts to accept requests from |
| ingress.tls.secretName | string | `"radar-base-tls"` | TLS Secret Name |
| gatewayAPI.enabled | bool | `false` | Enable Gateway API HTTPRoute resource (alternative to ingress). Opt-in: requires the Gateway API CRDs and a Gateway controller to be installed. NOTE: the ingress's cookie-based session affinity (nginx.ingress.kubernetes.io/affinity and related session-cookie-* annotations) has no HTTPRoute-annotation equivalent and is NOT replicated here; Gateway API session persistence is a separate, still-experimental field. |
| gatewayAPI.annotations | object | `{}` | Annotations to add to the HTTPRoute |
| gatewayAPI.parentRef | object | `{"name":"radar-base-k8s-gateway","namespace":""}` | Parent Gateway that the HTTPRoute attaches to. The Gateway itself is a shared resource and must be created separately (not by this chart). |
| gatewayAPI.parentRef.name | string | `"radar-base-k8s-gateway"` | Name of the Gateway |
| gatewayAPI.parentRef.namespace | string | `""` | Namespace of the Gateway (defaults to the release namespace when empty) |
| gatewayAPI.hostnames | list | `["{{ .Values.serverName }}"]` | Hostnames the HTTPRoutes accept requests for (must intersect the Gateway listener hostnames). String values support Helm templating (tpl); defaults to serverName so deployments override it the same way as ingress.hosts. |
| gatewayAPI.https | object | `{"port":443,"sectionName":""}` | HTTPS listener on the Gateway that the main route attaches to |
| gatewayAPI.https.port | int | `443` | Listener port (empty attaches to all matching listeners) |
| gatewayAPI.https.sectionName | string | `""` | Listener sectionName on the Gateway (optional) |
| gatewayAPI.pathType | string | `"PathPrefix"` | Path match type (PathPrefix, Exact or RegularExpression) |
| gatewayAPI.path | string | `"/rest-sources/backend"` | Path to match within the URL structure |
| gatewayAPI.filters | list | `[]` | Additional HTTPRoute filters (e.g. URLRewrite, RequestHeaderModifier) |
| gatewayAPI.httpsRedirect | object | `{"enabled":true,"port":80,"sectionName":"","statusCode":301}` | HTTP->HTTPS redirect route (equivalent to nginx force-TLS behaviour) |
| gatewayAPI.httpsRedirect.enabled | bool | `true` | Enable a second HTTPRoute that 301-redirects HTTP traffic to HTTPS |
| gatewayAPI.httpsRedirect.port | int | `80` | HTTP listener port on the Gateway to attach the redirect to |
| gatewayAPI.httpsRedirect.sectionName | string | `""` | Listener sectionName on the Gateway (optional) |
| gatewayAPI.httpsRedirect.statusCode | int | `301` | Redirect HTTP status code |
| resources.requests | object | `{"cpu":"100m","memory":"400Mi"}` | CPU/Memory resource requests |
| nodeSelector | object | `{}` | Node labels for pod assignment |
| tolerations | list | `[]` | Toleration labels for pod assignment |
| affinity | object | `{}` | Affinity labels for pod assignment |
| extraEnvVars | list | `[]` | Extra environment variables |
| customLivenessProbe | object | `{}` | Custom livenessProbe that overrides the default one |
| livenessProbe.enabled | bool | `true` | Enable livenessProbe |
| livenessProbe.initialDelaySeconds | int | `5` | Initial delay seconds for livenessProbe |
| livenessProbe.periodSeconds | int | `30` | Period seconds for livenessProbe |
| livenessProbe.timeoutSeconds | int | `30` | Timeout seconds for livenessProbe |
| livenessProbe.successThreshold | int | `1` | Success threshold for livenessProbe |
| livenessProbe.failureThreshold | int | `3` | Failure threshold for livenessProbe |
| customReadinessProbe | object | `{}` | Custom readinessProbe that overrides the default one |
| readinessProbe.enabled | bool | `true` | Enable readinessProbe |
| readinessProbe.initialDelaySeconds | int | `5` | Initial delay seconds for readinessProbe |
| readinessProbe.periodSeconds | int | `30` | Period seconds for readinessProbe |
| readinessProbe.timeoutSeconds | int | `30` | Timeout seconds for readinessProbe |
| readinessProbe.successThreshold | int | `1` | Success threshold for readinessProbe |
| readinessProbe.failureThreshold | int | `3` | Failure threshold for readinessProbe |
| customStartupProbe | object | `{}` | Custom startupProbe that overrides the default one |
| startupProbe.enabled | bool | `true` | Enable startupProbe |
| startupProbe.initialDelaySeconds | int | `5` | Initial delay seconds for startupProbe |
| startupProbe.periodSeconds | int | `10` | Period seconds for startupProbe |
| startupProbe.timeoutSeconds | int | `30` | Timeout seconds for startupProbe |
| startupProbe.successThreshold | int | `1` | Success threshold for startupProbe |
| startupProbe.failureThreshold | int | `30` | Failure threshold for startupProbe |
| networkpolicy | object | check `values.yaml` | Network policy defines who can access this application and who this applications has access to |
| authorizer.tokenExpiryTimeInMinutes | int | `15` | Within how many minutes an online authorization attempt should be finalized. Steps: logging in to Fitbit, returning to the authorizer. |
| authorizer.persistentTokenExpiryInMin | int | `7200` | Within how many minutes an authorization attempt by a participant should be finalized. Steps: passing token to participant, them logging in to Fitbit, and returning to the authorizer. |
| postgres.host | string | `nil` | host name of the postgres db |
| postgres.port | string | `nil` | port of the postgres db |
| postgres.database | string | `nil` | database name |
| postgres.urlSecret | object | `{"key":"jdbc-uri","name":"radar-cloudnative-postgresql-restsourceauthorizer"}` | Kubernetes secret containing the database JDBC Connection url (disables use of 'host', 'port' and 'database' values). |
| postgres.user | string | `nil` | postgres user |
| postgres.userSecret | object | `{"key":"username","name":"radar-cloudnative-postgresql-restsourceauthorizer"}` | Kubernetes secret containing the database user (disables use of 'user' value). |
| postgres.password | string | `nil` | password of the postgres user |
| postgres.passwordSecret | object | `{"key":"password","name":"radar-cloudnative-postgresql-restsourceauthorizer"}` | Kubernetes secret containing the database password (disables use of 'password' value). |
| postgres.connection_parameters | string | `""` | Additional JDBC connection parameters e.g. sslmode=verify-full. Ignored when using 'urlSecret'. |
| postgres.ssl.enabled | bool | `false` | set to true of the connecting to postgres using SSL |
| postgres.ssl.keystorepassword | string | `"keystorepassword"` |  |
| restSourceClientSubscriptions.googlehealth.enabled | bool | `true` | Master switch for per-user subscription management, without having to unset the service account |
| restSourceClientSubscriptions.googlehealth.apiBaseUrl | string | `"https://health.googleapis.com/v4"` | Base URL of the Google Health API |
| restSourceClientSubscriptions.googlehealth.googleCloudProjectId | string | `""` | Google Cloud project that owns the Health API subscriber. Required when `restSourceClientSubscriptions.googlehealth.enabled` is true. |
| restSourceClientSubscriptions.googlehealth.subscriberId | string | `""` | Subscriber id the per-user subscriptions hang off. MUST match `googlehealth.subscriberId` in the radar-push-endpoint chart, which registers that subscriber. |
| restSourceClientSubscriptions.googlehealth.reconcileIntervalMinutes | int | `5` | How often, in minutes, the background reconcile compares local state against Google's subscriptions |
| restSourceClientSubscriptions.googlehealth.reconcileMaxDeletesPerPass | int | `20` | If a single reconcile pass would delete more orphaned subscriptions than this, it skips deletion and warns instead. Zero or less disables the cap. |
| restSourceClientSubscriptions.googlehealth.serviceAccountKey | string | `""` | Google service-account JSON used to manage the subscriptions. Without it, subscription management stays inactive. The chart mounts it at a fixed path, so only the key itself is configurable. |
| restSourceClientSubscriptions.googlehealth.dataTypes | list | `["steps","heart-rate","heart-rate-variability","daily-resting-heart-rate","respiratory-rate-sleep-summary","daily-sleep-temperature-derivations","sleep","exercise","floors","sedentary-period","activity-level"]` | Data types each per-user subscription subscribes to. MUST stay identical to `googlehealth.triggerDataTypes` in the radar-push-endpoint chart, which configures the shared subscriber these subscriptions hang off — a type present here but not there never yields a webhook trigger. Only valid trigger types may be listed; anything else makes Google reject the create outright. |
| redis.uri | string | `"redis://radar-redis-replication-master:6379"` | URI of the redis database |
| serverName | string | `"localhost"` | Resolvable server name, needed to find the advertised URL and callback URL |
| managementportal_url | string | `"http://management-portal:8080/managementportal"` | URL of the Management Portal |
| client_secret | string | `"secret"` | OAuth2 client secret of the radar-rest-sources-backend client from Management Portal |
| public_key_endpoints | list | `["http://radar-hydra-public:4444/.well-known/jwks.json"]` | List of public key endpoints for token verification |
| auth_url | string | `"http://radar-hydra-public:4444/oauth2/token"` | Auth url for MP client |
| restSourceClients.fitbit.enable | bool | `false` | set to true, if Fitbit client should be used |
| restSourceClients.fitbit.sourceType | string | `"FitBit"` | Type of the data sources |
| restSourceClients.fitbit.authorizationEndpoint | string | `"https://www.fitbit.com/oauth2/authorize"` | Authorization endpoint for Fitbit authentication and authorization |
| restSourceClients.fitbit.tokenEndpoint | string | `"https://api.fitbit.com/oauth2/token"` | Token endpoint to request access-token from FitBit |
| restSourceClients.fitbit.clientId | string | `nil` | FitBit client id |
| restSourceClients.fitbit.clientSecret | string | `nil` | FitBit client secret |
| restSourceClients.fitbit.scope | string | `"activity heartrate sleep profile"` | List of scopes of the data that should be collected from Fitbit. For details, please refer to https://dev.fitbit.com/build/reference/web-api/developer-guide/application-design/#Scopes |
| restSourceClients.garmin.enable | bool | `false` | set to true, if Garmin client should be used |
| restSourceClients.garmin.sourceType | string | `"Garmin"` | Type of the data sources |
| restSourceClients.garmin.authorizationEndpoint | string | `"https://connect.garmin.com/oauth2Confirm"` | Authorization endpoint for Garmin OAuth2 (PKCE) authentication |
| restSourceClients.garmin.tokenEndpoint | string | `"https://diauth.garmin.com/di-oauth2-service/oauth/token"` | Token endpoint to request and refresh access tokens from Garmin |
| restSourceClients.garmin.deregistrationEndpoint | string | `"https://apis.garmin.com/wellness-api/rest/user/registration"` | Endpoint to deregister a user on Garmin to disable receiving push requests |
| restSourceClients.garmin.clientId | string | `"Garmin-clientid"` | Garmin OAuth2 client id |
| restSourceClients.garmin.clientSecret | string | `"Garmin-clientsecret"` | Garmin OAuth2 client secret |
| restSourceClients.oura.enable | bool | `true` | set to true, if Oura client should be used |
| restSourceClients.oura.sourceType | string | `"Oura"` | Type of the data sources |
| restSourceClients.oura.authorizationEndpoint | string | `"https://cloud.ouraring.com/oauth/authorize"` | Authorization endpoint for Oura authentication and authorization |
| restSourceClients.oura.tokenEndpoint | string | `"https://api.ouraring.com/oauth/token"` | Token endpoint to request access-token from Oura |
| restSourceClients.oura.deregistrationEndpoint | string | `"https://api.ouraring.com/oauth/revoke"` |  |
| restSourceClients.oura.clientId | string | `"Oura-clientid"` | Oura client id |
| restSourceClients.oura.clientSecret | string | `"Oura-clientsecret"` | Oura client secret |
| restSourceClients.oura.scope | string | `"daily session heartrate workout tag personal email spo2 ring_configuration"` | List of scopes of the data that should be collected from Oura. For details, please refer to https://cloud.ouraring.com/docs/authentication |
| restSourceClients.huawei.enable | bool | `false` | set to true, if Huawei Health Kit client should be used |
| restSourceClients.huawei.sourceType | string | `"Huawei"` | Type of the data sources |
| restSourceClients.huawei.authorizationEndpoint | string | `"https://oauth-login.cloud.huawei.com/oauth2/v2/authorize"` | Authorization endpoint for Huawei ID authentication and authorization |
| restSourceClients.huawei.tokenEndpoint | string | `"https://oauth-login.cloud.huawei.com/oauth2/v3/token"` | Token endpoint to request access-token from Huawei |
| restSourceClients.huawei.clientId | string | `"Huawei-clientid"` | Huawei Health Kit app (client) id |
| restSourceClients.huawei.clientSecret | string | `"Huawei-clientsecret"` | Huawei Health Kit app (client) secret |
| restSourceClients.huawei.scope | string | `"https://www.huawei.com/healthkit/step.read https://www.huawei.com/healthkit/distance.read https://www.huawei.com/healthkit/calories.read https://www.huawei.com/healthkit/activity.read https://www.huawei.com/healthkit/activehours.read https://www.huawei.com/healthkit/activityrecord.read https://www.huawei.com/healthkit/dailyactivitysummary.read https://www.huawei.com/healthkit/strength.read https://www.huawei.com/healthkit/heartrate.read https://www.huawei.com/healthkit/hearthealth.read https://www.huawei.com/healthkit/oxygensaturation.read https://www.huawei.com/healthkit/pulmonary.read https://www.huawei.com/healthkit/stress.read https://www.huawei.com/healthkit/sleep.read https://www.huawei.com/healthkit/bloodglucose.read https://www.huawei.com/healthkit/bloodpressure.read https://www.huawei.com/healthkit/bodytemperature.read https://www.huawei.com/healthkit/bodyfat.read https://www.huawei.com/healthkit/heightweight.read https://www.huawei.com/healthkit/historydata.open.year"` | List of Health Kit scopes of the data that should be collected by the radar-huawei-connector, space separated. `openid` is prepended by the authorizer. `historydata.open.year` gives access to one year of history. For details, please refer to https://developer.huawei.com/consumer/en/doc/HMSCore-References/scope-mapping-0000001050071707 |
| restSourceClients.huawei.enable | bool | `false` | set to true, if Huawei Health Kit client should be used |
| restSourceClients.huawei.sourceType | string | `"Huawei"` | Type of the data sources |
| restSourceClients.huawei.authorizationEndpoint | string | `"https://oauth-login.cloud.huawei.com/oauth2/v2/authorize"` | Authorization endpoint for Huawei ID authentication and authorization |
| restSourceClients.huawei.tokenEndpoint | string | `"https://oauth-login.cloud.huawei.com/oauth2/v3/token"` | Token endpoint to request access-token from Huawei |
| restSourceClients.huawei.clientId | string | `"Huawei-clientid"` | Huawei Health Kit app (client) id |
| restSourceClients.huawei.clientSecret | string | `"Huawei-clientsecret"` | Huawei Health Kit app (client) secret |
| restSourceClients.huawei.scope | string | `"https://www.huawei.com/healthkit/step.read https://www.huawei.com/healthkit/distance.read https://www.huawei.com/healthkit/calories.read https://www.huawei.com/healthkit/activity.read https://www.huawei.com/healthkit/activehours.read https://www.huawei.com/healthkit/activityrecord.read https://www.huawei.com/healthkit/dailyactivitysummary.read https://www.huawei.com/healthkit/strength.read https://www.huawei.com/healthkit/heartrate.read https://www.huawei.com/healthkit/hearthealth.read https://www.huawei.com/healthkit/oxygensaturation.read https://www.huawei.com/healthkit/pulmonary.read https://www.huawei.com/healthkit/stress.read https://www.huawei.com/healthkit/sleep.read https://www.huawei.com/healthkit/bloodglucose.read https://www.huawei.com/healthkit/bloodpressure.read https://www.huawei.com/healthkit/bodytemperature.read https://www.huawei.com/healthkit/bodyfat.read https://www.huawei.com/healthkit/heightweight.read https://www.huawei.com/healthkit/historydata.open.year"` | List of Health Kit scopes of the data that should be collected by the radar-huawei-connector, space separated. `openid` is prepended by the authorizer. `historydata.open.year` gives access to one year of history. For details, please refer to https://developer.huawei.com/consumer/en/doc/HMSCore-References/scope-mapping-0000001050071707 |
| restSourceClients.huawei.oauthVersion | string | `"OAUTH2"` | OAuth version to use: OAUTH2 for standard OAuth2 flow |
| restSourceClients.google.enable | bool | `true` | set to true, if Google Health client should be used |
| restSourceClients.google.sourceType | string | `"GoogleHealth"` | Type of the data sources |
| restSourceClients.google.authorizationEndpoint | string | `"https://accounts.google.com/o/oauth2/v2/auth"` | Authorization endpoint for Google authentication and authorization |
| restSourceClients.google.tokenEndpoint | string | `"https://oauth2.googleapis.com/token"` | Token endpoint to request access-token from Google |
| restSourceClients.google.clientId | string | `"Google-clientid"` | Google OAuth2 client id (from Google Cloud Console > APIs & Services > Credentials) |
| restSourceClients.google.clientSecret | string | `"Google-clientsecret"` | Google OAuth2 client secret (from Google Cloud Console > APIs & Services > Credentials) |
| restSourceClients.google.scope | string | `"https://www.googleapis.com/auth/googlehealth.activity_and_fitness.readonly https://www.googleapis.com/auth/googlehealth.health_metrics_and_measurements.readonly https://www.googleapis.com/auth/googlehealth.sleep.readonly https://www.googleapis.com/auth/googlehealth.irn.readonly https://www.googleapis.com/auth/googlehealth.ecg.readonly https://www.googleapis.com/auth/googlehealth.settings.readonly https://www.googleapis.com/auth/googlehealth.location.readonly"` | List of scopes of the data that should be collected from Google Health. See https://developers.google.com/health/guides/authorization |
