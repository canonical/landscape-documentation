---
myst:
  html_meta:
    description: "Migrate from a 26.04+ debian-based Landscape Server installation to a snap-based Landscape Server installation."
---

(migrate-to-snap)=
# How to migrate Landscape Server from debian to snap

```{warning}
The Landscape Server snap currently does not have an LTS version and is supported only for interim releases (26.10 and later). For production deployments, we recommend using an {ref}`LTS-supported installation method <production-deployments>`
```

This guide shows you how to migrate an existing Landscape Server deb installation to the snap on the `latest/stable` channel. It applies to deployments running Landscape Server 26.04 LTS or later. If the `latest/stable` channel provides a newer release than the one you’re running, this migration also upgrades Landscape Server to that release. If you deployed Landscape Server with Juju, see {ref}`Migrate with Juju <migrate-to-snap-with-juju>`.

## Before you begin

There are a few steps you need to take before installing the snap.

### Back up existing installation

Before migrating, review {ref}`how-to-backup-and-restore` to ensure your existing installation is safe.

### Disable debian cron jobs

On every machine where you have Landscape Server installed, rename cron job files with a `.disabled` suffix so they won't run jobs and stay intact for now.

```bash
sudo mv /etc/cron.d/landscape-server /etc/cron.d/landscape-server.disabled
```

### Disable debian services

These services will be replaced by daemons running inside the snap.

```bash
sudo systemctl disable --now landscape-server.target
```

## Install snap

Install the snap from the `latest/stable` channel.

```bash
sudo snap install landscape-server
```

### (Optional) Install landscape-hashids component

If your existing deployment already has clients who have reported large amounts of packages, or you've previously installed the `landscape-hashids` debian package, you can skip this step.

Otherwise, install the `hash-id-databases` component to speed up package reporting. 

```bash
sudo snap install landscape-server+hash-id-databases
```

### Hold core dependencies

If they are installed on the same machine as Landscape Server, ensure the existing `apache2`, `postgresql`, and `rabbitmq` packages stay installed.

```bash
sudo apt-mark manual apache2 postgresql rabbitmq-server
```

If your Landscape installation is sending mail through `postfix`, ensure the existing `postfix` package stays installed.

```bash
sudo apt-mark manual postfix
```

## Copy configuration, data, and log files

The Landscape Server snap is strictly confined, so copy the following files, if present, from the host to directories the snap can access.

```bash
sudo mkdir -p /var/snap/landscape-server/current/etc/landscape 
sudo cp -a /etc/landscape/. /var/snap/landscape-server/current/etc/landscape/
sudo chown -R root:root /var/snap/landscape-server/current/etc/landscape

sudo mkdir -p /var/snap/landscape-server/current/etc/default 
sudo cp -a /etc/default/landscape-server /var/snap/landscape-server/current/etc/default/landscape-server
sudo chown -R root:root /var/snap/landscape-server/current/etc/default

sudo mkdir -p /var/snap/landscape-server/current/var/lib/landscape
sudo cp -a /var/lib/landscape/. /var/snap/landscape-server/current/var/lib/landscape/
sudo chown -R root:root /var/snap/landscape-server/current/var/lib/landscape

sudo mkdir -p /var/snap/landscape-server/current/var/lib/landscape-server
sudo cp -a /var/lib/landscape-server/. /var/snap/landscape-server/current/var/lib/landscape-server/
sudo chown -R root:root /var/snap/landscape-server/current/var/lib/landscape-server

sudo mkdir -p /var/snap/landscape-server/current/var/log/landscape-server
sudo cp -a /var/log/landscape-server/. /var/snap/landscape-server/current/var/log/landscape-server/
sudo chown -R root:root /var/snap/landscape-server/current/var/log/landscape-server
```

## Move the default configuration file

The Landscape Server snap does not need to read this file. Rename it by adding a `.disabled` suffix so it won't get read and stays intact for now.

```bash
sudo mv /etc/default/landscape-server /etc/default/landscape-server.disabled
```

## Check the database schema

First, apply any pending schema patches from the snap that your existing installation has not applied:

```bash
sudo snap run landscape-server.upgrade-schema
```

Then, ensure the schema is bootstrapped:

```bash
sudo snap run landscape-server.bootstrap-schema
```

For more information on how the snap manages schema patches, see {ref}`how-to-refresh-landscape-server-snap`.

## Configure additional Landscape snaps

Connect `landscape-outbox`, `landscape-task-handler`, and `landscape-debarchive`, if present, to `landscape-server` to read configuration.

```bash
sudo snap connect landscape-outbox:landscape-conf landscape-server:landscape-conf
sudo snap connect landscape-task-handler:landscape-conf landscape-server:landscape-conf
sudo snap connect landscape-debarchive:landscape-conf landscape-server:landscape-conf
```

## Update Apache configuration

```{note}
If you are not using Apache as a web server and reverse proxy in your Landscape installation, you can skip this step.
```

Your Apache configuration file may need to be updated. Usually this file will be in the  `/etc/apache2/sites-available/` directory. Back it up if you haven't already as part of your backup before starting the migration. If you would like to overwrite your current configuration with a file that works with snapped installations without making manual changes, skip to the {ref}`example file <example-file>`.

### Ensure Apache allows access to the modern web portal

Check that there's a line for a rewrite rule for `/portal`, the path where the modern web portal is served.

```bash
grep -nE "(portal)|(new_dashboard)" /etc/apache2/sites-available/landscape.conf
```

A properly configured installation should output something similar to the following:

```
178:    RewriteRule ^/(new_dashboard.*) http://localhost:8080/$1 [P,L]
179:    RewriteRule ^/(portal.*) http://localhost:8080/$1 [P,L]
```

If there is no line with `portal`, add one after the existing line for `new_dashboard` in the proper format.

### Rewrite host paths to snap-readable locations

Check which lines will be modified:

```bash
sudo grep -nE '/opt/canonical/landscape|/var/lib/landscape|/etc/landscape/service\.conf' /etc/apache2/sites-available/landscape.conf
```

If the matches from the above command are limited to `Alias`, `DocumentRoot`, and comment lines, proceed with the replacement:

```bash
sudo sed -i \
      -e 's|/opt/canonical/landscape|/snap/landscape-server/current/opt/canonical/landscape|g' \
      -e 's|/var/lib/landscape|/var/snap/landscape-server/current/var/lib/landscape|g' \
      -e 's|/etc/landscape/service\.conf|/var/snap/landscape-server/current/etc/landscape/service.conf|g' \
      /etc/apache2/sites-available/landscape.conf
```

(example-file)=
### Example file

Here is an example Apache configuration that works with a snapped installation of Landscape Server:

```{include} /reuse/apache-configuration-snap.md
```

You can also compare this with your existing configuration to debug Apache-related issues.

### Restart Apache

To see any configuration changes reflected, restart the service:

```bash
sudo systemctl restart apache2.service
```

## Start the snapped services

```{include} /reuse/start-landscape-snap-services.md
```

## Check Landscape web portal

Check the following functionality in the web portal to make sure the migration was successful:

1. Navigate to `https://<LANDSCAPE_FQDN>/portal/account/general/` and verify the settings for your user are correct.
1. Navigate to `https://<LANDSCAPE_FQDN>/portal/instances/` and make sure all the instances you expect to be there are present. If any instances are online, make sure the last ping time is getting updated.
1. From the instances page, test a message exchange by scheduling a {ref}`client activity <client-activities>`. Wait for a response from a client machine. 


## Remove the debian package

After you have verified the services are running and the web portal is working as expected, remove the debian package:

```bash
sudo rm -rf /opt/canonical/landscape
sudo apt purge landscape-server
```

Remove files you renamed with a `.disabled` suffix earlier in the guide.

```bash
sudo rm /etc/cron.d/landscape-server.disabled
sudo rm /etc/cron.d/landscape-hosted.disabled
sudo rm /etc/default/landscape-server.disabled
```

(migrate-to-snap-with-juju)=
## Migrate with Juju

```{warning}
Only attempt this migration for Landscape deployments greater than or equal to 26.04 LTS. Ensure the charm revision is greater than or equal to 689.
```

If you deployed Landscape Server 26.04 LTS or later with Juju, run the following command to migrate from the deb package to the snap:

```bash
juju config landscape-server landscape_install_source=snap
```

<!-- We might need one more guide for charmed procedures around refresh for the snap, though it should be mostly the same as deb -->
