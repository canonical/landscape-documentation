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

## Modules

| Name | Source | Version |
|------|--------|---------|
| haproxy | git::https://github.com/canonical/haproxy-operator.git//terraform/charm/haproxy | haproxy-rev555 |
| landscape\_server | ../../../charm | n/a |
| postgresql | git::https://github.com/canonical/postgresql-operator.git//terraform | v16/1.376.0 |

## Resources

| Name | Type |
|------|------|
| [juju_application.landscape_debarchive](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_application.landscape_task_handler](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_application.pgbouncer_debarchive](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_application.pgbouncer_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_application.rabbitmq_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_application.tls_certificates](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/application) | resource |
| [juju_integration.haproxy_certificates](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.haproxy_receive_ca_certs](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_debarchive_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_debarchive_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_debarchive_landscape_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_debarchive_pgbouncer](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_debarchive_postgresql](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_api_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_api_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_appserver_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_appserver_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_grpc_certificates](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_haproxy](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_hostagent_messenger_haproxy_route_https_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_hostagent_messenger_haproxy_route_https_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_hostagent_messenger_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_hostagent_messenger_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_inbound_amqp](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_message_server_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_message_server_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_outbound_amqp](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_package_upload_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_package_upload_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_pgbouncer](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_pingserver_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_pingserver_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_postgresql_legacy](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_postgresql_modern](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_rabbitmq_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_repository_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_repository_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_ubuntu_installer_attach_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_ubuntu_installer_attach_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_ubuntu_installer_attach_haproxy_route_tcp_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_server_ubuntu_installer_attach_haproxy_route_tcp_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_task_handler_certificates](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_task_handler_grpc_haproxy_route_in_model](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_task_handler_grpc_haproxy_route_lbaas](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_task_handler_landscape_server](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.landscape_task_handler_postgresql](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.pgbouncer_debarchive_postgresql](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_integration.pgbouncer_server_postgresql](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/integration) | resource |
| [juju_offer.tls_certificates_send_ca_cert](https://registry.terraform.io/providers/juju/juju/latest/docs/resources/offer) | resource |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| haproxy | Configuration for the HAProxy charm. Set to null to skip deployment. | <pre>object({<br/>    app_name    = optional(string, "haproxy")<br/>    channel     = optional(string, "2.8/stable")<br/>    config      = optional(map(string), {})<br/>    constraints = optional(string, "arch=amd64")<br/>    resources   = optional(map(string), {})<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    units       = optional(number, 1)<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| haproxy\_route\_offer\_url | Offer URL for the haproxy-route endpoint from a cross-model haproxy deployment (LBaaS). Set to null to skip. | `string` | `null` | no |
| haproxy\_route\_tcp\_offer\_url | Offer URL for the haproxy-route-tcp endpoint from a cross-model haproxy deployment (LBaaS), used for the task-handler grpc backend, and for the hostagent-messenger and ubuntu-installer-attach backends on charm revisions that predate HTTPS support. Set to null to skip. | `string` | `null` | no |
| landscape\_debarchive | Configuration for the Landscape Debarchive charm. Set to null to skip deployment. | <pre>object({<br/>    app_name    = optional(string, "landscape-debarchive")<br/>    channel     = optional(string, "latest/stable")<br/>    charm_name  = optional(string, "landscape-debarchive")<br/>    config      = optional(map(string), {})<br/>    constraints = optional(string, "arch=amd64")<br/>    resources   = optional(map(string), {})<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    units       = optional(number, 1)<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| landscape\_server | Configuration for the Landscape Server charm. | <pre>object({<br/>    app_name   = optional(string, "landscape-server")<br/>    channel    = optional(string, "26.04/stable")<br/>    charm_name = optional(string, "landscape-server")<br/>    config = optional(map(string), {<br/>      landscape_ppa    = "ppa:landscape/self-hosted-26.04"<br/>      root_url         = "https://landscape.local/"<br/>      autoregistration = "true"<br/>    })<br/>    constraints = optional(string, "arch=amd64")<br/>    resources   = optional(map(string), {})<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    units       = optional(number, 1)<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| landscape\_task\_handler | Configuration for the Landscape Task Handler charm. Set to null to skip deployment. | <pre>object({<br/>    app_name    = optional(string, "landscape-task-handler")<br/>    channel     = optional(string, "latest/stable")<br/>    charm_name  = optional(string, "landscape-task-handler")<br/>    config      = optional(map(string), {})<br/>    constraints = optional(string, "arch=amd64")<br/>    resources   = optional(map(string), {})<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    units       = optional(number, 1)<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| model\_uuid | UUID of the Juju model to deploy Landscape Server to. | `string` | n/a | yes |
| pgbouncer | Configuration for the PgBouncer charm. Set to null to skip deployment. PgBouncer is a subordinate charm and does not have its own units. | <pre>object({<br/>    app_name = optional(string, "pgbouncer")<br/>    channel  = optional(string, "1/stable")<br/>    config   = optional(map(string), {})<br/>    revision = optional(number)<br/>    base     = optional(string, "ubuntu@24.04")<br/>  })</pre> | `null` | no |
| postgresql | Configuration for the PostgreSQL charm. Set to null to skip deployment. | <pre>object({<br/>    app_name = optional(string, "postgresql")<br/>    channel  = optional(string, "16/stable")<br/>    config = optional(map(string), {<br/>      plugin_plpython3u_enable     = "true"<br/>      plugin_ltree_enable          = "true"<br/>      plugin_intarray_enable       = "true"<br/>      plugin_debversion_enable     = "true"<br/>      plugin_pg_trgm_enable        = "true"<br/>      experimental_max_connections = "500"<br/>    })<br/>    constraints = optional(string, "arch=amd64")<br/>    resources   = optional(map(string), {})<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    units       = optional(number, 1)<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| rabbitmq\_server | Configuration for the RabbitMQ charm. Set to null to skip deployment. | <pre>object({<br/>    app_name = optional(string, "rabbitmq-server")<br/>    channel  = optional(string, "latest/edge")<br/>    config = optional(map(string), {<br/>      consumer-timeout = "259200000"<br/>    })<br/>    constraints = optional(string, "arch=amd64")<br/>    resources   = optional(map(string), {})<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    units       = optional(number, 1)<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| tls\_certificates | Configuration for the certificates charm to deploy and integrate with Landscape Server, HAProxy, and the task handler. Set to null when using tls\_certificates\_app\_name or to skip certificate integration. | <pre>object({<br/>    app_name    = optional(string, "tls-certificates")<br/>    channel     = optional(string, "1/stable")<br/>    charm_name  = optional(string, "self-signed-certificates")<br/>    constraints = optional(string, "arch=amd64")<br/>    revision    = optional(number)<br/>    base        = optional(string, "ubuntu@24.04")<br/>    machines    = optional(set(string))<br/>  })</pre> | `{}` | no |
| tls\_certificates\_app\_name | Name of an existing TLS certificates application in the same model. It must expose certificates and send-ca-cert endpoints. Set tls\_certificates to null when using an existing application. | `string` | `null` | no |

## Outputs

| Name | Description |
|------|-------------|
| admin\_email | Administrator email from the Landscape Server config. |
| admin\_password | Administrator password from the Landscape Server config (sensitive). |
| applications | The charms included in the module. |
| has\_modern\_amqp\_relations | Indicates whether the deployment uses the modern inbound/outbound AMQP endpoints. |
| has\_modern\_haproxy\_interface | Indicates whether the deployment uses the modern haproxy-route relation/interface instead of the legacy website interface. |
| has\_modern\_postgres\_interface | Indicates whether the deployment supports the modern PostgreSQL charm interface. |
| registration\_key | Registration key from the Landscape Server config. |
| tls\_certificates\_ca\_offer\_url | Offer URL for the CA that issues the gRPC backends' certificates. Integrate it with the receive-ca-certs endpoint of the cross-model haproxy (LBaaS) so it can verify those backends. Null when not needed. |
<!-- END_TF_DOCS -->