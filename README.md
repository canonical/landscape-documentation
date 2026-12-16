# Landscape Documentation

Landscape is a systems administration tool for managing and monitoring Ubuntu deployments, ranging from a few machines to large environments. It lets you control configuration, updates, and security from a central location. You can use Landscape for all of your Ubuntu systems, such as desktops, servers, cloud instances, and IoT devices.

Landscape uses a client–server model. An agent (Landscape Client) runs on each managed machine and communicates with the Landscape server, which can be managed via the web portal or API. This setup allows you to inventory systems, deploy software, automate updates, apply security patches, check compliance, generate reports, and more from a single interface.

Managing large systems often requires switching between multiple tools and manual processes. Landscape reduces this complexity by consolidating system management tasks into one portal, making it easier to keep systems up to date, secure, and compliant.

Landscape is used by system administrators, security teams, IT managers, and compliance officers in organizations of all sizes. It works in on-premise, cloud, and hybrid environments, and scales from small installations to large infrastructures at enterprise scale.

## Support

[Support](https://support-portal.canonical.com/) is available to those who purchase it with [Ubuntu Pro](https://ubuntu.com/pro).

## In this documentation

|                    |                                                                     |
|--------------------|---------------------------------------------------------------------|
| **Getting started** | {ref}`Tutorial <getting-started-with-landscape>` • {ref}`What is Landscape? <what-is-landscape>` |
| **Deployment** | {ref}`Quickstart installation <how-to-quickstart-installation>` • {ref}`Manual installation <how-to-manual-installation>` • {ref}`Juju installation <how-to-terraform-juju-deployment>` • {ref}`High availability <how-to-juju-ha-installation>` • {ref}`Cloud providers <how-to-guides-landscape-installation-and-set-up-cloud-index>` • {ref}`Offline environments <how-to-install-airgapped>` |
| **Administration** | {ref}`Web portal guides <how-to-guides-web-portal-index>` • {ref}`API <reference-api-index>` • {ref}`Script execution <how-to-web-portal-use-remote-script-execution>` • {ref}`OIDC <how-to-external-auth-oidc>` • {ref}`PAM <how-to-external-auth-pam>` |
| **Repositories** | {ref}`Manage repositories <how-to-manage-repos-web-portal>` • {ref}`Explanation <explanation-repo-mirroring>` |
| **Security** | {ref}`Security patches and updates <how-to-apply-security-updates>` • {ref}`Hardening <how-to-harden-deployment>` • {ref}`Security overview <explanation-security-overview>` • {ref}`Cryptographic technology <explanation-cryptographic-technology>` |

## How the documentation is organized

This documentation uses the [Diátaxis documentation structure](https://diataxis.fr/).

- The {ref}`Tutorial <getting-started-with-landscape>` takes you step-by-step through setting up and exploring Landscape for the first time. <br>
- {ref}`How-to guides <how-to-guides-index>` assume you have basic familiarity with Landscape. They're for users needing step-by-step instructions to achieve a practical goal. <br>
- {ref}`Reference <reference-index>` contains technical specifications for APIs, configuration, logs, and more. <br>
- {ref}`Explanation <explanation-index>` discusses background topics such as system architecture, features, and more. <br>

## Project and community

Landscape is a member of the Ubuntu family. It welcomes community contributions, suggestions, fixes, and constructive feedback.

### Get involved

* [Get support](https://ubuntu.com/support/community-support)
* [Join the Discourse forum](https://discourse.ubuntu.com/c/landscape/89)
* {ref}`Contribute to the documentation <contribute-to-docs>`

### Releases and policies

* {ref}`Release notes <reference-release-notes-index>`
* [Our Code of Conduct](https://ubuntu.com/community/docs/ethos/code-of-conduct)

### Commercial support

Thinking about using Landscape for your next project? [Get in touch!](https://ubuntu.com/landscape#get-in-touch)
