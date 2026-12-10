(reference-charm-terraform-charm-module)=

# Landscape Server charm Terraform module

The Landscape Server charm Terraform module is a reusable Terraform module for deploying the Landscape Server charm with Juju. Use it when you want to include Landscape Server as a component in a larger Terraform deployment.

This reference covers the module on the `24.04` branch of the `landscape-server-operator` repository for Landscape 24.04 LTS. See the [module source](https://github.com/canonical/landscape-server-operator/tree/24.04/terraform/charm) for its implementation, and {ref}`how-to-terraform-juju-deployment` for an example of deploying Landscape with Terraform.

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
|------|---------|
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.10 |
| <a name="requirement_juju"></a> [juju](#requirement\_juju) | >= 1.5.6, < 2.0 |

## Providers

| Name | Version |
|------|---------|
| <a name="provider_juju"></a> [juju](#provider\_juju) | 1.5.7 |

## Modules

No modules.

## Resources

| Name | Type |
|------|------|
| [juju_application.landscape_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_charm.landscape_server](https://registry.terraform.io/providers/juju/juju/latest/docs/data-sources/charm) | data source |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| <a name="input_app_name"></a> [app\_name](#input\_app\_name) | Name of the application in the Juju model. | `string` | `"landscape-server"` | no |
| <a name="input_base"></a> [base](#input\_base) | The operating system on which to deploy. | `string` | `"ubuntu@24.04"` | no |
| <a name="input_channel"></a> [channel](#input\_channel) | The channel to use when deploying a charm. | `string` | `"24.04/stable"` | no |
| <a name="input_charm_name"></a> [charm\_name](#input\_charm\_name) | The name of the charm to be deployed. | `string` | `"landscape-server"` | no |
| <a name="input_config"></a> [config](#input\_config) | Application config. Details about available options can be found at https://charmhub.io/landscape-server/configurations. | `map(string)` | `{}` | no |
| <a name="input_constraints"></a> [constraints](#input\_constraints) | Juju constraints to apply for this application. | `string` | `"arch=amd64"` | no |
| <a name="input_machines"></a> [machines](#input\_machines) | Set of machine IDs to deploy units to. When specified, the 'units' variable is ignored. | `set(string)` | `null` | no |
| <a name="input_model_uuid"></a> [model\_uuid](#input\_model\_uuid) | UUID of a Juju model. | `string` | n/a | yes |
| <a name="input_revision"></a> [revision](#input\_revision) | Revision number of the charm. When null, resolve the latest revision for the selected channel, base, and architecture during planning. | `number` | `null` | no |
| <a name="input_units"></a> [units](#input\_units) | Number of units to deploy. Ignored when 'machines' is set. | `number` | `1` | no |

## Outputs

| Name | Description |
|------|-------------|
| <a name="output_app_name"></a> [app\_name](#output\_app\_name) | Name of the deployed application. |
| <a name="output_provides"></a> [provides](#output\_provides) | Map of integration endpoints this charm provides. |
| <a name="output_requires"></a> [requires](#output\_requires) | Map of integration endpoints this charm requires. |
<!-- END_TF_DOCS -->
