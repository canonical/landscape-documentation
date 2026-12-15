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

## POST `/password-reset/request`

Landscape version: 27.04 and later

Request a password reset email for a local account on a self-hosted Landscape deployment. This endpoint does not require authentication.

The `202` response is the same for eligible accounts, unknown email addresses, accounts without a local password, and failures to queue the recovery email. A recovery email is sent only when the email address belongs to an account with a local password. Repeated requests within five minutes do not replace the existing recovery token or send another email.

Required parameters:

- `email`: The email address associated with the local account.

Example request:

```bash
curl -X POST "https://landscape.example.com/api/v2/password-reset/request" \
  -H "Content-Type: application/json" \
  -d '{"email": "administrator@example.com"}'
```

Response codes:

- `202`: The request was accepted. There is no response body.
- `400`: The request body or email address is invalid.
- `404`: Password recovery is unavailable on this deployment.

## GET `/password-reset/<secure-token>/status`

Landscape version: 27.04 and later

Check whether a password reset token is valid without consuming it. This endpoint does not require authentication and is available only on self-hosted deployments with local password authentication.

Tokens expire after 24 hours. The response includes `Cache-Control: no-store`.

Path parameters:

- `secure-token`: The opaque token from the password reset email.

Example request:

```bash
curl -X GET "https://landscape.example.com/api/v2/password-reset/<secure-token>/status"
```

Example response:

```json
{
  "valid": true
}
```

Response codes:

- `200`: The token is valid.
- `400`: The token is invalid, expired, superseded, or already used.
- `404`: Password recovery is unavailable on this deployment.

## POST `/password-reset/confirm`

Landscape version: 27.04 and later

Set a new local password using a valid recovery token. This endpoint does not require authentication and is available only on self-hosted deployments with local password authentication.

The email address must match the account associated with the token. A successful reset consumes the token and invalidates all existing API and web-portal JWTs for that user across all Landscape accounts. JWTs belonging to other users are unaffected. It does not log the user in.

Required parameters:

- `token`: The opaque token from the password reset email.
- `email_address`: The email address associated with the token.
- `new_password`: The new password with a minimum length of 3 and maximum length of 50.

Example request:

```bash
curl -X POST "https://landscape.example.com/api/v2/password-reset/confirm" \
  -H "Content-Type: application/json" \
  -d '{"token": "<secure-token>", "email_address": "administrator@example.com", "new_password": "more_secure_pwd"}'
```

Response codes:

- `204`: The password was changed. There is no response body.
- `400`: The request is invalid, or the token is invalid, expired, superseded, or already used.
- `401`: The email address does not match the token.
- `404`: Password recovery is unavailable on this deployment.
