

# radar-keto
[![Artifact HUB](https://img.shields.io/endpoint?url=https://artifacthub.io/badge/repository/radar-keto)](https://artifacthub.io/packages/helm/radar-base/radar-keto)

![Version: 0.1.0](https://img.shields.io/badge/Version-0.1.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: v26.2.0](https://img.shields.io/badge/AppVersion-v26.2.0-informational?style=flat-square)

An Ory Keto Helm chart for RADAR-base. Ory Keto is the relationship-based authorization service behind RADAR-base's permission checks.

**Homepage:** <https://radar-base.org>

## ORY Keto

This chart deploys [ORY Keto](https://www.ory.sh/keto/) (`oryd/keto:v26.2.0`) via a dependency to this chart. Configuration to the ORY Keto chart is passed via the `keto:` key in the values.yaml file; the Keto config itself is under `keto.keto.config`.
Consult the [documentation](https://artifacthub.io/packages/helm/ory/keto) of the Ory Keto chart for additional information.
See the [architecture diagram](../radar-oathkeeper/docs/architecture.html) for who calls Keto.

### Permission model

The Ory Permission Language file is `files/radar.opl.ts`. It is rendered into the ConfigMap `radar-keto-opl` and mounted at `/etc/keto-opl`. It declares the namespaces `User`, `Platform`, `Organization`, `Project`, `Subject` and `Source`. There is no `Organization#platform` relation.
The file is a copy of `keto/radar.opl.ts` from the `radar-auth` artifact named in the `radar-auth-version` annotation of `Chart.yaml`. `.github/bin/check-keto-opl` compares the two.

Keto reads the OPL file at start-up only. After changing it, restart the Keto pods (`kubectl rollout restart deployment radar-keto`); the pod does not roll on its own.

### Prerequisites

- **Database.** Keto needs its own PostgreSQL database. Create it and a Secret `radar-cloudnative-postgresql-keto` with the key `uri` (a DSN, `postgres://user:password@host:5432/keto`). `radar-cloudnative-postgresql` does not create a keto role or database; add them yourself.
- **Hooks.** Migrations run as a pre-install and pre-upgrade Job (`automigration`), so the Secret must exist before `helm install`.

### Exposure

The read API (4466) and the write API (4467) have no Ingress. Write is reachable from `management-portal` only, read from `management-portal`, `radar-self-enrolment-ui-auth` and the platform-backend services (NetworkPolicy `networkpolicy`). The platform-backend pod labels in that policy are assumptions: check them against your deployment, or the policy blocks those services. Set `networkpolicy: null` to render no policy.

### Limits

`limit.max_read_depth` is 10. Keto also limits the width of an expansion to 100 subjects: an object with more than 100 direct subjects in one relation is not fully visible to checks.

### Known noise

The vendored chart defines `keto.config.namespaces` as a list and this chart sets a map, so `helm template` prints `destination ... is a table. Ignoring non-table value`. It is harmless.

### NetworkPolicy callers

The policy admits these callers by pod label, always in the release namespace. platform-backend pods must carry these `app.kubernetes.io/name` labels, or the policy blocks them.

| Caller | Pod label `app.kubernetes.io/name` | Namespace | Port |
|---|---|---|---|
| management-portal (writes) | `management-portal` | release namespace | 4467 |
| management-portal (reads) | `management-portal` | release namespace | 4466 |
| self-enrolment-ui auth app | `radar-self-enrolment-ui-auth` | release namespace | 4466 |
| platform-backend services | `delegate-api`, `user-service`, `project-service`, `config-service`, `data-sources-service` | release namespace | 4466 |

To change a caller (for example a service in another namespace, or other labels), set `networkpolicy.ingress`. Helm replaces lists, so copy the full default list from `values.yaml` and edit the entry:

```yaml
networkpolicy:
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              kubernetes.io/metadata.name: platform
          podSelector:
            matchLabels:
              app.kubernetes.io/name: user-service
      ports:
        - port: 4466
          protocol: TCP
    # ... the other rules from values.yaml
```

## Maintainers

| Name | Email | Url |
| ---- | ------ | --- |
| Yatharth Ranjan | <yatharthranjan89@gmail.com> | <https://www.kcl.ac.uk/people/yatharth-ranjan> |

## Source Code

* <https://github.com/RADAR-base/radar-helm-charts/tree/main/charts/radar-keto>

## Prerequisites
* Kubernetes 1.28+
* Kubectl 1.28+
* Helm 3.1.0+

## Requirements

| Repository | Name | Version |
|------------|------|---------|
| file://../../external/keto | keto | 0.65.0 |

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| keto | object | check `values.yaml` | Ory Keto configuration, passed to the upstream `keto` chart. Keto has no authentication of its own: it is never exposed by an Ingress or HTTPRoute (this chart has no such templates; the upstream `ingress.*` values are kept disabled). |
| keto.keto.automigration | object | `{"enabled":true,"type":"job"}` | Run `keto migrate up` as a pre-install/pre-upgrade Job. |
| networkpolicy | object | `{"egress":[{"ports":[{"port":5432,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-cloudnative-postgresql-cluster"}}}]},{"ports":[{"port":53,"protocol":"UDP"},{"port":53,"protocol":"TCP"}],"to":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"kube-system"}},"podSelector":{"matchLabels":{"k8s-app":"kube-dns"}}}]}],"ingress":[{"from":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"management-portal"}}}],"ports":[{"port":4467,"protocol":"TCP"}]},{"from":[{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"management-portal"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-self-enrolment-ui-auth"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"delegate-api"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"user-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"project-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"config-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"data-sources-service"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"app-config"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-appserver"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-appserver-jersey"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-gateway"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-push-endpoint"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-rest-sources-backend"}}},{"namespaceSelector":{"matchLabels":{"kubernetes.io/metadata.name":"{{ .Release.Namespace }}"}},"podSelector":{"matchLabels":{"app.kubernetes.io/name":"radar-upload-connect-backend"}}}],"ports":[{"port":4466,"protocol":"TCP"}]}],"policyTypes":["Ingress","Egress"]}` | NetworkPolicy for the Keto pods. The write port (4467) accepts only management-portal; the read port (4466) accepts the callers below. Set to `null` to render no policy. Callers are matched by the `app.kubernetes.io/name` pod label in the release namespace. The radar-jersey based services (app-config, appserver, gateway, push-endpoint, rest-sources-backend, upload-connect-backend) check permissions on the read port. |
