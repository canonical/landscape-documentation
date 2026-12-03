### Create the first user

The first user that's created in Landscape automatically becomes the administrator of the "standalone" account. To create your first user, go to `https://<SERVER_NAME>/` and complete the requested information.

### Configure the first client

Install and configure Landscape Client using the dedicated guides: {ref}`how-to-install-landscape-client` and {ref}`how-to-configure-landscape-client`.

If your self-hosted Landscape server uses a self-signed or custom CA certificate, see {ref}`howto-heading-register-client-self-signed-certificate`.

### (Optional) Add an email alias

You can configure Postfix to handle Landscape Server email notifications and alerts. To ensure that important system emails get attention, you can also add an alias for Landscape on your local environment. For details, see {ref}`how-to-configure-postfix`.
