---
myst:
  html_meta:
    description: "Understand how Landscape helps you review, change, and maintain the software installed across your Ubuntu estate."
---

(explanation-software-management)=
# Software management with Landscape

Landscape helps you understand and manage software across your Ubuntu estate. It reports the deb packages and snaps installed on each managed instance, helping you identify where software needs to be installed, removed, or updated.

You can use this information to make changes on selected instances, keep required deb packages installed or absent as your estate changes, and schedule regular upgrades. Landscape records these operations and continues to report each instance's software, giving you an ongoing view of the software across your estate.

The packages available to each instance determine what Landscape can install or update. Existing repositories may already provide everything your instances need. {ref}`Self-hosted Landscape <explanation-about-self-hosted>` also provides repository management for organizations that need to control which repositories their instances use, mirror selected upstream content, or distribute internal packages.

This page explains how to use Landscape to understand and manage software across your estate.

## Understand the software on your instances

Landscape shows the software installed on each managed instance. For deb packages, you can see the installed version, other available versions, and whether an upgrade is available. For snaps, you can see the installed version, tracked channel, and hold status.

This information helps you identify differences across your estate. Two instances can have the same package installed but have different versions or upgrades available. Package availability can differ between instances, as explained later in {ref}`explanation-software-management-sources`.

Landscape shows the latest software information it has received from each instance. The information is updated after the instance reports again, so connectivity can affect how current it is.

This information helps you decide what needs to change across your estate.

(explanation-software-management-installed)=
## Change and maintain installed software

Landscape provides different ways to manage installed software depending on whether you need to make a change now, maintain an ongoing package requirement, or apply available upgrades on a schedule.

### Make an immediate change

You can {ref}`install, remove, and upgrade <how-to-web-portal-manage-snaps>` deb packages on one instance or make the same change to several selected instances.

Landscape records each requested operation as an {ref}`activity <explanation-activities>`, where you can check whether it succeeded. After the instance reports its updated software information, Landscape shows the resulting package state.

### Define ongoing package requirements

Installing or removing a package manually is a one-time change. If a group of instances should continue to have the same packages installed or absent, you can define an ongoing requirement with a {ref}`package profile <how-to-web-portal-use-package-profiles>`. Landscape attempts to install packages that should be present and remove packages that should be absent.

Every package profile belongs to an {ref}`access group <how-to-web-portal-manage-access-groups>`, which establishes where the profile can apply. The profile can apply to all instances in that scope or only to instances with specific {ref}`tags <reference-terms-tags>`. Landscape continues to apply the requirement as instances enter the profile's scope and reports any instances whose packages don't match the profile. The profile only covers the packages listed in it, so other software on the instances can still differ.

### Keep installed software updated

You can use an {ref}`upgrade profile <how-to-web-portal-use-upgrade-profiles>` to apply available deb package upgrades on a recurring schedule. The profile can apply all available upgrades or limit the schedule to security upgrades. Different groups of instances can follow schedules that match their maintenance needs.

Landscape starts upgrades according to the schedule. Each instance receives its upgrade activity when it communicates with Landscape, so connectivity can affect the installation time and when the result appears. For other ways to apply security updates, see {ref}`how-to-apply-security-updates`. For kernel updates and Livepatch, see {ref}`how-to-web-portal-manage-livepatch`.

Installing required packages and applying scheduled upgrades both depend on the software available to each instance, as explained in the next section.

(explanation-software-management-sources)=
## Understand and control package availability

Installing or upgrading a deb package depends on whether the requested package or update is available to the instance. This is why Landscape can show different available versions for instances that otherwise appear similar.

An instance gets deb packages from its configured repositories. Its APT sources identify those repositories and determine which packages and versions are available. Access to Expanded Security Maintenance (ESM) updates also depends on whether the instance is {ref}`attached to Ubuntu Pro <how-to-attach-ubuntu-pro>` and the relevant ESM services are enabled.

The configured repositories may already provide the software you need. In that case, you can install packages, maintain package requirements, and schedule upgrades without changing the sources.

Repository management supports organizations that need more control over which packages those sources provide. For example, you might want to limit the content copied from an upstream repository, make new content available to a test group before production, or distribute deb packages that your organization builds. Repository management is available in self-hosted Landscape, but not in Landscape SaaS.

Repository management controls which packages are available to instances. The {ref}`package operations, requirements, and upgrade schedules <explanation-software-management-installed>` control what Landscape installs or updates.

### Control repository content and package sources

{ref}`Repository mirroring <explanation-repo-mirroring>` lets your organization maintain a copy of selected upstream content or supply packages from an internal repository. You control the content made available from those repositories and when new content becomes available.

A {ref}`repository profile <how-to-create-repo-profile>` configures the APT sources used by its applicable instances. This connects the instances to the repositories intended for them. Configuring a source doesn't install its packages or determine when they're upgraded.

The details of setting up a mirror depend on your Landscape Server release. For Landscape Server 26.04 LTS and later, see {ref}`how-to-set-up-repository-mirroring-end-to-end`. For earlier releases, see the version-specific information in the {ref}`repository mirroring explanation <explanation-repo-mirroring>`.

## Manage snaps

Snaps use a different distribution and update model from deb packages. Landscape reports each installed snap's version, tracked channel, and hold state. You can {ref}`install, remove, refresh, hold, and unhold snaps <how-to-web-portal-manage-snaps>`, and change the channel they track.

Snaps refresh automatically to the latest revision in their tracked channel unless they're held. They don't use APT, so the deb package requirements, upgrade schedules, and repository management described earlier don't apply to them.

To mirror snaps, use [Enterprise Store](https://documentation.ubuntu.com/enterprise-store/main/). For Ubuntu Core devices, which use the Landscape Client snap, see {ref}`how-to-guides-iot-for-devices-index`.

## Example: Managing a security update across regions

For example, an administrator might use Landscape to manage a security update across instances in two regions. Landscape shows which instances have reported the update as available. The administrator can install the update on selected instances immediately or use upgrade profiles to schedule security upgrades for each region's maintenance window.

If the update isn't available on an instance, its repositories might not provide it yet, or the instance might not have reported its latest package information. An organization that manages its repositories can also control when it makes new repository content available to different instances.

Activities show whether the upgrade operations succeeded. After the instances report their updated software information, Landscape shows the version installed on each one. This gives the administrator a way to identify where the update is needed, manage when it becomes available and when upgrades begin, and confirm the result.
