---
myst:
  html_meta:
    description: "REST API endpoints to manage account preferences in Landscape. Update auto-registration, registration password, and organization settings."
---

(reference-rest-api-preferences)=
# Preferences
The endpoint(s) here are for account preferences.

## PATCH `/preferences`

Updates account preferences. This endpoint allows you to modify specific fields while leaving others unchanged.

Required parameters:

- None

Optional parameters:

- `auto_register_new_computers`: Toggle to automatically register new computers.
- `registration_password`: Registration key for auto-registering computers. A valid input is a non-empty string (3-50 chars, single line).
- `title`: The title of organization name.

```{note}
If you don't provide a value for any field in the request, the current value is unchanged.
```

Example request:

```bash
curl -X PATCH "https://landscape.canonical.com/api/v2/preferences"  \
  -H "Authorization: Bearer $JWT" \
  -H "Content-Type: application/json" \
  -d '{
    "auto_register_new_computers": false,
    "registration_password": "new-registration-key",
    "title": "changed_title"
  }'
```

Example response:

```json
{
    "auto_register_new_computers": false,
    "registration_password": "new-registration-key",
    "title": "changed_title"
}
```
