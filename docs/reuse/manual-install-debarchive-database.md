The Debarchive service requires its own database and user in the same PostgreSQL cluster. On the **database server**, create a dedicated user if it doesn't already exist. The `--pwprompt` flag will prompt you to enter the password securely:

```bash
sudo -u postgres createuser --pwprompt landscape_debarchive
```

Create the database, owned by the new user, and grant the required privileges. If the database already exists, you can skip the `createdb` step and just ensure the user has the necessary privileges:

```bash
sudo -u postgres createdb --owner=landscape_debarchive landscape-standalone-debarchive
sudo -u postgres psql -d landscape-standalone-debarchive -c "GRANT USAGE, CREATE ON SCHEMA public TO landscape_debarchive;"
```

Also update `/etc/postgresql/<VERSION>/main/pg_hba.conf` on the database server to allow the new user to connect from the application server, replacing `<IP-OF-APP>` with the IP address of the application server:

```text
host landscape-standalone-debarchive landscape_debarchive <IP-OF-APP>/32 scram-sha-256
```

Then reload PostgreSQL:

```bash
sudo systemctl reload postgresql
```

The Debarchive service automatically applies its schema on first successful connection. No manual schema import is needed.
