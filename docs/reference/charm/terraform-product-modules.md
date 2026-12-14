(reference-landscape-product-modules-landscape-scalable)=

# Landscape Scalable product module

The Landscape Scalable product module deploys a complete self-hosted Landscape environment, including the Landscape Server charm and its supporting applications and integrations. See {ref}`how-to-terraform-juju-deployment` for deployment instructions.

**Select your Landscape Server version:**

`````{tab-set}

````{tab-item} Landscape Server 24.04 LTS

This reference covers the module on the `24.04` branch of the `landscape-server-operator` repository. See the [24.04 branch](https://github.com/canonical/landscape-server-operator/tree/24.04) for its implementation.

```{include} _includes/terraform-product-module-24.04.md
```

````

````{tab-item} Landscape Server 26.04 LTS

This reference covers the module on the `26.04` branch of the `landscape-server-operator` repository. See the [module source](https://github.com/canonical/landscape-server-operator/tree/26.04/terraform/product/modules/landscape-scalable) for its implementation.

```{include} _includes/terraform-product-module-26.04.md
```

````

````{tab-item} Landscape Server latest stable (latest-stable/stable channel)

This reference covers the module on the `main` branch of the `landscape-server-operator` repository. See the [module source](https://github.com/canonical/landscape-server-operator/tree/main/terraform/product/modules/landscape-scalable) for its implementation.

```{include} _includes/terraform-product-module-latest-stable.md
```

````

`````
