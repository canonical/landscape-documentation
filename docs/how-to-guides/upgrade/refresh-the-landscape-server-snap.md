---
myst:
  html_meta:
    description: "Refresh the landscape-server snap, apply pending schema patches, and diagnose a failed refresh or an unsupported snap revert."
---

(how-to-refresh-landscape-server-snap)=
# How to refresh the Landscape Server snap

The `landscape-server` snap is installed and refreshed by snapd. Unlike an upgrade of the Debian package, a snap **refresh** replaces the snap's code but doesn't run any database schema migration. Landscape Server needs its database schema to match its code, so the snap checks the schema in a `post-refresh` hook on every refresh and continues checking with a health check that runs once a minute. The schema check result is reported as the snap's health.

```{note}
This guide is for the `landscape-server` snap. If you installed Landscape Server from the Debian package, see {ref}`how-to-upgrade` instead.
```

This guide assumes the `landscape-server` snap is installed and configured, and that its services are running.

(snap-refresh-health-states)=
## Understand the health states

The snap reports one of three health states:

| Health | Meaning | Action |
| --- | --- | --- |
| `okay` | The applied schema patches match the running revision | None |
| `blocked` | The running revision has schema patches that haven't been applied yet | Apply them with `landscape-server.upgrade-schema` |
| `error` | The running revision is incompatible with the database, or the schema check failed | Read the health message. If it's `Revision is incompatible with database schema due to unknown patches`, see {ref}`Diagnose an unsupported revert <snap-refresh-unsupported-revert>` |

To view the health:

```bash
snap list landscape-server
snap info landscape-server
```

The `snap list` command shows any status other than `okay` in the `Notes` column. The `snap info` command shows a `health` section with the status and a message explaining the cause. For a schema check that couldn't run, the message points you to the `health-check` logs.

## Refresh the snap

### (Recommended) Hold automatic refreshes

Snaps refresh automatically, shortly after a new revision is published to the tracked channel. Because a refresh can require a manual schema upgrade, hold the snap and refresh it on your own schedule instead:

```bash
sudo snap refresh --hold landscape-server
```

The hold prevents automatic refreshes indefinitely, but a refresh that targets the snap, such as `snap refresh landscape-server`, still goes ahead. To let snapd refresh the snap automatically again, release the hold:

```bash
sudo snap refresh --unhold landscape-server
```

After you release the hold, an automatic refresh to a revision with schema patches that haven't been applied yet leaves the services down until you apply them with `landscape-server.upgrade-schema`.

### Refresh and check the health

1. Refresh the snap:

    ```bash
    sudo snap refresh landscape-server
    ```

2. Check the health:

    ```bash
    snap info landscape-server
    ```

3. If the status is `okay`, the refresh succeeded and the new revision didn't require any schema changes.

4. If the status is `blocked`, the refresh has completed and the snap has moved to the new revision, but the services stay down until you apply the pending schema patches.

    ```{warning}
    Applying schema patches isn't reversible. Back up the database before you apply them, following {ref}`how-to-backup-and-restore`; once the patches are applied you can't revert, so the backup is your only recovery point if the migration fails.
    ```

    ```bash
    sudo snap run landscape-server.upgrade-schema
    ```

    If the migration fails, the command reports the error and the status stays `blocked`; the services stay down until the patches are applied.

    After a successful migration, wait for the health check to run again (it runs once a minute), then confirm the status is `okay`. The services start again automatically as soon as the schema check passes.

5. If the status is `error`, the running revision can't run against the current database. If the health message reports unknown patches, see {ref}`Diagnose an unsupported revert <snap-refresh-unsupported-revert>`; otherwise check the `health-check` logs.

6. Confirm the snap moved to the new revision:

    ```bash
    snap list landscape-server
    ```

    The revision should have changed from the one you started on. If it hasn't, the refresh failed and rolled back; see {ref}`Diagnose a failed refresh <snap-refresh-failed-refresh>`.

```{note}
While the status is `blocked`, the snap services can't stay running. Each service checks the schema before it starts and retries on a 15-second delay, so a service can briefly appear `active` between retries before going `inactive` again. A momentary `active` status doesn't mean the refresh succeeded. Rely on the health status.
```

### Back out of a blocked refresh

Before you apply the pending patches, you can back out of a `blocked` refresh by reverting to the previous revision:

```bash
sudo snap revert landscape-server
```

The previous revision still matches the database schema, so the services start again. Once you apply the patches, the database has moved forward and a revert is unsupported.

(snap-refresh-failed-refresh)=
## Diagnose a failed refresh

Landscape Server doesn't support downgrades, so a refresh to a revision that doesn't know about patches already applied to the database fails and rolls back. The revision doesn't change and the services keep running. The failure is logged outside the snap's data directory so that the log survives the rollback:

```bash
sudo cat /var/snap/landscape-server/common/post-refresh.log
```

The log records the revision the refresh tried to move to and the reason the refresh was rejected.

(snap-refresh-unsupported-revert)=
## Diagnose an unsupported revert

The `snap revert` command moves the snap to an earlier revision. Unlike a refresh, a revert doesn't run the `post-refresh` hook, so the snap can't block a revert to a revision whose code predates patches already applied to the database. The snap then runs old code against a newer schema, and the services fail.

The health check reports `error` and the services stay `inactive`. To confirm the cause, check the service status and logs:

```bash
sudo snap services landscape-server
sudo snap logs landscape-server -n 50
```

Because the database schema can't be downgraded, recover by refreshing forward to a revision that is compatible with the schema:

```bash
sudo snap refresh landscape-server
```
