---
myst:
  html_meta:
    description: "Deploy Landscape 24.04 LTS with Terraform and Juju using the Landscape Scalable product module. Covers single-unit and high-availability deployments, pinned charm revisions, and HAProxy SSL configuration."
---

(how-to-terraform-juju-deployment)=
(how-to-juju-installation)=

# How to deploy Landscape with Terraform and Juju

Landscape can be deployed in a scalable, configurable, and reproducible way by using the Landscape Scalable product module, which is powered by Juju and managed by Terraform.

This guide covers Landscape 24.04 LTS using the `24.04/stable` Landscape Server charm channel and `ppa:landscape/self-hosted-24.04`.

In this deployment, Terraform manages the Landscape applications and their Juju integrations. You must first have a Juju controller and model available, and Terraform then deploys the Landscape module into that model.

## Install prerequisites

Make sure you have `juju` installed. You can install it as a snap with the following command:

```bash
sudo snap install juju --classic
```

Make sure you also have [Terraform](https://developer.hashicorp.com/terraform/tutorials/aws-get-started/install-cli) or [OpenTofu](https://opentofu.org/docs/intro/install/) installed.

```{note}
This guide uses `terraform` for commands, but everything can also be done using `tofu` instead.
If using OpenTofu, consider creating an alias in your shell's configuration file:

    alias terraform=tofu

```

## Bootstrap or select a Juju controller

With Juju installed, use it to bootstrap a cloud by creating a controller. See [the Juju docs on managing and creating controllers](https://canonical.com/juju/docs/juju-cli/latest/howto/manage-controllers/) for more information. The controller must be configured and accessible before proceeding.

## Create a Juju model

Create a Juju model for the Landscape deployment:

```sh
juju add-model landscape
```

Unlike most Terraform Juju provider resources, this module identifies the model by its **UUID**, not its name. Get it with:

```sh
juju show-model landscape
```

Copy the value of `model-uuid`.

```{tip}
If you have [`jq`](https://github.com/jqlang/jq) installed:

    juju show-model landscape --format=json | jq -r '.landscape["model-uuid"]'
```

## Create the Terraform configuration

The Landscape Scalable product module is a Terraform module that deploys the Landscape Server charm and the applications it depends on, using Juju. It lives at `terraform/product/modules/landscape-scalable` in the `landscape-server-operator` repository. See the [module README](https://github.com/canonical/landscape-server-operator/tree/24.04/terraform/product/modules/landscape-scalable) for its specific inputs and outputs.

Clone the `landscape-server-operator` repository, which contains the module itself along with a ready-to-use Terraform root configuration for it:

```sh
git clone --branch 24.04 https://github.com/canonical/landscape-server-operator.git
cd landscape-server-operator/terraform/product/modules/landscape-scalable
```

```{tip}
The `24.04` branch receives updates. For a reproducible module version, pin a specific commit from that branch. The charm revisions are pinned separately in the variable file.
```

Open `terraform.legacy.tfvars` and set `landscape_server.config.root_url` to your own domain name, for example `https://landscape.example.com/`. If `root_url` is left unset, the 24.04 charm falls back to the address of the first HAProxy unit, which is usually not what you want.

The file deploys the following applications. The pinned channels and revisions are the ones deployment-tested for 24.04 on `amd64`:

| Application | Channel | Revision | Base |
|---|---|---|---|
| `landscape-server` | `24.04/stable` | 134 | `ubuntu@24.04` |
| `postgresql` | `14/stable` | 1217 | `ubuntu@22.04` |
| `rabbitmq-server` | `3.12/stable` | 294 | `ubuntu@24.04` |
| `haproxy` | `latest/stable` | 147 | `ubuntu@24.04` |

The file also sets `landscape_debarchive`, `landscape_task_handler`, and `pgbouncer` to `null`. These components do not exist in Landscape 24.04 and must stay `null`.

```{warning}
Setting `min_install = "true"` configures the deployment to not install the `landscape-hashids` package, which means the hash-id database will not be set up, resulting in slower package reporting. This should not be used for production deployments.
```

## Initialize and apply the Terraform plan

Initialize the working directory so Terraform can download the required providers:

```sh
terraform init
```

Then, review and apply the plan, supplying the Juju model UUID and the legacy variable file:

```sh
terraform apply -var model_uuid=<model-uuid> -var-file=terraform.legacy.tfvars
```

Terraform owns the Juju model it deploys into. After the initial apply, make changes to application config, channels, revisions, and unit counts by editing `terraform.legacy.tfvars` and applying again, not with `juju config`, `juju refresh`, or `juju add-unit`, which create drift that a later apply will reconcile away.

## Monitor the deployment

After applying the plan, you can monitor the status of the Juju model using `juju status`, for example:

```sh
juju status -m landscape --watch 1s --relations
```

The deployment is complete when every application is `active`. The integrations for a 24.04 deployment are:

- `landscape-server:db` to `postgresql:db-admin` (`pgsql` interface)
- `landscape-server:website` to `haproxy:reverseproxy` (`http` interface)
- `landscape-server:amqp` to `rabbitmq-server:amqp` (`rabbitmq` interface)

## Configure DNS and access the web portal

Once the deployment has finished, get the address of the leader `haproxy` unit:

```bash
juju status -m landscape haproxy/leader
```

HAProxy routes traffic based on the hostname configured in `landscape_server.config.root_url`, not by IP address alone, so point that hostname at the HAProxy unit's address (via DNS, or `curl --resolve`/a `/etc/hosts` entry for testing) and access Landscape using that hostname in your browser.

On a fresh deployment, the portal redirects you to the `/new-standalone-user` page, where you create the initial administrator account. The HAProxy unit serves a self-signed certificate by default, so your browser will warn you; see the SSL section below to configure a certificate browsers and clients trust.

(how-to-juju-ha-installation)=
## Deploying with high availability

The module can be configured for high availability by setting the `units` values of the input applications in `terraform.legacy.tfvars` and applying again. The tested high-availability topology is three units of each application:

```hcl
landscape_server = {
  units = 3
  # ...
}

postgresql = {
  units = 3
  # ...
}

rabbitmq_server = {
  units = 3
  # ...
}

haproxy = {
  units = 3
  # ...
}
```

Do not use `juju add-unit` to scale a Terraform-managed model; the next `terraform apply` would reconcile the drift.

When the apply finishes, verify the deployment:

- `juju status -m landscape --relations` shows three units of each application, all `active`.
- PostgreSQL has one primary and two standby units, replicating. The primary is marked in the `juju status` unit messages.
- RabbitMQ has formed a three-node cluster: `juju ssh rabbitmq-server/leader -- sudo rabbitmqctl cluster_status`.
- Every HAProxy unit answers HTTPS requests on its own address.

```{note}
On the `landscape-server` units, some services run only on the leader unit: `landscape-package-upload`, `landscape-package-search`, and `landscape-cron` show as "Not enabled" on non-leader units. This is expected and not an error.
```

```{important}
Multiple HAProxy units are independent endpoints, not a virtual IP. For client-facing failover, use DNS round-robin across the HAProxy unit addresses or an external load balancer. There is no automatic failover without additional components such as `hacluster` or `keepalived`.
```

## Create an SSL certificate with LetsEncrypt (optional)

If your Landscape instance has a public IP, and your FQDN resolves to that public IP, run the following code to get a valid SSL certificate from LetsEncrypt. Replace `<EMAIL@EXAMPLE.COM>` with an email address where certificate renewal reminders can be sent.

```bash
sudo certbot certonly --standalone -d $FQDN --non-interactive --agree-tos --email <EMAIL@EXAMPLE.COM>
```

This will produce a `fullchain.pem` and `privkey.pem` file which you need for HAProxy SSL termination.

(how-to-header-configure-haproxy-with-ssl-cert)=
## Configure HAProxy with an SSL certificate

By default, the HAProxy application in this deployment uses a self-signed SSL certificate for HTTPS (`ssl_cert = "SELFSIGNED"` in the variable file). Landscape Clients and your browser won't trust this certificate by default.

If you have a valid SSL certificate, configure HAProxy to use it by setting `ssl_cert` and `ssl_key` in the `haproxy` configuration map in `terraform.legacy.tfvars`. `fullchain.pem` is the public, full-chain SSL certificate and `privkey.pem` is the certificate's private key. Both values are base64-encoded:

```hcl
haproxy = {
  # ...
  config = {
    default_timeouts            = "queue 60000, connect 5000, client 120000, server 120000"
    services                    = ""
    ssl_cert                    = "<base64-encoded fullchain.pem>"
    ssl_key                     = "<base64-encoded privkey.pem>"
    global_default_bind_options = "no-tlsv10"
  }
}
```

You can base64-encode the files with:

```bash
base64 fullchain.pem
base64 privkey.pem
```

Apply the plan for the change to take effect:

```sh
terraform apply -var model_uuid=<model-uuid> -var-file=terraform.legacy.tfvars
```

```{warning}
Do not set `ssl_cert` or `ssl_key` with `juju config`. Terraform owns the application configuration, and a later `terraform apply` can revert values set outside the variable file.
```

Once your SSL certificate is in place, your Landscape Clients and browser should trust HTTPS connections to your Landscape Server deployment, so long as your certificate remains valid.
