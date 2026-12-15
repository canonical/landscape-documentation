<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
|------|---------|
| terraform | >= 1.10 |
| juju | >= 1.5.6, < 2.0 |

## Providers

| Name | Version |
|------|---------|
| juju | >= 1.5.6, < 2.0 |

## Resources

| Name | Type |
|------|------|
| [juju_application.landscape_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_charm.landscape_server](https://registry.terraform.io/providers/juju/juju/latest/docs/data-sources/charm) | data source |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| app\_name | Name of the application in the Juju model. | `string` | `"landscape-server"` | no |
| base | The operating system on which to deploy. | `string` | `"ubuntu@24.04"` | no |
| channel | The channel to use when deploying a charm. | `string` | `"24.04/stable"` | no |
| charm\_name | The name of the charm to be deployed. | `string` | `"landscape-server"` | no |
| config | Application config. Details about available options can be found at https://charmhub.io/landscape-server/configurations. | `map(string)` | `{}` | no |
| constraints | Juju constraints to apply for this application. | `string` | `"arch=amd64"` | no |
| machines | Set of machine IDs to deploy units to. When specified, the 'units' variable is ignored. | `set(string)` | `null` | no |
| model\_uuid | UUID of a Juju model. | `string` | n/a | yes |
| revision | Revision number of the charm. When null, resolve the latest revision for the selected channel, base, and architecture during planning. | `number` | `null` | no |
| units | Number of units to deploy. Ignored when 'machines' is set. | `number` | `1` | no |

## Outputs

| Name | Description |
|------|-------------|
| app\_name | Name of the deployed application. |
| provides | Map of integration endpoints this charm provides. |
| requires | Map of integration endpoints this charm requires. |
<!-- END_TF_DOCS -->