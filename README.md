# Helm Infra

A Helm chart repository for managing web application dependencies. Charts are available as OCI packages and through a public Helm repository hosted on GitHub Pages.

## Components

<!-- chart-packages:start -->
| Chart | Version | App version | Description | Values |
| --- | --- | --- | --- | --- |
| `mysql` | `0.1.1` | `11.4` | MariaDB STS helm chart. | [values](charts/mariadb/values.yaml) |
<!-- chart-packages:end -->

## Packages

OCI packages: [GHCR](https://github.com/pavlozt?tab=packages)

Helm repository: <https://pavlozt.github.io/helminfra>

## Usage

### Add a subchart

This example shows how to add a chart package to the `dependencies` section of a parent chart. In `Chart.yaml`, add the chart in this format:

```yaml
apiVersion: v2
name: my-app
version: 0.1.0
dependencies:
  - name: mysql
    version: 0.1.0
    repository: oci://ghcr.io/pavlozt/helminfra
```

Then run `helm dependency update` in the parent chart folder. This command downloads and adds the chart package:

```sh
helm dependency update
```

In the values file for the parent chart, add the needed chart settings after the chart is downloaded (for `mysql`). For example, set database values:

```yaml
# values.yaml for the parent chart
mysql:
  auth:
    rootPassword: change-me
    database: app_db
    username: app_user
    password: app-password
  persistence:
    storageClass: standard
    size: 20Gi
```

The `mysql` chart has its own `values` file for the chart settings. The full chart settings are in [charts/mariadb/values.yaml](charts/mariadb/values.yaml).

### Install from GHCR (OCI)

For an OCI package, use its OCI address:

```sh
helm install my-mysql oci://ghcr.io/pavlozt/helminfra/mysql --version 0.1.0
```

View the metadata or download the chart:

```sh
helm show chart oci://ghcr.io/pavlozt/helminfra/mysql --version 0.1.0
helm pull oci://ghcr.io/pavlozt/helminfra/mysql --version 0.1.0
```

### Classic Helm repository

Add the GitHub Pages repository and update it, then search for the available `mysql` chart:

```sh
helm repo add helminfra https://pavlozt.github.io/helminfra
helm repo update helminfra
helm search repo helminfra/mysql
```
