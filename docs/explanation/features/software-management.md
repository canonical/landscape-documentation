---
myst:
  html_meta:
    description: "Understand how Landscape reports and manages deb packages and snaps across Ubuntu instances, and how APT sources and repository management affect what instances can install."
---

(explanation-software-management)=
# Software management with Landscape

Landscape helps you manage software across a group of Ubuntu instances. You can see which deb packages and snaps are installed on each instance and use that information to decide where changes are needed. From there, you can install, remove, or update software on the instances you select.

Landscape also helps you manage what stays installed over time. You can define which deb packages a group of instances should have and schedule regular upgrades for that group. Those requirements and schedules also apply to instances that join the group later. You can manage the repositories a group uses to control which package versions are available to its instances.

This page gives an overview of these capabilities and how they work together.

## Installed software and available versions

Landscape Client runs on each managed instance and reports its software to Landscape Server. For deb packages, Landscape shows what's installed, which versions the instance can obtain, and which upgrades are available. For snaps, it shows each snap's version, the channel it tracks, and whether it's held.

Two instances can have the same deb package installed and still have different upgrades available. For example, one might use the Ubuntu archive while the other uses an internal repository that hasn’t published the latest version. The timing of each instance’s last report also matters. If an instance has been offline, Landscape still shows the package information it reported before it went offline.

## One-time changes to selected instances

You can {ref}`install, remove, and upgrade <how-to-web-portal-manage-snaps>` deb packages on one instance, or select several instances and make the same change to all of them. You don't need a tag, a profile, or a predefined group to do this. To manage packages on several instances, see {ref}`how-to-web-portal-manage-packages-multiple-instances`.

Landscape makes each change by creating an activity for each instance, which records whether the change succeeded. The instance's next report then shows what's installed.

## Ongoing package requirements

A one-time change doesn't affect instances that are added later. To make certain deb packages a standing requirement for a group of instances, you can use a {ref}`package profile <how-to-web-portal-use-package-profiles>`. A package profile lists the packages that the instances should have, and can also list packages that they shouldn't have.

Each package profile belongs to an {ref}`access group <how-to-web-portal-manage-access-groups>`, which determines the instances that the profile can apply to. Access groups also determine which administrators can manage which instances. A package profile can apply to all instances in its access group, or only to instances that have specific {ref}`tags <reference-terms-tags>`, which are labels that administrators assign to instances. Landscape applies matching profiles to newly accepted instances, and updates an instance's profiles when its tags or access group change. A package profile therefore also covers instances that come into scope later.

If a required package isn't available from an instance's sources, the installation fails and Landscape reports the instance as not compliant. Make sure that the instances can obtain the packages, as described in {ref}`explanation-software-management-sources`, before you rely on a package profile to install them.

A package profile only covers the packages you list, so other software on the instances can still differ. To prevent a package from being installed, you can combine a package profile with APT preferences that you create using remote script execution, as described in {ref}`how-to-web-portal-manage-snaps`.

## Scheduled upgrades

To keep instances up to date without starting each upgrade yourself, you can use an {ref}`upgrade profile <how-to-web-portal-use-upgrade-profiles>`. An upgrade profile sets a recurring upgrade schedule for the instances in its scope. It upgrades deb packages, and can install all available upgrades or only security upgrades. The schedule sets when Landscape starts the upgrades, not the exact time they're installed on each instance.

An upgrade profile controls when upgrades happen. The upgrades that each instance can obtain still depend on its APT sources. If you use repository mirroring to control which updates are available to a group, the upgrade profile still decides when they're installed.

For other ways to apply security updates, see {ref}`how-to-apply-security-updates`. For kernel updates and Livepatch, see {ref}`how-to-web-portal-manage-livepatch`.

(explanation-software-management-sources)=
## Controlling which packages are available

Landscape installs and upgrades deb packages through APT on each instance, so an instance can only get the versions that its APT sources offer.

If your instances use their default APT sources, such as the Ubuntu archive, and those sources offer what you need, you don't need to change anything. You can install packages, set requirements for a group, and schedule upgrades directly.

With repository management, you can also control which packages your instances can obtain, and when. For example, you might make updates available to a test group before production, or distribute packages that you build yourself. Repository management is available in self-hosted Landscape and Managed Landscape, but not in Landscape SaaS. Configuring sources makes packages available, but it doesn't install them. Packages are installed and upgraded through the options described in the previous sections.

### Sources configured through Landscape

Instances already have APT sources configured. You can use a {ref}`repository profile <how-to-create-repo-profile>` to set the APT sources for a group of instances instead. By default, the profile's sources replace the instance's existing sources, so include every source that the instances still need, such as the Ubuntu archive. You can also {ref}`configure Landscape Client <howto-heading-repository-configuration-enforcement>` to leave the source files in `/etc/apt/sources.list.d` in place.

### Mirrored and internal repositories

With {ref}`repository mirroring <explanation-repo-mirroring>`, you can keep your own copy of an upstream repository, optionally limited to selected packages, or create a repository for packages that you supply. Your instances then get packages from your repository.

You decide when new content is made available to your instances, which is how you control when updates arrive. For example, making the same content available to a test group first, and later to production, lets you try updates before they reach all instances. In Landscape Server 26.04 LTS and later, you can follow {ref}`how-to-set-up-repository-mirroring-end-to-end` to set this up. Earlier releases are described in the {ref}`repository mirroring explanation <explanation-repo-mirroring>`.

## Snaps

Snaps are updated differently from deb packages. On each instance, snaps refresh automatically in the background to the latest revision in the channel they track. Changing a snap's channel changes what it refreshes to, and holding a snap stops it from refreshing in the background until you remove the hold.

You can {ref}`install, remove, refresh, hold, and unhold snaps <how-to-web-portal-manage-snaps>`, and change the channel they track.

The deb features on this page don't apply to snaps. Snaps don't come from APT sources, so repository profiles and repository mirroring don't affect them. To mirror snaps, use [Enterprise Store](https://documentation.ubuntu.com/enterprise-store/main/). Package profiles and upgrade profiles also only manage deb packages.

For Ubuntu Core devices, which use the Landscape Client snap, see {ref}`how-to-guides-iot-for-devices-index`.

## Example: Rolling out a security update across regions

Consider an organization with servers in two regions, each tagged by region. It wants security updates installed outside business hours in each region. To do this, it uses two upgrade profiles that only install security upgrades. Each profile applies to the servers with one region's tag and is scheduled for a quiet time in that region.

When a security update is released, an upgrade profile can only install it on a server once the server's APT sources offer the update and the server has reported it to Landscape. The upgrade profiles decide when the upgrades start in each region, not which updates are available. If the servers use the Ubuntu archive, each server gets the update from there, and its region's profile starts the upgrade at the scheduled time.
