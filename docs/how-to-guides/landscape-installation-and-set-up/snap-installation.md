---
myst:
  html_meta:
    description: "Install Landscape Server manually, as a snap, with separate database and application servers. Complete guide for production deployments with PostgreSQL and Ubuntu Pro. Currently only supported for Landscape Server 26.10+ (interim only)."
---

(how-to-snap-installation)=
# How to install Landscape manually as a snap

```{warning}
Currently, installing Landscape as a snap is only supported for interim releases (Landscape Server 26.10+). If you are doing a production deployment, we recommend using an {ref}`LTS supported installation method <production-deployments>` instead.
```

This guide shows you how to install Landscape Server as a snap. The snap is strictly confined, which means it runs in an isolated, containerized environment. You can read more about snap confinement and its benefits in the [snap documentation](https://snapcraft.io/docs/explanation/security/snap-confinement/). You can use this guide to evaluate this installation method, although we recommend exploring it in a test environment.

A snapped installation of Landscape Server provides an isolated environment for the Landscape services to operate. Landscape Server is a strictly-confined snap, which means it only requires minimal access to the underlying host.

At a minimum, you need two machines: the database server and application server.

- **Database server**: Runs Ubuntu 22.04 LTS ("jammy") or Ubuntu 24.04 ("noble"), with the versions of PostgreSQL that are in the Ubuntu archives for Jammy and Noble. Jammy uses PostgreSQL 14 and Noble uses PostgreSQL 16. The database server can also run Ubuntu 26.04 ("resolute"), which uses PostgreSQL 18.
- **Application server**: Runs Ubuntu 22.04 LTS ("jammy") or Ubuntu 24.04 ("noble") and hosts the Landscape services. The application server can also run Ubuntu 26.04 ("resolute"), but not together with RabbitMQ: resolute ships RabbitMQ 4.x, which Landscape doesn't support. If the application server runs resolute, RabbitMQ must run on a separate machine with Ubuntu 22.04 LTS or Ubuntu 24.04 LTS.

You'll also need {ref}`certain PostgreSQL extensions <how-to-header-install-postgresql-snap>` to setup Landscape. If you're using a managed PostgreSQL solution, check with your provider to make sure these extensions are available.

## Prepare for the installation

What you'll need:

- Ubuntu server install media for the version of Ubuntu you're using
- An Ubuntu Pro subscription for access to Landscape and other Pro services. See {ref}`how-to-attach-ubuntu-pro` for attaching tokens.
- Server X509 certificate and key, signed by a publicly known Certificate Authority, and issued for the FQDN hostname of the application server.
- Custom (internal) CAs can be used, but this process isn't documented here in depth because many parts of that process take place outside of Landscape. Administrators deploying custom CAs generally know what needs to be done, but there is some guidance throughout this document.

## Install the database server

After having installed the basic server profile of Ubuntu Server, you need to install the PostgreSQL database and configure it for use by Landscape.

(how-to-header-install-postgresql-snap)=
```{include} /reuse/manual-install-postgresql.md
```


## Install the application server

The application server will host the following Landscape services:

- application server
- message server
- ping server
- job handler
- async-frontend
- combo loader
- api server
- package upload service
- package search

Additionally, other services needed by Landscape will also be running on this machine, such as:

- `apache`
- `rabbitmq-server`

### Attach your Ubuntu Pro token

If you have an Ubuntu Pro subscription, attach your Pro token to each machine that will host Landscape Server components. For guidance, see {ref}`how-to-attach-ubuntu-pro`.

### Install the server snap

```bash
sudo snap install landscape-server
```

The `landscape-server` revision should be at least `111`.

### Install service dependencies

```{note}
Landscape requires RabbitMQ 3.x. RabbitMQ 4.0 dropped support for the AMQP 0-8 protocol that Landscape depends on, so RabbitMQ 4.0 and later are not supported. Ubuntu 26.04 LTS ("resolute") ships RabbitMQ 4.x, so if the application server runs resolute, RabbitMQ must run on a separate machine with Ubuntu 22.04 LTS or Ubuntu 24.04 LTS.
```

On an Ubuntu 22.04 or 24.04 application server, install both RabbitMQ and Apache:

```bash
sudo apt-get install rabbitmq-server apache2
```

On an Ubuntu 26.04 application server, install Apache and configure RabbitMQ on another machine:

```bash
sudo apt-get install apache2
```

### Configure rabbitmq

```{include} /reuse/manual-install-rabbitmq.md
```

### Configure database and broker access

Make the following configuration changes to the `/var/snap/landscape-server/current/etc/landscape/service.conf` file to tell Landscape how to use some other services:

Section `[stores]`:

- `host`: the IP or hostname of the database server. If not the default PostgreSQL port (`5432`), add a `:NNNN` port definition after the hostname (e.g., `10.0.1.5:3232`)
- Ensure a strong password is set for user landscape (this differs from landscape_superuser password from earlier and will be created when setup script is executed)

Section `[broker]`:

- Replace the `password` value with the password chosen above when configuring rabbitmq

Section `[schema]`:

- Change the value of `store_user` to the landscape super user you created above during the DB installation
- Add an entry for `store_password` with the password that was chosen in that same step

Section `[appserver]`

- Add an entry `secret_token` and set it as a random string. You can set any string you want, but it should be reasonably long. You can use `openssl` to create a random string. For example, `openssl rand -base64 128 | tr -d '\n'`.

If you want the services to allow only certain interfaces, you can set `allowed_interfaces` in each of the services listed in the configuration file. These must be space-separated IP addresses or host names. For example, to only allow connections on localhost, you may have a configuration like the following:

```ini
allowed_interfaces = localhost 127.0.0.1 ::1
```

Section `[system]`

- Add an entry for `root_url` and set it to the URL you wish to access Landscape at. For example, `https://landscape.example.com/`.

### Run the Landscape setup script

This script will bootstrap the databases Landscape needs to work and setup the rest of the configuration:

```bash
sudo snap run landscape-server.setup
```

```{note}
Depending on the hardware, this may take several minutes to complete.
```

### Start Landscape services

```{include} /reuse/start-landscape-snap-services.md
```

### Configure Landscape services

```{note}
If more performance and availability is needed from Landscape Server, it's possible to spread out the services amongst several machines. In that case, for example, you could run message servers on one machine, application servers on another, etc.
```

The message, application, and ping services can each be configured to run multiple worker processes. If your hardware has several cores and enough memory (4GB or more), running two or more workers of each will improve performance. To do this, set `workers` in the corresponding section of `/var/snap/landscape-server/current/etc/landscape/service.conf` to the number of workers you want. For example, to run two message server workers:

```ini
[message_server]
workers = 2
```

```{note}
To take advantage of multiple workers, you need to configure a load balancer or proxy in front of the service.
```

### Schema upgrades

See {ref}`how-to-refresh-landscape-server-snap`

### Configure web server

Landscape uses Apache to redirect requests to each service and provide SSL support. The usual way to do this in Ubuntu is to create a Virtual Host for Landscape.

Below is a suggested configuration file that does just that.

```{include} /reuse/apache-configuration-snap.md
```

Enable the following modules:

```bash
for module in rewrite proxy_http ssl headers expires proxy_http2; do sudo a2enmod $module; done
```

Unless you require it and take necessary steps to secure that endpoint, it's recommended to disable the `mod_status` module:

```bash
sudo a2dismod status
```

Disable the default site:

```bash
sudo a2dissite 000-default
```

Finally, enable the new site:

```bash
sudo a2ensite landscape.conf
sudo systemctl restart apache2.service
```

### Configure the task handler

The task handler is a required Landscape service distributed as an independent snap.

#### Create the task handler database

The task handler requires its own database. On the **database server**,  create the database and grant the `landscape` user access to it:

```{include} /reuse/task-handler-create-database.md
```

#### Install the task handler snap

Install the `landscape-task-handler` snap on the **application server** (same machine as your Landscape Server installation).

```bash
sudo snap install landscape-task-handler
```

The `landscape-task-handler` revision should be at least `76`.

Connect the task handler to the Landscape Server configuration so it can read the shared database settings from `service.conf`:

```bash
sudo snap connect landscape-task-handler:landscape-conf landscape-server:landscape-conf
```

Configure the snap with the connection details for the task handler database you created on the database server:

```bash
sudo snap set landscape-task-handler \
  landscape.database.task-handler.host=<DB-HOST> \
  landscape.database.task-handler.port=<DB-PORT> \
  landscape.database.task-handler.user=landscape \
  landscape.database.task-handler.password=<DB-PASSWORD> \
  landscape.database.task-handler.name=landscape-standalone-task-handler \
  landscape.database.task-handler.ssl=disable \
  landscape.task-handler.server.grpc-port=50053 \
  landscape.task-handler.server.host=localhost
```

Replace `<DB-HOST>` with the IP address or hostname of the PostgreSQL server, `<DB-PORT>` with the port, and `<DB-PASSWORD>` with the database password of the `landscape` database user.

```{seealso}
This example uses `ssl=disable` for simplicity. If your PostgreSQL connection requires SSL, see {ref}`task-handler-ssl-tls`.
```

```{include} /reuse/task-handler-outbox-grpc-address-note.md
```

Restart the service and confirm it is running:

```bash
sudo snap restart landscape-task-handler
sudo snap services landscape-task-handler
```

```{include} /reuse/task-handler-services-active.md
```

To view task handler logs, run:

```bash
sudo snap logs landscape-task-handler -n 50
```

### Install the outbox snap

The `landscape-outbox` snap is required for Landscape deployments.

On the **application server**, install the `landscape-outbox` snap on the same machine as your Landscape Server installation.

```bash
sudo snap install landscape-outbox
sudo snap connect landscape-outbox:grpc-client-certs landscape-task-handler:grpc-client-certs
sudo snap connect landscape-outbox:landscape-conf landscape-server:landscape-conf
```

The `landscape-outbox` revision should be at least `77`.

Restart the service and confirm it is running:

```bash
sudo snap restart landscape-outbox
sudo snap services landscape-outbox
```

The output should show the `outbox` service as **active**:

```bash
Service                  Startup  Current  Notes
landscape-outbox.outbox  enabled  active   -
```

To view outbox logs, run:

```bash
sudo snap logs landscape-outbox -n 50
```

### Configure Debarchive

Debarchive is Landscape's repository mirroring service distributed as an independent snap.

#### Create the Debarchive database

```{include} /reuse/manual-install-debarchive-database.md
```

#### Install the Debarchive snap

The `landscape-debarchive` snap is required for repository management. Install it on the **application server** (same machine as your Landscape Server installation), and connect it to the Landscape Server configuration so it can read the shared database settings from `service.conf`:

```bash
sudo snap install landscape-debarchive
sudo snap connect landscape-debarchive:landscape-conf landscape-server:landscape-conf
```

The `landscape-debarchive` revision should be at least `434`.

Configure the snap with the database name, user, and password you created on the database server. Replace `<PASSWORD>` with the password you set for `landscape_debarchive`:

```bash
sudo snap set landscape-debarchive \
    deb.archive.database.name=landscape-standalone-debarchive \
    deb.archive.database.user=landscape_debarchive \
    deb.archive.database.password=<PASSWORD>
```

```{note}
The snap also supports SSL connections to the database. If your PostgreSQL server requires SSL, set `deb.archive.database.ssl` to the appropriate SSL mode and set the `deb.archive.database.ssl-cert`, `deb.archive.database.ssl-key`, and `deb.archive.database.ssl-root-cert` settings as needed. See the {ref}`dedicated guide <how-to-debarchive-repository-management>` for details.
```

Restart the service and confirm it is running:

```bash
sudo snap restart landscape-debarchive
sudo snap services landscape-debarchive
```

The output should show the `debarchive` service as **active**:

```text
Service                              Startup  Current  Notes
landscape-debarchive.debarchive      enabled  active   -
```

To view Debarchive logs, run:

```bash
sudo snap logs landscape-debarchive -n 50
```

The Apache virtual host from the {ref}`Configure web server <how-to-snap-installation>` step already proxies `/debarchive` to the Debarchive service, so no further web server configuration is needed. To confirm Debarchive is reachable through the proxy, replace `$LANDSCAPE_FQDN` with the FQDN of your Landscape Server and run:

```bash
curl -sk -o /dev/null -w "%{http_code}" "https://$LANDSCAPE_FQDN/debarchive/v1/mirrors"
```

A response of `401` (unauthorized) confirms the Debarchive service is reachable through the reverse proxy.

```{include} /reuse/manual-install-post-setup.md
```
