---
myst:
  html_meta:
    description: "Configure a Juju deployment of Landscape for WSL. Enable the Hostagent Messenger service and serve it over HTTPS through HAProxy."
---

(how-to-wsl-configure-juju-deployment)=
# How to configure a Juju deployment of Landscape for WSL

Ubuntu Pro for WSL connects to the Hostagent Messenger service of Landscape Server on port 6554. This guide describes how to enable this service on a Landscape Server charm deployment, and how to route it through HAProxy.

## Enable the service

Enable the service by setting `enable_hostagent_messenger` to `true`:

```sh
juju config landscape-server enable_hostagent_messenger=true
```

## Integrate with HAProxy and a TLS certificates provider

````{note}
This section requires Landscape Server charm revision 599 or later. With these revisions, `hostagent-messenger-haproxy-route` uses the `haproxy-route` interface over HTTPS, and the `haproxy-route-tcp` interface isn't supported for this endpoint, because it doesn't negotiate ALPN. If you already integrated the endpoint with `haproxy:haproxy-route-tcp`, see {ref}`how-to-wsl-juju-upgrade`.

Earlier revisions don't have the `certificates` endpoint, and only support `haproxy-route-tcp` for this endpoint:

```sh
juju integrate landscape-server:hostagent-messenger-haproxy-route haproxy:haproxy-route-tcp
```

With these revisions, HAProxy doesn't negotiate ALPN on port 6554, so the Ubuntu Pro for WSL agent needs the `GRPC_ENFORCE_ALPN_ENABLED` workaround described in {ref}`how-to-register-wsl-hosts`.
````

Ubuntu Pro for WSL uses gRPC, which requires HTTP/2 to be negotiated with ALPN (`h2`) during the TLS handshake. To support this, the charm and HAProxy use three certificate-related relations:

- `landscape-server:certificates` provides the certificate that the `landscape-hostagent-messenger` service on each Landscape Server unit serves TLS with. The charm requests the certificate with the unit's private IP address as an IP SAN.
- `haproxy:receive-ca-certs` provides the CA certificates that HAProxy uses to verify the Landscape Server unit certificates.
- `haproxy:certificates` provides the certificate that HAProxy presents to Ubuntu Pro for WSL on port 6554.

The `hostagent-messenger-haproxy-route` endpoint uses the `haproxy-route` interface with the HTTPS protocol and external gRPC port `6554`. HAProxy negotiates ALPN `h2` with Ubuntu Pro for WSL, and re-encrypts the traffic to the backend while verifying the backend certificate.

The same TLS certificates provider must issue the Landscape Server unit certificates and provide the CA certificate that HAProxy trusts to verify them. This requirement applies specifically to `landscape-server:certificates` and `haproxy:receive-ca-certs`. This example uses `self-signed-certificates`, which is only suitable for testing:

```sh
juju integrate landscape-server:certificates self-signed-certificates:certificates
juju integrate haproxy:receive-ca-certs self-signed-certificates:send-ca-cert
juju integrate landscape-server:hostagent-messenger-haproxy-route haproxy:haproxy-route
```

Use a provider that can issue certificates for private IP addresses. Public ACME providers such as `lego` can't issue the Landscape Server unit certificates when their certificate requests contain private IP SANs.

HAProxy's public-facing certificate is separate from this requirement. HAProxy can present a certificate from a different provider, such as `lego`, on port 6554. If you already integrated `haproxy:certificates` with a provider (see {ref}`how-to-migrate-to-26-04-charm`), keep that integration. For `landscape-server:certificates`, use a provider that can issue certificates for private IP addresses, and integrate the same provider with `haproxy:receive-ca-certs`.

If you use a different provider for the unit certificates, substitute it in the first two commands, using the endpoint names that provider documents. For example, `manual-tls-certificates` provides `trust_certificate` instead of `send-ca-cert`.

```{important}
The `haproxy:receive-ca-certs` integration is required. Without it, HAProxy rejects the Hostagent Messenger route and doesn't serve port 6554.
```

The certificate that HAProxy presents on port 6554 must be trusted by the Windows machines. Ubuntu Pro for WSL uses the Windows certificate stores, or the certificate set in `ssl_public_key` of its Landscape configuration. See {ref}`how-to-register-wsl-hosts`.

## Disable the service

Disable the service by setting `enable_hostagent_messenger` to `false`:

```sh
juju config landscape-server enable_hostagent_messenger=false
```

(how-to-wsl-juju-upgrade)=
## Switch an existing deployment to `haproxy-route`

Charm revisions earlier than 599 integrate `landscape-server:hostagent-messenger-haproxy-route` with `haproxy:haproxy-route-tcp`. HAProxy doesn't negotiate ALPN on that interface, so Ubuntu Pro for WSL can only connect if the `GRPC_ENFORCE_ALPN_ENABLED` environment variable is set to `false` for its agent.

Revision 599 and later replace that relation with `haproxy-route` over HTTPS. It doesn't keep the `haproxy-route-tcp` relation, and Juju refuses to refresh the charm while that relation exists. Remove the old relation first, then refresh and create the new relations:

1. Remove the old relation:

   ```sh
   juju remove-relation landscape-server:hostagent-messenger-haproxy-route haproxy:haproxy-route-tcp
   ```

1. Refresh the charm, then upgrade the packages as described in {ref}`how-to-heading-upgrade-juju`.

   ```sh
   juju refresh landscape-server --channel 26.10/stable
   ```

1. Integrate `landscape-server:certificates` and `haproxy:receive-ca-certs` with the same provider, as described above. This provider must be able to issue certificates for private IP addresses; it doesn't have to be the provider that issues HAProxy's public certificate.
1. Integrate the endpoint with `haproxy:haproxy-route`:

   ```sh
   juju integrate landscape-server:hostagent-messenger-haproxy-route haproxy:haproxy-route
   ```

1. Verify the connection as described in {ref}`how-to-wsl-verify-juju`.

Windows machines can't reach Landscape on port 6554 between removing the old relation and the new one becoming active. They reconnect automatically afterwards.

(how-to-wsl-verify-juju)=
## Verify the deployment

Check that HAProxy negotiates ALPN `h2` on port 6554. The output should include `ALPN protocol: h2`:

```sh
openssl s_client -alpn h2 -connect <LANDSCAPE_SERVER_HOST>:6554 </dev/null 2>/dev/null | grep "ALPN protocol"
```

Then register a Windows machine as described in {ref}`how-to-register-wsl-hosts`.

## Troubleshoot

- **The output has no `ALPN protocol: h2` line:** the endpoint might still be integrated with `haproxy:haproxy-route-tcp`. Run `juju status --relations` to check, and follow {ref}`how-to-wsl-juju-upgrade`.
- **Port 6554 doesn't accept connections:** the route isn't published or HAProxy rejected it. Landscape Server publishes the route only after the unit has a certificate from the `certificates` relation and the installed Landscape Server packages can serve TLS for Hostagent Messenger, so confirm that `enable_hostagent_messenger` is `true`, that `landscape-server:certificates` is integrated, and that the packages are upgraded. HAProxy rejects the route if `haproxy:receive-ca-certs` isn't integrated.
- **The HAProxy backend is `DOWN`:** HAProxy can't verify the Landscape Server unit certificates. Confirm that `landscape-server:certificates` and `haproxy:receive-ca-certs` are integrated with the same provider, and that the provider can issue certificates for private IP addresses.
- **Ubuntu Pro for WSL rejects the certificate:** the certificate on port 6554 isn't signed by a CA in the Windows certificate stores, and isn't set in `ssl_public_key`.
