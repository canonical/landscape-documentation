(reference-charm-terraform-charm-module)=

# Landscape Server charm Terraform module

The Landscape Server charm Terraform module is a reusable Terraform module for deploying the Landscape Server charm with Juju. Use it when you want to include Landscape Server as a component in a larger Terraform deployment. See {ref}`how-to-terraform-juju-deployment` for an example of deploying Landscape with Terraform.

**Select your Landscape Server version:**

`````{tab-set}

````{tab-item} Landscape Server 24.04 LTS

This reference covers the module on the `24.04` branch of the `landscape-server-operator` repository. See the [24.04 branch](https://github.com/canonical/landscape-server-operator/tree/24.04) for its implementation.

```{include} _includes/terraform-charm-module-24.04.md
```

````

````{tab-item} Landscape Server 26.04 LTS

This reference covers the module on the `26.04` branch of the `landscape-server-operator` repository. See the [module source](https://github.com/canonical/landscape-server-operator/tree/26.04/terraform/charm) for its implementation.

```{include} _includes/terraform-charm-module-26.04.md
```

````

````{tab-item} Landscape Server latest stable (latest-stable/stable channel)

This reference covers the module on the `main` branch of the `landscape-server-operator` repository. See the [module source](https://github.com/canonical/landscape-server-operator/tree/main/terraform/charm) for its implementation.

```{include} _includes/terraform-charm-module-latest-stable.md
```

````

`````
