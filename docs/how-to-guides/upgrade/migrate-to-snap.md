---
myst:
  html_meta:
    description: "Migrate from a 26.04+ debian-based Landscape Server installation to a snap-based Landscape Server installation.
---

(migrate-to-snap)=
# How to migrate Landscape Server from debian to snap

This guide demonstrates how to take an existing debian installation to a snap installation. This upgrade procedure is only supported Landscape deployments greater than or equal to 26.04 LTS.

## Backup existing installation

Before upgrading, review {ref}`how-to-backup-and-restore` to ensure your existing installation is safe.

## Disable debian cron jobs

On every machine which you have Landscape Server installed, rename cron job files, if present, with `.deb` so they won't run jobs and stay intact for now.

```bash
sudo mv /etc/cron.d/landscape-server /etc/cron.d/landscape-server.deb
sudo mv /etc/cron.d/landscape-hosted /etc/cron.d/landscape-hosted.deb
```

## Disable debian services

These services will be replaced by daemons running inside the snap.

```bash
sudo lsctl stop
```

## Install snap

Install the snap from the latest stable channel.

```bash
sudo snap install landscape-server
```

### (Optional) Install landscape-hashids component

Install the `hash-id-databases` component to speed up package reporting. If your existing deployment already has clients who have reported large amounts of packages, you can skip this step.

```bash
sudo snap install landscape-server+hash-id-databases
```

### Ensure the postfix package is installed

If your Landscape installation is sending mail through `postfix`, make sure you have the existing `postfix` package installed.

<!-- TO BE IMPLEMENTED -->

## Copy service.conf file

The Landscape Server snap is strictly confined, so transport configruationn and log files, if present, from the host to inside the snap.

```bash
sudo cp /etc/landscape /var/snap/landscape-server/current/etc/landscape
sudo cp /etc/default/landscape-server /var/snap/landscape-server/current/etc/default/landscape-serve
sudo cp /var/lib/landscape /var/snap/landscape-server/current/var/lib/landscape
sudo cp /var/lib/landscape-server /var/snap/landscape-server/current/var/lib/landscape-server
sudo cp /var/log/landscape-server /var/snap/landscape-server/current/var/log/landscape-server
```

## Configure additional Landscape snaps

Connect `landscape-outbox`, `landscape-task-handler`, and `landscape-debarchive`, if present, to `landscape-server` to read configuration.

```bash
sudo snap connect landscape-outbox:landscape-conf landscape-server:landscape-conf
sudo snap connect landscape-task-handler:landscape-conf landscape-server:landscape-conf
sudo snap connect landscape-debarchive:landscape-conf landscape-server:landscape-conf
```

## Check service health and apply schema upgrades

<!-- TO BE IMPLEMENTED -->

## Remove debian package

Once you are confident the migration is successful and everything is working as expected, remove the debian package:

```bash
sudo apt purge landscape-server
```


### A note about charmed installations

In charmed installations, you can trigger a deb to snap migration by running the following command.

```bash
juju config landscape-server landscape_install_source=snap
```

<!-- We might need one more guide for charmed procedures around refresh for the snap, though it should be mostly the same as deb -->
