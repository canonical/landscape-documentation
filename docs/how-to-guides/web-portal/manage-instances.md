---
myst:
  html_meta:
    description: "View, search, and manage instances in Landscape's web portal. Learn to manage instances, use saved searches, view details, and perform bulk operations."
---

(how-to-web-portal-manage-instances)=
# Manage instances

You can use the web portal to view, manage, and perform actions on your Ubuntu client instances.

## View and search all instances

Go to **Instances** from the sidebar to view your instances. The default view displays a list of all the instances you have permission to view, and includes information such as:

- Instance hostname or title
- Status (online/offline, alerts, reboot required, etc.)
- Operating system and version
- Tags

You can also use the search bar to find specific client instances.

## Save and reuse instance searches

Saved searches let you save and reuse instance queries in Landscape. They’re useful for quickly filtering instances by specific criteria without rebuilding the query each time.

Note that saved searches can only be used to filter instances.

```{note}
This feature is only available in self-hosted **Landscape 26.04 LTS** and later.
```

**Create a saved search**

There are two ways to create a saved search: directly from the search bar or from the full saved searches management panel. The first option lets you quickly save a query you're currently using, and the second option lets you create a new search query.

**(Option #1) From the search bar:**

1. Type your query in the **Instances** search bar
2. Click **Save search**
3. Enter a title > **Add saved search**

**(Option #2) From the management panel:**

1. Click the search bar > **Manage** > **Add saved search**
2. Enter a title and search query > **Add saved search**

The search query editor provides auto-complete and syntax suggestions to help you construct valid queries.

**Apply a saved search**

To filter your instances, click the search bar on the **Instances** page and select a saved search from the list.

**Edit or delete a saved search**

You can manage your saved searches from the dropdown list or the management panel.

To **edit**, click the **pencil** icon next to the saved search. Note that you can only edit the search query, not the title.

To **delete**, click the **trash can** icon next to the saved search and confirm the deletion.

## Manage individual instances

You can perform several management tasks from each individual instance's page. Go to **Instances** > click the instance you want to manage.

From the specific instance's page, click into any of the tabs to view information or perform various management tasks on that instance. You can perform several tasks across the different tabs on this page, such as:

- View, cancel, and undo/redo activities
- View, upgrade, or downgrade the kernel
- Manage snaps and Debian packages
- Fix security issues
- View hardware information

To view detailed information about a specific instance, click on the instance name to open its **Info** page. That page displays information such as:

- Status
- Last ping time
- Access group
- Registration details

## Perform actions on multiple instances

You can perform certain actions on multiple instances at once, such as restarting, attaching Pro tokens, or running scripts on the selected instances. From the **Instances** page:

1. Select one or more instances
1. Click the relevant action button

All actions will require you to confirm or provide more details in a side panel.

(how-to-web-portal-replace-existing-instances)=
## Replace existing instances from pending registrations

If an existing instance loses its registration and then registers again, use its pending registration to replace the existing instance. This may happen after a reinstall or lost client key.

1. Go to **Instances**.
1. Open the **Pending instances** notification and select **Review Pending Instances**.
1. Select one or more pending instances.
1. Select **Replace existing**.
1. Match each pending instance with an existing instance.
1. Select **Replace** and confirm the listed replacements.

No duplicate instance is created. Each existing instance keeps its access group and takes the pending instance's title and hostname. Its package, user, and network inventory is re-synchronized.

```{note}
For a pending WSL instance, Landscape automatically looks for a registered WSL instance on the same host with exactly the same title. Matching is case-sensitive and does not use the hostname.

If an exact match exists, Landscape replaces it instead of the selected instance. If no exact match exists, Landscape replaces the selected instance. If multiple instances on the host have the same title, the replacement target can depend on the Landscape Server version.
```

## Remove instances

To remove an instance from Landscape, go to **Instances** > click the name of the instance to delete > **More actions** > **Remove from Landscape**. You'll need to complete a prompt to confirm the removal.

To remove several instances at once, go to **Instances** > select the instances to remove > **Operations** > **Remove from Landscape**, then confirm the removal.

Removing an instance only removes it from Landscape's management. This action doesn't affect the actual machine.

You can also use {ref}`removal profiles <reference-terms-removal-profile>` to automate removal of inactive client instances.

## Manage licenses for instances

You can view your current licenses from the web portal in **Org. Settings** > **Licenses**. To get additional licenses, click **Add license**, which takes you to the [Ubuntu Pro](https://ubuntu.com/pro) page.

For more information about how licensing works in Landscape, see the {ref}`licensing documentation <explanation-licenses>`.
