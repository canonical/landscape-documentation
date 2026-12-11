---
myst:
  html_meta:
    description: "Backup and restore Landscape charmed deployments using Juju and Charmed PostgreSQL. Migrate deployments to new infrastructure."
---

(how-to-back-up-restore-tear-down-charmed-deployment)=

# How to backup and restore a charmed deployment

This guide covers the complete process of backing up and restoring a Landscape deployment to a new Juju model using the Landscape Server charm and Charmed PostgreSQL. This guide uses Charmed PostgreSQL 14 because it is {ref}`compatible with the Landscape Server charm <how-to-terraform-juju-deployment>`.

```{note}
This guide assumes a deployment managed by Terraform (see {ref}`how-to-terraform-juju-deployment`). Commands such as `juju ssh`, `juju scp`, `juju run`, and `juju export-bundle` work the same on a Terraform-managed model, but deploying applications and scaling units must be done with Terraform, not `juju deploy` or `juju add-unit`.
```

You might use this process when migrating your Landscape deployment to new infrastructure, performing a major upgrade, or moving to a different cloud environment.

For general backup and restore operations within an existing deployment, see [Backup and restore](backup-and-restore).

## Backup

The local commands in this section produce files (`bundle.yaml`, `service-conf/`, and the database dumps). Create a working directory for them and run the local commands from it. Keep this directory separate from any Terraform working directory:

```sh
mkdir landscape-backup && cd landscape-backup
```

### Prepare your deployment

1. Export the current Juju model configuration:

    ```sh
    juju export-bundle | tee bundle.yaml
    ```

    This writes the bundle to `bundle.yaml`. On a Terraform-managed model, the exported bundle is a snapshot for reference only; your `terraform.tfvars` file and the model UUID remain the source of truth for the deployment configuration.

1. Back up the `service.conf` file on each `landscape-server` unit, replacing `<unit-id>` with the actual unit ID (e.g., 0, 1, 2):

    ```sh
    mkdir -p service-conf
    juju ssh landscape-server/<unit-id> -- sudo cat /etc/landscape/service.conf | tee service-conf/<unit-id>.conf > /dev/null
    ```

    A redirect from `juju ssh` can silently produce an empty file. Verify the backup is not empty:

    ```sh
    wc -l service-conf/<unit-id>.conf
    ```

1. Record the PostgreSQL `operator` password:

    ```sh
    juju run postgresql/leader get-password username=operator
    ```

    You need this later to dump and restore the databases.

1. Get the PostgreSQL leader unit's IP address:

    ```sh
    juju status
    ```

1. Pause all of the Landscape Server units and keep them paused for the entire backup and restore procedure:

    ```sh
    juju run landscape-server/0 pause
    ```

    Repeat for each landscape-server unit (landscape-server/1, landscape-server/2, etc.).

    If the service resumes during the process, connected clients may lose data.

### Backup the databases

1. Create a backup directory on the PostgreSQL leader unit:

    ```sh
    juju ssh postgresql/leader -- "sudo mkdir -p /var/snap/charmed-postgresql/current/backup && sudo chmod 755 /var/snap/charmed-postgresql/current/backup"
    ```

1. Set environment variables for the database credentials:

    ```sh
    export PG_PASSWORD="<operator-password>"
    export PG_HOST="<postgres-ip>"
    ```

    Replace `<operator-password>` with the password you recorded and `<postgres-ip>` with the PostgreSQL leader IP.

1. Dump each database. Repeat this step for each database and each PostgreSQL unit in your deployment:

    ```sh
    for DB_NAME in \
        landscape-standalone-main \
        landscape-standalone-package \
        landscape-standalone-account-1 \
        landscape-standalone-resource-1 \
        landscape-standalone-knowledge \
        landscape-standalone-session; do
        juju ssh postgresql/leader -- "sudo PGPASSWORD=$PG_PASSWORD charmed-postgresql.pg-dump -d $DB_NAME -U operator -h $PG_HOST -f /var/snap/charmed-postgresql/current/backup/$DB_NAME.dump -F directory"
    done
    ```

1. Confirm that each dump directory contains data:

    ```sh
    juju ssh postgresql/leader -- "sudo du -sh /var/snap/charmed-postgresql/current/backup/*/"
    ```

1. Change ownership of the backup directory so it can be copied:

    ```sh
    juju ssh postgresql/leader -- "sudo chown -R ubuntu:ubuntu /var/snap/charmed-postgresql/current/backup"
    ```

1. Export the backup files from the PostgreSQL unit to your local backup location:

    ```sh
    juju scp -- -r postgresql/leader:/var/snap/charmed-postgresql/current/backup .
    ```

    Run this from your backup working directory (or any writable, non-hidden local directory). The `juju` snap cannot write to hidden paths in your home directory and the copy fails with a `Permission denied` error.

## Restore

### Create a new deployment

1. Create a new Landscape model and deploy Landscape with Terraform, as described in {ref}`how-to-terraform-juju-deployment`. Run Terraform from a separate directory so the new deployment's state and `terraform.tfvars` stay separate from the original deployment's. Keep the configuration in `terraform.tfvars` consistent with your backup. Start with a single PostgreSQL unit (`postgresql.units = 1`) and scale later if needed.

    ```{note}
    The `service.conf` file is generated automatically by the Landscape Server charm based on its configuration. The backup you created earlier is for reference only and the new deployment will have different passwords, endpoints, and database connection details. If your original deployment had custom settings in `service.conf`, you can add them to the new deployment using the [`additional_service_config`](https://charmhub.io/landscape-server/configurations#additional_service_config) charm configuration option.
    ```

1. Wait for the model to finish deploying. All units should reach active status:

    ```sh
    juju wait-for model <new-model-name> --timeout 3600s --query='forEach(units, unit => unit.workload-status == "active")'
    ```

    This waits up to 1 hour for all units to become active. Adjust the timeout as needed for your deployment.

1. Switch to the new model:

    ```sh
    juju switch <new-model-name>
    ```

1. Pause Landscape Server on all units:

    ```sh
    juju run landscape-server/0 pause
    ```

    Repeat for each unit if your deployment has multiple `landscape-server` units.

### Restore the databases

1. Import the database backup files to the PostgreSQL leader unit:

    ```sh
    juju scp -- -r backup postgresql/leader:/tmp/
    ```

    Run this from your backup working directory; `backup` is the directory copied from the original PostgreSQL unit during the backup.

1. Copy the backup files into the snap-accessible path:

    ```sh
    juju ssh postgresql/leader -- "sudo cp -r /tmp/backup /var/snap/charmed-postgresql/current/"
    ```

1. Get the new PostgreSQL leader unit's `operator` password:

    ```sh
    juju run postgresql/leader get-password username=operator
    ```

1. Get the PostgreSQL leader unit's IP address:

    ```sh
    juju status
    ```

1. Set environment variables for the new database credentials:

    ```sh
    export PG_PASSWORD="<operator-password>"
    export PG_HOST="<postgres-ip>"
    ```

    Replace `<operator-password>` with the new password and `<postgres-ip>` with the new PostgreSQL leader IP.

1. Restore each database. Repeat this step for each database and each PostgreSQL unit in your deployment:

    ```sh
    for DB_NAME in \
        landscape-standalone-main \
        landscape-standalone-package \
        landscape-standalone-account-1 \
        landscape-standalone-resource-1 \
        landscape-standalone-knowledge \
        landscape-standalone-session; do
        juju ssh postgresql/leader -- "sudo PGPASSWORD=$PG_PASSWORD charmed-postgresql.pg-restore -U operator -h $PG_HOST -d $DB_NAME /var/snap/charmed-postgresql/current/backup/$DB_NAME.dump -c"
    done
    ```

1. Scale PostgreSQL to the desired number of units (if needed) by setting `postgresql.units` in the new deployment's `terraform.tfvars` and applying the plan from the new deployment's directory (where its Terraform state lives):

    ```sh
    terraform apply -var model_uuid=<new-model-uuid> -var-file=terraform.tfvars
    ```

    Do not use `juju add-unit` on a Terraform-managed model; the next `terraform apply` would reconcile the drift.

1. Wait for all units to become active again:

    ```sh
    juju wait-for model <new-model-name> --timeout 3600s --query='forEach(units, unit => unit.workload-status == "active")'
    ```

1. Clear the hash ID databases and regenerate them:

    ```sh
    juju ssh landscape-server/leader -- "sudo rm -rf /var/lib/landscape/hash-id-databases/*"
    juju run landscape-server/leader hash-id-databases --wait=30m
    ```

    ```{note}
    This step depends on the unit's network access to the archive. On slow or unreliable networks it can exceed the 30-minute wait; if it stalls, check the unit's connectivity to `archive.ubuntu.com` and re-run the action if needed.
    ```

1. Resume Landscape on all units:

    ```sh
    juju run landscape-server/0 resume
    ```

    Repeat for each unit if your model has multiple `landscape-server` units.

### Verify the restore was successful

1. Verify that the deployment is healthy:

    ```sh
    juju status
    ```

    The `landscape-server` unit(s) should be active.

1. Confirm the restore was successful:

    Check that all services are running:

    ```sh
    juju ssh landscape-server/leader -- "sudo lsctl status"
    ```

    Compare the new `service.conf` with your backed up version to verify configuration:

    ```sh
    juju ssh landscape-server/leader -- "sudo cat /etc/landscape/service.conf"
    ```

    Remember the `service.conf` file is automatically generated by the charm and won't match your backup exactly (it will have different passwords, hosts, etc.).

    Check that data was restored by querying the database:

    ```sh
    export PG_PASSWORD="<operator-password>"
    export PG_HOST="<postgres-ip>"
    ```

    ```sh
    juju ssh postgresql/leader -- "echo 'SELECT COUNT(*) FROM account;' | sudo PGPASSWORD=$PG_PASSWORD charmed-postgresql.psql -U operator -h $PG_HOST -d landscape-standalone-main"
    ```

    Access the Landscape UI to verify your data is present.

## Tear down the old model (optional)

After confirming your restored deployment is working correctly and all data has been transferred, tear down the original deployment. Run `terraform destroy` from the original deployment's Terraform working directory (where its state file and `terraform.tfvars` live):

```sh
terraform destroy -var model_uuid=<original-model-uuid> -var-file=terraform.tfvars
```

Terraform does not manage the Juju model itself (it was created with `juju add-model`), so destroy the model afterwards:

```sh
juju destroy-model <original-model-name>
```

Once the model is gone, the original Terraform working directory can be deleted.

```{caution}
This removes all data from the original deployment and cannot be undone. Ensure the migration was successful before tearing it down.
```
