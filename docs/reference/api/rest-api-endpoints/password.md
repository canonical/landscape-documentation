---
myst:
  html_meta:
    description: "REST API endpoints to update user passwords in Landscape. Change password securely with current password verification."
---

(reference-rest-api-password)=
# Password

## PUT `/password`

Apply a new password.

Path parameters:

- None

Required parameters:

- `password`: The current password.
- `new_password`: The new password with a minimum length of 3 and maximum length of 50.

Optional parameters:

- None

Example request:

```bash
curl -X PUT "https://landscape.canonical.com/api/v2/password" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $JWT" \
  -d '{"password": "pwd", "new_password": "more_secure_pwd"}' 
```

## POST `/password-reset:request`

Landscape version: 27.04 and later

Request a password reset email for an account with password authentication on a self-hosted Landscape deployment. This endpoint does not require authentication. Both password-reset endpoints return errors as JSON objects with `error` and `message` fields.

Required JSON body parameters:

- `email` (string): The email address associated with the account. Landscape validates and normalizes this value using the same `EmailStr` rules as login and self-hosted account creation. The complete normalized address is matched case-insensitively, with SQL wildcard characters treated literally.

Example request:

```bash
curl -X POST "https://landscape.example.com/api/password-reset:request" \
  -H "Content-Type: application/json" \
  -d '{"email": "administrator@example.com"}'
```

Every valid email submission returns the same empty `202` response, whether or not an eligible person exists or an email is sent. The response does not confirm that the address is registered or that an email was sent. Landscape sends recovery email only when exactly one matching person has a password. External-only people do not affect this selection. If no matching person has a password, or more than one does, Landscape sends no email.

For an eligible person, Landscape creates a one-time token valid for 24 hours and queues a recovery email. Repeated requests within 15 minutes of an accepted recovery email return `202` without replacing the token or sending another email. After this cool-down, a new request creates a replacement token and invalidates earlier tokens.

The recovery email links to the configured externally reachable UI URL. The link carries the token in a URI fragment:

```text
<ui-root>/reset-password#token=<token>
```

Response codes:

- `202`: The request was accepted. There is no response body.
- `400`: The request body or email address is invalid.
- `404`: Password recovery is unavailable on this deployment.

## POST `/password-reset:confirm`

Landscape version: 27.04 and later

Set a new password using a valid recovery token. This endpoint does not require authentication and is available only on self-hosted deployments with password authentication. The token identifies the person, so no email address or account identifier is required.

Required JSON body parameters:

- `token` (string): The opaque, one-time token from the password reset email.
- `new_password` (string): The new password. It must contain 3 to 50 characters and satisfy the configurable password-strength rules used by self-hosted account creation. When strength enforcement is enabled, the password must contain at least eight characters, an uppercase letter, a lowercase letter, and a digit. When disabled, only the 3-to-50-character constraint applies.

Example request:

```bash
curl -X POST "https://landscape.example.com/api/password-reset:confirm" \
  -H "Content-Type: application/json" \
  -d '{"token": "<secure-token>", "new_password": "more_secure_pwd"}'
```

A successful request changes the password, consumes all recovery tokens for that person, and invalidates previously issued JWTs. It does not issue a login token. JWTs issued after the reset remain valid. Unknown, expired, replaced, consumed, and password-ineligible tokens all return the same generic `400` response with error `InvalidPasswordResetToken`; the response does not identify which condition occurred.

Response codes:

- `204`: The password was changed. There is no response body. The response includes `Cache-Control: no-store`.
- `400`: The request body, password, or token is invalid. Password validation failures leave the current password and recovery token unchanged, so the request can be corrected and retried with the same token.
- `404`: Password recovery is unavailable on this deployment.
