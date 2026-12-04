---
myst:
  html_meta:
    description: "Migrate from a 26.04+ debian-based Landscape Server installation to a snap-based Landscape Server installation."
---

(migrate-to-snap)=
# How to migrate Landscape Server from debian to snap

```{warning}
Please note that currently there is no LTS commitment for the Landscape Server snap.
```

This guide demonstrates how to take an existing debian installation of Landscape Server to a snap installation on the `latest/stable` channel. This upgrade procedure is only supported for non-charmed Landscape deployments greater than or equal to 26.04 LTS.

## Back up existing installation

Before upgrading, review {ref}`how-to-backup-and-restore` to ensure your existing installation is safe.

## Disable debian cron jobs

On every machine where you have Landscape Server installed, rename cron job files, if present, with a `.deb` suffix so they won't run jobs and stay intact for now.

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

Install the snap from the `latest/stable` channel.

```bash
sudo snap install landscape-server
```

### (Optional) Install landscape-hashids component

Install the `hash-id-databases` component to speed up package reporting. If your existing deployment already has clients who have reported large amounts of packages, or you've previously installed the `landscape-hashids` debian package, you can skip this step.

```bash
sudo snap install landscape-server+hash-id-databases
```

### Hold core dependencies

If they are installed on the same machine as Landscape Server, ensure the existing `apache2`, `postgresql`, and `rabbitmq` packages stay installed.

```bash
sudo apt-mark hold apache2 postgresql rabbitmq-server
```

If your Landscape installation is sending mail through `postfix`, ensure the existing `postfix` package stays installed.

```bash
sudo apt-mark hold postfix
```

## Copy configuration and log files

The Landscape Server snap is strictly confined, so copy configuration and log files, if present, from the host to directories the snap can access.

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

The Landscape Server snap does not need to read this file. Rename it by adding a `.deb` suffix so it won't get read and stays intact for now.

```bash
sudo mv /etc/default/landscape-server /etc/default/landscape-server.deb
```

## Check the database schema

First, apply any unapplied schema patches from the upgrade:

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

Your Apache configuration file may need to be updated. Usually this file will be at `/etc/apache2/sites-available/landscape.conf`. Back it up if you haven't already as part of your backup before starting the migration. If you would like to overwrite your current configuration with a file that works with snapped installations without making manual changes, skip to the {ref}`example file <example-file>`.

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

Here is an example Apache configuration that works with a snapped installation of Landscape Server that can be installed to `/etc/apache2/sites-available/landscape.conf`:

```apache
<VirtualHost *:80>

    # This Hostname is the HTTP/1.1 hostname that users and Landscape clients will access
    # It must be the same as your SSL Certificate's CommonName
    # And the DNS Hostname for this machine
    # It is not recommended that you use an IP address here...
    ServerName @hostname@
    ServerAdmin webmaster@@hostname@
    ErrorLog /var/log/apache2/landscape_error.log
    CustomLog /var/log/apache2/landscape_access.log combined
    DocumentRoot /snap/landscape-server/current/opt/canonical/landscape/canonical/landscape

    # Set a Via header in outbound requests to the proxy, so proxied apps can
    # know who the actual client is
    ProxyVia on
    ProxyTimeout 10

    <Directory "/">
      Options +Indexes
      Order deny,allow
      Allow from all
      Require all granted
      Satisfy Any
      ErrorDocument 403 /offline/unauthorized.html
      ErrorDocument 404 /offline/notfound.html
    </Directory>

    Alias /offline /snap/landscape-server/current/opt/canonical/landscape/canonical/landscape/offline
    Alias /static /snap/landscape-server/current/opt/canonical/landscape/canonical/static
    Alias /repository /var/snap/landscape-server/current/var/lib/landscape/landscape-repository


    <Location "/repository">
      Order deny,allow
      Deny from all
      ErrorDocument 403 default
      ErrorDocument 404 default
    </Location>
   <LocationMatch "/repository/[^/]+/[^/]+/(dists|pool)/.*">
     Allow from all
   </LocationMatch>
   <Location "/icons">
        Order allow,deny
        Allow from all
   </Location>
   <Location "/ping">
        Order allow,deny
        Allow from all
    </Location>

    <Location "/message-system">
        Order allow,deny
        Allow from all
    </Location>

   <Location "/static">
      Header always append X-Frame-Options SAMEORIGIN
   </Location>

   <Location "/r">
      FileETag none
      ExpiresActive on
      ExpiresDefault "access plus 10 years"
      Header append Cache-Control "public"
   </Location>

    RewriteEngine On

    RewriteRule ^/r/([^/]+)/(.*) /$2

    RewriteRule ^/ping$ http://localhost:8070/ping [P]

    RewriteCond %{REQUEST_URI} !^/icons
    RewriteCond %{REQUEST_URI} !^/static/
    RewriteCond %{REQUEST_URI} !^/offline/
    RewriteCond %{REQUEST_URI} !^/repository/
    RewriteCond %{REQUEST_URI} !^/message-system

    # Replace the @hostname@ with the DNS hostname for this machine.
    # If you change the port number that Apache is providing SSL on, you must change the
    # port number 443 here.
    RewriteRule ^/(.*) https://@hostname@:443/$1 [R=permanent]
</VirtualHost>

<VirtualHost *:443>
    ServerName @hostname@
    ServerAdmin webmaster@@hostname@

    ErrorLog /var/log/apache2/landscape_error.log
    CustomLog /var/log/apache2/landscape_access.log combined

    DocumentRoot /snap/landscape-server/current/opt/canonical/landscape/canonical/landscape

    SSLEngine On
    SSLCertificateFile @certfile@
    SSLCertificateKeyFile @keyfile@
    # If you have either an SSLCertificateChainFile or, a self-signed CA signed certificate
    # uncomment the line below.
    # Note: Some versions of Apache will not accept the SSLCertificateChainFile directive.
    # Try using SSLCACertificateFile instead in that case.
    # SSLCertificateChainFile /etc/ssl/certs/landscape_server_ca.crt
    # Disable to avoid POODLE attack
    SSLProtocol all -SSLv3 -SSLv2 -TLSv1
    SSLHonorCipherOrder On
    SSLCompression Off
    SSLCipherSuite EECDH+AESGCM+AES128:EDH+AESGCM+AES128:EECDH+AES128:EDH+AES128:ECDH+AESGCM+AES128:aRSA+AESGCM+AES128:ECDH+AES128:DH+AES128:aRSA+AES128:EECDH+AESGCM:EDH+AESGCM:EECDH:EDH:ECDH+AESGCM:aRSA+AESGCM:ECDH:DH:aRSA:HIGH:!MEDIUM:!aNULL:!NULL:!LOW:!3DES:!DSS:!EXP:!PSK:!SRP:!CAMELLIA:!DHE-RSA-AES128-SHA:!DHE-RSA-AES256-SHA:!aECDH

    # Try to keep this close to the storm timeout. Not less, maybe slightly
    # more
    ProxyTimeout 305

    <Directory "/">
      Options -Indexes
      Order deny,allow
      Allow from all
      Require all granted
      Satisfy Any
      ErrorDocument 403 /offline/unauthorized.html
      ErrorDocument 404 /offline/notfound.html
    </Directory>

    <Location "/ajax">
      Order allow,deny
      Allow from all
    </Location>

    Alias /offline /snap/landscape-server/current/opt/canonical/landscape/canonical/landscape/offline
    Alias /config /snap/landscape-server/current/opt/canonical/landscape/apacheroot
    Alias /hash-id-databases /var/snap/landscape-server/current/var/lib/landscape/hash-id-databases

    ProxyRequests off
    <Proxy *>
       Order deny,allow
       Allow from all
       ErrorDocument 403 /offline/unauthorized.html
       ErrorDocument 500 /offline/exception.html
       ErrorDocument 502 /offline/unplanned-offline.html
       ErrorDocument 503 /offline/unplanned-offline.html
    </Proxy>

    ProxyPass /robots.txt !
    ProxyPass /favicon.ico !
    ProxyPass /offline !
    ProxyPass /static !

    ProxyPreserveHost on


   <Location "/r">
      FileETag none
      ExpiresActive on
      ExpiresDefault "access plus 10 years"
      Header append Cache-Control "public"
   </Location>

   <Location "/static">
      Header always append X-Frame-Options SAMEORIGIN
   </Location>

    RewriteEngine On

    RewriteRule ^/favicon\.svg$ /static/dashboard/favicon.svg [L]
    RewriteRule ^/.*\+\+.* / [F]
    RewriteRule ^/r/([^/]+)/(.*) /$2

    # See /var/snap/landscape-server/current/etc/landscape/service.conf for a description of all the
    # Landscape services and the ports they run on.
    # Replace the @hostname@ with the DNS hostname for this machine.
    # If you change the port number that Apache is providing SSL on, you must change the
    # port number 443 here.
    RewriteRule ^/message-system http://localhost:8090/++vh++https:@hostname@:443/++/ [P,L]

    RewriteRule ^/ajax http://localhost:9090/ [P,L]
    RewriteRule ^/combo(.*) http://localhost:8080/combo$1 [P,L]
    RewriteRule ^/api/(.*) http://localhost:9080/api/$1 [P,L]
    RewriteRule ^/attachment/(.*) http://localhost:8090/attachment/$1 [P,L]
    RewriteRule ^/upload/(.*) http://localhost:9100/$1 [P,L]
    RewriteRule ^/(new_dashboard.*) http://localhost:8080/$1 [P,L]
    RewriteRule ^/(portal.*) http://localhost:8080/$1 [P,L]
    RewriteRule ^/(assets.*) http://localhost:8080/$1 [P,L]

    # Landscape Debarchive
    RewriteRule ^/debarchive$ /debarchive/ [R=permanent]
    RewriteRule ^/debarchive/(.*) http://localhost:8100/$1 [P,L]

    RewriteCond %{REQUEST_URI} !^/robots.txt$
    RewriteCond %{REQUEST_URI} !^/favicon.ico$
    RewriteCond %{REQUEST_URI} !^/offline/
    RewriteCond %{REQUEST_URI} !^/(r/[^/]+/)?static/
    RewriteCond %{REQUEST_URI} !^/config/
    RewriteCond %{REQUEST_URI} !^/hash-id-databases/

    # Replace the @hostname@ with the DNS hostname for this machine.
    # If you change the port number that Apache is providing SSL on, you must change the
    # port number 443 here.
    RewriteRule ^/(.*) http://localhost:8080/++vh++https:@hostname@:443/++/$1 [P]

    <Location /message-system>
      Order allow,deny
      Allow from all
    </Location>

    <Location />
        # Insert filter
        SetOutputFilter DEFLATE

        # Don't compress images or .debs
        SetEnvIfNoCase Request_URI \
        \.(?:gif|jpe?g|png|deb)$ no-gzip dont-vary

        # Make sure proxies don't deliver the wrong content
        Header append Vary User-Agent env=!dont-vary
    </Location>

</VirtualHost>

Listen 6554

<VirtualHost *:6554>
  ServerName @hostname@
  ServerAdmin webmaster@@hostname@

  ErrorLog /var/log/apache2/landscape_error.log
  CustomLog /var/log/apache2/landscape_access.log combined

  SSLEngine On
  SSLCertificateFile @certfile@
  SSLCertificateKeyFile @keyfile@
  # Disable to avoid POODLE attack
  SSLProtocol all -SSLv3 -SSLv2 -TLSv1
  SSLHonorCipherOrder On
  SSLCompression Off
  SSLCipherSuite EECDH+AESGCM+AES128:EDH+AESGCM+AES128:EECDH+AES128:EDH+AES128:ECDH+AESGCM+AES128:aRSA+AESGCM+AES128:ECDH+AES128:DH+AES128:aRSA+AES128:EECDH+AESGCM:EDH+AESGCM:EECDH:EDH:ECDH+AESGCM:aRSA+AESGCM:ECDH:DH:aRSA:HIGH:!MEDIUM:!aNULL:!NULL:!LOW:!3DES:!DSS:!EXP:!PSK:!SRP:!CAMELLIA:!DHE-RSA-AES128-SHA:!DHE-RSA-AES256-SHA:!aECDH
  # If you have either an SSLCertificateChainFile or, a self-signed CA signed certificate
  # uncomment the line below.
  # Note: Some versions of Apache will not accept the SSLCertificateChainFile
  # directive. Try using SSLCACertificateFile instead
  # SSLCertificateChainFile /etc/ssl/certs/landscape_server_ca.crt
 
  ProxyPass / h2c://localhost:50052/
  ProxyPassReverse / http://localhost:50052/
</VirtualHost>
```

You can also compare this with your existing configuration to debug Apache-related issues.

### Restart Apache

To see any configuration changes reflected, restart the service:

```bash
sudo systemctl restart apache2.service
```

## Start the snapped services

Landscape's services are managed by snapd. Start and enable them with:

```bash
sudo snap start --enable landscape-server
```

Confirm that the services are running:

```bash
sudo snap services landscape-server
```

To inspect the logs of an individual service, such as the API server, run:

```bash
sudo snap logs -f landscape-server.api
```

## Remove the debian package

Once you are confident the migration is successful and everything is working as expected, remove the debian package:

```bash
sudo apt purge landscape-server
```

Remove files you renamed with a `.deb` suffix earlier in the guide.

```bash
sudo rm /etc/cron.d/landscape-server.deb
sudo rm /etc/cron.d/landscape-hosted.deb
sudo rm /etc/default/landscape-server.deb
```

## A note about charmed installations

In charmed installations, you can trigger a deb to snap migration by running the following command. Only attempt this upgrade for Landscape deployments greater than or equal to 26.04 LTS.

```bash
juju config landscape-server landscape_install_source=snap
```

<!-- We might need one more guide for charmed procedures around refresh for the snap, though it should be mostly the same as deb -->
