---
myst:
  html_meta:
    description: "REST API endpoints for employee authentication and access to associated Landscape computers."
---

(reference-rest-api-employee-access)=
# Employee access

These endpoints provide employee authentication and access to data associated with the authenticated employee. The computer endpoints require the employee management feature to be enabled. See {ref}`reference-rest-api-employees` for employee administration endpoints.

````{note}
This employee provisioning feature is supported from Landscape Server `25.10` onwards, and only on self-hosted deployments. It is not intended for {ref}`Quickstart <how-to-quickstart-installation>` deployments.

To enable employee management features in self-hosted Landscape, add:

```ini
[features]
employee_management = true
```

The employee management feature is intended to be used with autoinstall provisioning. See {ref}`how-to-ubuntu-installer-configure-landscape-deployment` for deployment-specific instructions to enable employee management and autoinstall provisioning.

Replace `landscape.example.com` in the examples with your self-hosted Landscape Server hostname.
````

## GET `/employee-access/auth/start`

Start the employee OIDC authorization code flow. The response contains the URL to which the user agent must be redirected for authentication. This endpoint does not require authentication.

Query parameters:

- `id`: The ID of the account OIDC configuration to use. If omitted, use standalone OIDC. The configuration must belong to the account selected by the request's subdomain and be enabled. Unknown IDs return `404 Not Found`; disabled configurations return `403 Forbidden`.
- `attach_code`: The attach code that binds the login attempt to an Ubuntu installer session. An invalid or expired attach code returns `400 Bad Request`.
- `return_to`: The path to return the employee to after authentication.
- `external`: Whether `return_to` is outside the new dashboard. Defaults to false.

Example request:

```bash
curl -X GET "https://landscape.example.com/api/v2/employee-access/auth/start?return_to=/employee-access/computers" \
  -c cookies.txt
```

Example response (`200 OK`):

```json
{
  "location": "https://idp.example.com/authorize?client_id=landscape&response_type=code&scope=<scopes>&nonce=<nonce>&redirect_uri=https%3A%2F%2Flandscape.example.com%2Fportal%2Fhandle-auth%2Foidc&state=<state>"
}
```

The shown redirect URI is the default in Landscape Server 26.10 onwards. In 25.10 and 26.04, the default is `/new_dashboard/handle-auth/oidc`. Deployments can configure a different OIDC redirect URI, and account OIDC configurations can include the account subdomain. The endpoint also sets encrypted state and nonce cookies. The user agent must preserve these cookies through authentication because the callback validates them.

After the OIDC provider redirects back with `code` and `state`, complete the flow by calling `GET /auth/handle-code` with those values and the cookies saved when starting the flow:

```bash
curl -X GET "https://landscape.example.com/api/v2/auth/handle-code?code=<authorization-code>&state=<state>" \
  -b cookies.txt
```

For an employee authentication flow, this endpoint returns a login response whose `token` field contains the employee JWT. It also sets the `landscape_session_jwt` cookie. Set the token from the response as the `JWT` environment variable used in the remaining examples:

```bash
export JWT="<employee-jwt>"
```

## GET `/employee-access/login/methods`

Get the login methods available to employees for the current deployment and account. This endpoint does not require authentication. Only OIDC login methods are available to employees; `ubuntu_one`, `password`, and `pam` are always reported as unavailable and disabled.

Example request:

```bash
curl -X GET https://landscape.example.com/api/v2/employee-access/login/methods
```

Example response (`200 OK`):

```json
{
  "oidc": {
    "available": true,
    "configurations": []
  },
  "standalone_oidc": {
    "available": true,
    "enabled": true
  },
  "ubuntu_one": {
    "available": false,
    "enabled": false
  },
  "password": {
    "available": false,
    "enabled": false
  },
  "pam": {
    "available": false,
    "enabled": false
  }
}
```

For standalone OIDC, `available` and `enabled` both indicate whether standalone OIDC is configured for the deployment. For account OIDC, `available` indicates whether the account can use custom OIDC configurations. Each object in `oidc.configurations` contains the configuration's `name`, `provider`, `enabled`, and `id`; disabled configurations are included.

## GET `/employee-access/me`

Get information about the currently authenticated employee. An unauthenticated request returns an empty object with `200 OK`.

Example request:

```bash
curl -X GET https://landscape.example.com/api/v2/employee-access/me \
  -H "Authorization: Bearer $JWT"
```

Example response for an authenticated employee (`200 OK`):

```json
{
  "current_account": "onward",
  "email": "alex@example.com",
  "name": "Alex Example",
  "accounts": [
    {
      "default": true,
      "name": "onward",
      "title": "Onward, Inc.",
      "subdomain": "onward",
      "classic_dashboard_url": "https://landscape.example.com/account/onward"
    }
  ],
  "has_password": false,
  "global_roles": [],
  "token": "<HIDDEN>",
  "return_to": null,
  "attach_code": null,
  "invitation_id": null
}
```

The `global_roles` field is returned from Landscape Server 26.10 onwards; earlier releases omit it. The `token` field is always `"<HIDDEN>"`; use the employee JWT obtained from the OIDC completion step to authenticate subsequent requests.

## GET `/employee-access/computers`

List the computers associated with the authenticated employee. This endpoint requires an employee JWT.

Example request:

```bash
curl -X GET https://landscape.example.com/api/v2/employee-access/computers \
  -H "Authorization: Bearer $JWT"
```

Example response (`200 OK`):

```json
{
  "count": 1,
  "results": [
    {
      "id": 23,
      "title": "Alex's workstation",
      "hostname": "workstation-23",
      "comment": "",
      "total_memory": 16777216,
      "total_swap": 8388608,
      "registered_at": "2026-09-22T10:00:00Z",
      "reboot_required_flag": false,
      "update_manager_prompt": "normal",
      "clone_id": null,
      "last_exchange_time": "2026-09-22T10:15:00Z",
      "last_ping_time": "2026-09-22T10:15:00Z",
      "tags": ["desktop"],
      "access_group": "global",
      "distribution": "24.04",
      "distribution_info": {
        "code_name": "noble",
        "description": "Ubuntu 24.04 LTS",
        "distributor": "Ubuntu",
        "release": "24.04"
      },
      "cloud_instance_metadata": {},
      "vm_info": null,
      "container_info": null,
      "default_child": null,
      "ubuntu_pro_info": null,
      "livepatch_info": null,
      "ubuntu_pro_reboot_required_info": null,
      "num_child": 0,
      "cloud_init": {},
      "archived": false,
      "employee_id": 12,
      "machine_id": "<machine-uuid>",
      "is_wsl_instance": false,
      "children": [],
      "is_default_child": null,
      "parent": null,
      "grouped_hardware": null,
      "provisioning_info": {
        "provisioned_at": "2026-09-22T10:15:00Z",
        "autoinstall": "default.yaml"
      }
    }
  ]
}
```

The list includes only computers associated with the authenticated employee. Soft-deleted computers are omitted. `provisioning_info` is `null` if the computer has not been provisioned through an autoinstall file.

## GET `/employee-access/computers/<int:computer_id>`

Get a computer associated with the authenticated employee. This endpoint requires an employee JWT.

Path parameters:

- `computer_id`: The ID of the computer associated with the employee.

Example request:

```bash
curl -X GET https://landscape.example.com/api/v2/employee-access/computers/23 \
  -H "Authorization: Bearer $JWT"
```

Example response (`200 OK`):

```json
{
  "id": 23,
  "title": "Alex's workstation",
  "hostname": "workstation-23",
  "comment": "",
  "total_memory": 16777216,
  "total_swap": 8388608,
  "registered_at": "2026-09-22T10:00:00Z",
  "reboot_required_flag": false,
  "update_manager_prompt": "normal",
  "clone_id": null,
  "last_exchange_time": "2026-09-22T10:15:00Z",
  "last_ping_time": "2026-09-22T10:15:00Z",
  "tags": ["desktop"],
  "access_group": "global",
  "distribution": "24.04",
  "distribution_info": {
    "code_name": "noble",
    "description": "Ubuntu 24.04 LTS",
    "distributor": "Ubuntu",
    "release": "24.04"
  },
  "cloud_instance_metadata": {},
  "vm_info": null,
  "container_info": null,
  "default_child": null,
  "ubuntu_pro_info": null,
  "livepatch_info": null,
  "ubuntu_pro_reboot_required_info": null,
  "num_child": 0,
  "cloud_init": {},
  "archived": false,
  "employee_id": 12,
  "machine_id": "<machine-uuid>",
  "is_wsl_instance": false,
  "children": [],
  "is_default_child": null,
  "parent": null,
  "grouped_hardware": null,
  "provisioning_info": {
    "provisioned_at": "2026-09-22T10:15:00Z",
    "autoinstall": "default.yaml"
  }
}
```

The endpoint returns `404 Not Found` if the computer does not exist, is soft-deleted, or is not associated with the authenticated employee.
