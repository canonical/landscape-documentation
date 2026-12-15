---
myst:
  html_meta:
    description: "Configure Landscape Client using landscape-config or the client.conf file. Set up registration, tags, scripts, and connection settings for managed machines."
---

(how-to-configure-landscape-client)=
# How to configure and register Landscape Client

> See also: {ref}`how-to-install-landscape-client`

This guide describes how to configure and register the Landscape Client Debian package in multiple ways. Registering the client with your Landscape server is part of the configuration process, whether you use `landscape-config` or the `client.conf` file.

For Ubuntu Pro subscriptions, you'll need to attach your Pro token before or after configuration to use Ubuntu Pro services. See {ref}`how-to-attach-ubuntu-pro` and {ref}`how-to-ubuntu-pro-enable-landscape`.

If you're using the snap instead of the Debian package, see {ref}`how-to-configure-the-client-snap`.

If you're using the charm, you'll need to configure the client with `juju config`. For more information, see the [Juju documentation](https://juju.is/docs/juju) and [Charmhub's documentation on the Landscape client charm](https://charmhub.io/landscape-client).

## Use `landscape-config`

After you’ve installed `landscape-client`, you can use `landscape-config` to configure it on your client machines. Running `landscape-config` without any arguments starts the configuration, and you’ll be prompted to provide any information needed to run Landscape Client. When the configuration is complete, you’ll receive confirmation that the client was registered successfully or if an error occurred.

Some sample commands with `landscape-config` are:

```bash
sudo landscape-config
```

```bash
sudo landscape-config --silent --account-name="standalone"
```

The advantage of `--silent` over calling `landscape-config` interactively is that it reads all settings from the existing `client.conf` and requests a registration only if the client is not already registered against `landscape-server`. Be aware that some configuration options (namely `computer_title`, `tags`, `access_group`) are only sent to `landscape-server` on registration.

To view all possible options for `landscape-config`, visit the man page with:

```bash
man landscape-config
```

## Update the `client.conf` file

See the Landscape Client GitHub project for an [example `client.conf` file](https://github.com/canonical/landscape-client/blob/main/example.conf). This file contains all the existing configuration options available.

The Landscape Client configuration file is located in `/etc/landscape/client.conf` for the Debian package. If you change any configurations in this file, you’ll need to restart Landscape Client:

```bash
sudo systemctl restart landscape-client
```

Editing `client.conf` sets the configuration values, but it doesn't register the machine on its own. To register the machine, use `landscape-config`.

### SSL certificates

If you're using a self-signed SSL certificate for your Landscape instance, follow these steps:

1. Save your certificate to an accessible location, such as `/etc/landscape/server.pem`.
1. Reference the certificate path using one of the following methods:

   i. **Command Line**: Provide the full path to the `--ssl-public-key` parameter when registering the computer.

      ```
      landscape-config --ssl-public-key /etc/landscape/server.pem
      ```

   i. **Configuration File**: Add the certificate path to your `client.conf` file. The key in `client.conf` will be `ssl_public_key`, for example:

      ```
      ssl_public_key = /etc/landscape/server.pem
      ```

(how-to-configure-landscape-client-mtls)=
### Client certificates for mTLS

If your self-hosted message server requires client certificates (see {ref}`how-to-harden-deployment-message-server`), configure Landscape Client with a certificate and private key issued by the CA that the message server trusts:

1. Save the certificate and its unencrypted private key to an accessible location, such as `/etc/landscape/client.pem` and `/etc/landscape/client.key`. Both files must be readable by the `landscape` user.
2. Reference both paths, along with the CA certificate, using one of the following methods:

   i. **Command Line**: Provide the paths to the `--ssl-client-cert`, `--ssl-client-private-key` and `--ssl-public-key` parameters when registering the computer.

      ```
      landscape-config --ssl-client-cert /etc/landscape/client.pem --ssl-client-private-key /etc/landscape/client.key --ssl-public-key /etc/landscape/ca.pem
      ```

   ii. **Configuration File**: Add the paths to your `client.conf` file. The keys in `client.conf` will be `ssl_client_cert`, `ssl_client_private_key` and `ssl_public_key`, for example:

      ```
      ssl_client_cert = /etc/landscape/client.pem
      ssl_client_private_key = /etc/landscape/client.key
      ssl_public_key = /etc/landscape/ca.pem
      ```

The `--ssl-public-key` parameter (or `ssl_public_key` key) works as described in the previous SSL certificates section, but here it points to the CA certificate instead of a self-signed server certificate. Note that the message server uses the same private CA that signs the client certificates.

`landscape-config` checks that both `--ssl-client-cert` and `--ssl-client-private-key` are set and that the private key matches the certificate, and stops without registering if either check fails. Values set directly in `client.conf` aren't checked, so a wrong pair only shows up as connection errors in the client logs.

The client only sends the certificate when the server requests one, so it has no effect on servers that don't require client certificates.

(howto-heading-client-autoregister)=
## Auto-register new computers

```{note}
You must have a registration key defined in your Landscape account for this feature to be available. If you don’t have a registration key yet, you can create a new one during this configuration process.
```

You can automatically register new Landscape Client computers when they’re configured using a registration key. This eliminates the need for manual approval of each computer. This feature is enabled by default.

To use this feature in the Landscape web portal:

1. Navigate to your **Account** tab
2. If the **Registration key** field is blank, set a new registration key. You can set the registration key to be whatever you want, but trailing spaces, semi-colon (**;**) or hash (**#**) characters are not allowed.
3. Select **Auto register new computers** if it’s not already selected. Clearing this checkbox will disable the auto-registration feature.
4. Click **Save**

When this feature is enabled, new computers must be enrolled using the key that’s defined in the **Registration key** field. You can’t auto-register new computers if there is no registration key provided.

Once you’ve defined a registration key and enabled the auto-registration feature, you can auto-register new computers by passing the `--registration-key` argument into `landscape-config`. For example, the following code registers a new Landscape Client computer with a registration key. The `{LANDSCAPE_ACCOUNT_NAME}`, `{COMPUTER_TITLE}` and `{KEY}` placeholders must be changed to the appropriate values for your configuration.

```bash
sudo landscape-config --account-name={LANDSCAPE_ACCOUNT_NAME} --computer-title={COMPUTER_TITLE} --registration-key={KEY}
```

(howto-heading-repository-configuration-enforcement)=
## Control repository configurations

By default, when a repository profile is applied to a machine, Landscape enforces the exact `/etc/apt/sources.list` configuration as defined in the profile. This configuration is applied once when the profile is applied, and is not revalidated or enforced on an ongoing basis.

If you do not want to move all the repository configurations in `/etc/apt/sources.list.d` to a backup and replace it with what you have defined in Landscape, you can configure Landscape Client to modify `/etc/apt/sources.list`. This is achieved by setting the `manage_sources_list_d` configuration in `/etc/landscape/client.conf` to false.

Manually edit `/etc/landscape/client.conf` and add this line:

```text
manage_sources_list_d = false
```

To apply this configuration change, restart Landscape Client with:

```bash
sudo service landscape-client restart
```

(howto-heading-client-enable-script-execution)=
## Enable script execution

> See also: [Landscape's scripts repository on GitHub](https://github.com/canonical/landscape-scripts)

An administrator can remotely execute scripts on any client machine if the appropriate plugin is enabled. This plugin is disabled by default. Any calls to the `ExecuteScript` API endpoint will result in failed activities if the client has the default configuration. For more information on API endpoints for stored scripts, visit {ref}`API Methods: Scripts <reference-legacy-api-scripts>`.

To use remote script execution on client machines, you must first enable it with the `landscape-config` command or by manually editing `/etc/landscape/client.conf`.

To enable this plugin with `landscape-config`, run:

```bash
sudo landscape-config --include-manager-plugins=ScriptExecution --script-users=root,landscape,nobody
```

Or, to enable this plugin by manually editing `/etc/landscape/client.conf`, add the following line to the `[client]` section of that file:

```bash
include_manager_plugins = ScriptExecution
script_users = root,landscape,nobody
```

After you’ve enabled script execution using one of these options, the system users listed in `script_users` can run scripts once you restart Landscape Client with:

```bash
sudo service landscape-client restart
```

Setting `script_users = ALL` (or passing `ALL` to the `--script-users` parameter of `landscape-config`) will allow any system user to run scripts. If `script_users` is not set, then scripts can only be run by the `nobody` user.

### Use a custom working directory

```{note}
Using a custom working directory for script execution is available in Landscape Client 25.04+6542 and later.
```

Landscape defaults to using `/tmp` as a working directory for script execution. If you want to use a different directory, set `script_tempdir` to your custom directory:

```ini
[client]
...
script_tempdir = <CUSTOM_TEMPDIR>
```

After you've set `script_tempdir`, Landscape will use the `script_tempdir` when creating scripts and script attachments. You'll need to ensure that whichever user(s) you run scripts as have write and execute privileges on the directory. For example, to set these permissions for only the `landscape` user:

```sh
mkdir -p <CUSTOM_TEMPDIR>

sudo chown landscape:landscape <CUSTOM_TEMPDIR>
sudo chmod 700 <CUSTOM_TEMPDIR>
```

Or, to set these permissions for all users on the system:

```sh
mkdir -p <CUSTOM_TEMPDIR>

sudo chown landscape:landscape <CUSTOM_TEMPDIR>
sudo chmod 777 <CUSTOM_TEMPDIR>
```

## Landscape clients with configuration management tools

If you want to manage `landscape-client` through a configuration management tool such as Puppet or Ansible, you can avoid getting duplicate computers by writing the `/etc/landscape/client.conf` file yourself and then running `landscape-config --silent` to apply it.

In `/etc/landscape/client.conf`:

```ini
[client]
log_level = info 
url = https://landscape.canonical.com/message-system
ping_url = http://landscape.canonical.com/ping
data_path = /var/lib/landscape/client
registration_key = changeme
computer_title = my_machine
account_name = myaccount
include_manager_plugins = ScriptExecution
script_users = root,landscape,nobody
```

Then, apply the configuration and trigger registration with:

```bash
sudo landscape-config --silent
```

## Log rotation

Landscape Client implements automated log rotation to manage log file sizes and retention.

The log rotation configuration is located at `/etc/logrotate.d/landscape-client`. By default, the logs are rotated once per week and the four most recent log files are kept before the oldest ones are deleted.

Log rotation is automatically done through the system’s daily cron jobs, specifically via `/etc/cron.daily/logrotate`.

To manually trigger log rotation, run:

```bash
logrotate --force /etc/logrotate.d/landscape-client
```
