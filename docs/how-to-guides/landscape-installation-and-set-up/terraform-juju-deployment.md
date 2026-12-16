---
myst:
  html_meta:
    description: "Deploy Landscape with Terraform and Juju using the Landscape Scalable product module. Covers single-unit and high-availability deployments and HAProxy SSL configuration."
---

(how-to-terraform-juju-deployment)=

# How to deploy Landscape with Terraform and Juju

Landscape can be deployed in a scalable, configurable, and reproducible way by using the {ref}`Landscape Scalable product module <reference-landscape-product-modules-landscape-scalable>`, which is powered by Juju and managed by Terraform.

This guide covers the `24.04` branch of the `landscape-server-operator` repository and the `24.04/stable` Landscape Server charm channel.

By default, the module deploys a single unit of each application. This guide also covers high-availability deployments: if you're deploying with high availability, read {ref}`Deploying with high availability <how-to-juju-ha-installation>` before applying the plan, as unit counts are set in the variable file.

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

The Landscape Scalable product module is a Terraform module that deploys the Landscape Server charm and the applications it depends on, using Juju. It lives at `terraform/product/modules/landscape-scalable` in the `landscape-server-operator` repository, and builds on the lower-level {ref}`Landscape Server charm Terraform module <reference-charm-terraform-charm-module>` (at `terraform/charm` in the same repository). See the {ref}`reference page <reference-landscape-product-modules-landscape-scalable>` for its specific inputs and outputs.

Clone the `landscape-server-operator` repository, which contains the module itself along with a ready-to-use Terraform root configuration for it:

```sh
git clone --branch 24.04 https://github.com/canonical/landscape-server-operator.git
cd landscape-server-operator/terraform/product/modules/landscape-scalable
```

```{tip}
The `24.04` branch may receive updates. For a reproducible module version, pin a specific commit from that branch. Pin the charm revisions separately using the module's `revision` inputs.
```

This directory ships a ready-to-use variable file, `terraform.tfvars`, with the 24.04 channels and revisions.

Open `terraform.tfvars` and adjust it for your deployment, at minimum setting `landscape_server.config.root_url` to your own domain name. For a high-availability deployment, set the number of `units` for each application here too; see {ref}`Deploying with high availability <how-to-juju-ha-installation>`.

```{warning}
Setting `min_install = "true"` configures the deployment to not install the `landscape-hashids` package, which means the hash-id database will not be set up, resulting in slower package reporting. This should not be used for production deployments.
```

### Alternative: vendoring the module into your own Terraform plan

If you're integrating Landscape into a larger, existing Terraform plan instead of deploying it standalone, reference the module by its Git source from your own configuration (for example, in a `main.tf` you create):

```hcl
terraform {
  required_providers {
    juju = {
      source  = "juju/juju"
      version = "~> 1.0"
    }
  }
}

# Uses your local Juju client's active controller by default. See
# https://registry.terraform.io/providers/juju/juju/latest/docs for
# other ways to configure the provider.
provider "juju" {}

variable "model_uuid" {
  type = string
}

module "landscape_scalable" {
  source = "git::https://github.com/canonical/landscape-server-operator//terraform/product/modules/landscape-scalable?ref=24.04"

  model_uuid = var.model_uuid

  landscape_server = {
    channel = "24.04/stable"
    base    = "ubuntu@24.04"
    config = {
      landscape_ppa = "ppa:landscape/self-hosted-24.04"
      root_url      = "https://landscape.example.com/"
    }
  }

  postgresql = {
    channel = "14/stable"
    base    = "ubuntu@22.04"
  }

  haproxy = {
    channel = "latest/stable"
    base    = "ubuntu@24.04"
  }
}
```

## Initialize and apply the Terraform plan

Initialize the working directory so Terraform can download the required providers:

```sh
terraform init
```

Then, review and apply the plan, supplying the Juju model UUID and the variable file:

```sh
terraform apply -var model_uuid=<model-uuid> -var-file=terraform.tfvars
```

## Monitor the deployment

After applying the plan, you can monitor the status of the Juju model using `juju status`, for example:

```sh
juju status -m landscape --watch 1s --relations
```

## Configure DNS and access the web portal

Once the deployment has finished, get the IPv4 address of the leader `haproxy` unit:

```bash
juju status -m landscape haproxy/leader
```

Point the hostname from `landscape_server.config.root_url` at the HAProxy unit's address (via DNS, or `curl --resolve`/a `/etc/hosts` entry for testing) and access Landscape using that hostname in your browser. With multiple HAProxy units, resolve the hostname to every unit's address.

## Get the initial credentials and finish setup (optional)

If provided as variables at apply time, the module's outputs include `admin_email` and `admin_password` (sensitive) for the initial Landscape administrator account, and `registration_key` for registering clients. Retrieve them with:

```sh
terraform output admin_email
terraform output admin_password
terraform output registration_key
```

```{note}
These commands will fail if these values were not set when the plan was applied. In that case, open Landscape in your browser using your `root_url` hostname. You're prompted to create the first administrator account, which becomes the administrator of the "standalone" account.
```

The outputs also include `applications` (the deployed charms). See the {ref}`reference page <reference-landscape-product-modules-landscape-scalable>` for the full list.

(how-to-juju-ha-installation)=
## Deploying with high availability

This module can be configured for high availability by configuring the `units` values of the input applications, for example:

```hcl
landscape_server = {
  units = 3
  config = {
    min_install = "false"
  }
}

postgresql = {
  units = 3
}

rabbitmq_server = {
  units = 3
}

haproxy = {
  units = 3
}
```

HAProxy units do not share an address, each unit has its own IP. Point the hostname from `root_url` at all HAProxy unit addresses (for example, with DNS round-robin) or front them with a virtual IP or load balancer of your own.

Do not use `juju add-unit` to scale a Terraform-managed model; the next `terraform apply` would reconcile the drift.

(how-to-header-configure-haproxy-with-ssl-cert)=
## Configure SSL certificates

The HAProxy application in this deployment uses self-signed SSL certificates by default (`ssl_cert = "SELFSIGNED"` in the variable file). Landscape Clients and your browser won't trust this certificate.

**Option 1: Manual certificate configuration**

```{caution}
Terraform stores the applied configuration, including the private key, in plaintext in its state file. For production deployments, use a remote backend with encryption and access controls, and restrict access to the state.
```

If you have a valid SSL certificate, configure HAProxy to use it by setting `ssl_cert` and `ssl_key` in the `haproxy` configuration map in `terraform.tfvars`. `fullchain.pem` is the public, full-chain SSL certificate and `privkey.pem` is the certificate's private key. Both values are base64-encoded (`base64 fullchain.pem` and `base64 privkey.pem`):

```hcl
haproxy = {
  # ...
  config = {
    # ...
    ssl_cert = "<base64-encoded fullchain.pem>"
    ssl_key  = "<base64-encoded privkey.pem>"
    # ...
  }
}
```

Do not commit `terraform.tfvars` to version control if it contains the private key. If you need to commit the rest of the file, you could move the entire `haproxy` block into a separate, uncommitted file passed via a second `-var-file` flag (since later files override earlier values completely), or inject the sensitive values from a secrets manager or your CI/CD system.

Apply the plan for the change to take effect:

```sh
terraform apply -var model_uuid=<model-uuid> -var-file=terraform.tfvars
```

```{warning}
Do not set `ssl_cert` or `ssl_key` with `juju config`. Terraform owns the application configuration, and a later `terraform apply` can revert values set outside the variable file.
```

**Option 2: Let's Encrypt with certbot**

HAProxy already occupies ports 80 and 443 on the HAProxy units, so the usual `certbot --standalone` HTTP challenge cannot run on the same machines. Use the DNS challenge instead, which needs no ports on the deployment:

```bash
sudo certbot certonly --manual --preferred-challenges dns -d $FQDN --agree-tos --email admin@example.com
```

Certbot prompts you to create a DNS TXT record for the domain; create it with your DNS provider to complete the validation. For automated issuance and renewal, use a [certbot DNS plugin](https://eff-certbot.readthedocs.io/en/stable/using.html#dns-plugins) for your provider instead of `--manual`.

This produces `fullchain.pem` and `privkey.pem` files under `/etc/letsencrypt/live/$FQDN/`. Configure HAProxy with them as in Option 1, then apply the plan.

```{note}
Certificate renewal must be handled manually. Newer releases support automatic certificate management via the `tls-certificates` interface.
```

Once your SSL certificate is in place, your Landscape Clients and browser should trust HTTPS connections to your Landscape Server deployment, so long as your certificate remains valid.
