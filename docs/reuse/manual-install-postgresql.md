### Install PostgreSQL and required libraries

Run one of the following commands to install the database software.

For an Ubuntu 22.04 ("jammy") database server:

```bash
sudo apt install postgresql postgresql-14-debversion postgresql-plpython3-14 postgresql-contrib
```

For an Ubuntu 24.04 ("noble") database server:

```bash
sudo apt install postgresql postgresql-16-debversion postgresql-plpython3-16 postgresql-contrib
```

For an Ubuntu 26.04 ("resolute") database server:

```bash
sudo apt install postgresql postgresql-18-debversion postgresql-plpython3-18
```

```{note}
Starting with PostgreSQL 18 (the version packaged for Ubuntu 26.04 LTS "Resolute"), there's no separate `postgresql-contrib` package. Its extensions are now bundled directly into the `postgresql-<version>` package, so no extra package is required. This doesn't apply to earlier PostgreSQL versions, even if installed on Resolute.
```

### Create a superuser Landscape can use

Landscape needs a database superuser in order to create the lower privilege users it needs to perform routine tasks and access the data, as well as alter the database schema whenever needed:

```bash
sudo -u postgres createuser --createdb --createrole --superuser --pwprompt landscape_superuser
```

You should use a strong password.

```{note}
**Warning!** Don't use an `@` symbol in the password.
```

If this database is going be shared with other services, it's recommended that another cluster is created instead for those services (or for Landscape). Refer to the PostgreSQL documentation for guidance.

### Configure PostgreSQL

Now allow the application server to access this database server. Landscape uses several users for this access, so you'll need to allow them all. Edit the `/etc/postgresql/<VERSION>/main/pg_hba.conf` file (where `<VERSION>` is the installed version of PostgreSQL for example `/etc/postgresql/12/...`) and add the following to the end:

```text
host all landscape,landscape_maintenance,landscape_superuser <IP-OF-APP> md5
```

Replace `<IP-OF-APP>` with the IP address of the application server, followed by `/32`. Alternatively, you can specify the network address using the CIDR notation. Some examples of valid values:

- `192.168.122.199/32`: the IP address of the APP server
- `192.168.122.0/24`: a network address

Now come changes to the main PostgreSQL configuration file. Edit `/etc/postgresql/<VERSION>/main/postgresql.conf` and:

- Find the `listen_addresses` parameter, which is probably commented, and change it to:

    ```ini
    listen_addresses = '*'
    ```

- Set `max_prepared_transactions` to the same value as `max_connections`. For example:

    ```ini
    max_connections = 400
    ...
    max_prepared_transactions = 400
    ```

Finally, restart the database service:

```bash
sudo systemctl restart postgresql
```

### Tune PostgreSQL

It's strongly recommended to fine tune this PostgreSQL installation according to the hardware of the server. Keeping the default settings (especially of `max_connections`) is known to be problematic. For more information, visit [PostgreSQL's guide on tuning your PostgreSQL server](https://wiki.postgresql.org/wiki/Tuning_Your_PostgreSQL_Server).

#### Landscape-specific tips for tuning PostgreSQL

The following parameters at a minimum should be touched:

- [`shared_buffers`](http://www.postgresql.org/docs/current/runtime-config-resource.html#GUC-SHARED-BUFFERS)
- [`effective_cache_size`](https://www.postgresql.org/docs/current/runtime-config-query.html#GUC-EFFECTIVE-CACHE-SIZE)
- [`wal_buffers`](http://www.postgresql.org/docs/current/runtime-config-wal.html#GUC-WAL-BUFFERS)
- [`max_connections`](https://www.postgresql.org/docs/15/runtime-config-connection.html#GUC-MAX-CONNECTIONS)

A good starting value for `max_connections` is 400, even on modest hardware. As your needs grow, this number should be adjusted and re-evaluated carefully. It may be helpful to use a tuning tool like [pgtune](https://pgtune.leopard.in.ua/).

When you adjust `max_connections`, you're likely to overrun shared memory allowed by the kernel (per process) and may need to increase the [`SHMMAX`](https://www.postgresql.org/docs/current/kernel-resources.html#SYSVIPC) parameter.

If the tuning changed the value of `max_connections`, make sure you also change `max_prepared_transactions` to the same value.
