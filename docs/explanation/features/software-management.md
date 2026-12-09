---
myst:
  html_meta:
    description: "Understand how Landscape reports and manages deb packages and snaps across Ubuntu instances, and how APT sources and repository management affect what instances can install."
---

(explanation-software-management)=
# Software management with Landscape

Landscape helps you manage software across a group of Ubuntu instances. You can see which deb packages and snaps are installed and how instances differ, change software on selected instances or define what a group should have, control which packages a group can obtain, and schedule updates.

This page gives an overview of these capabilities and how they work together. It covers how Landscape keeps track of the software on each instance, where instances get their packages from, the difference between a one-time change and an ongoing requirement for a group, and how snaps are handled. 

## Installed software and available versions

Landscape Client runs on each managed instance and reports the instance's software to Landscape Server. For deb packages, this includes which packages are installed and at which version, which versions the instance can obtain from its APT sources, which of those are upgrades, and which packages are held. For snaps, it includes each snap's version, the channel it tracks, and whether it's held.

Two instances can have different versions of a package installed, or different upgrades available, because they use different APT sources, run different Ubuntu releases, or last reported at different times.

Landscape shows the state that each instance last reported. It doesn't check instances when you look at them. A new version added to an instance's sources doesn't show as available until the instance refreshes its package lists and reports again, and an instance that has been offline shows older information.

## How APT sources determine package availability

Landscape installs and upgrades deb packages through APT on each instance, so it can only use the versions that the instance's APT sources offer.

If your instances use their default APT sources, such as the Ubuntu archive, and those sources offer the packages you need, you don't need to change where packages come from. You can install packages, set requirements for a group, and schedule upgrades directly.

Managing sources becomes useful when your organization wants to control which packages its instances can obtain, when new content reaches a group, or how it distributes its own deb packages. For example, an organization might make updates available to a test group before production, or distribute packages that it builds itself.

In that case, it helps to separate four things: the content that's available, where it's published, which sources each instance uses, and what actually installs or upgrades a package. Making content available or configuring a source doesn't install anything on its own.

### Sources configured through Landscape

You can use a {ref}`repository profile <how-to-create-repo-profile>` to set the APT sources for a group of instances. Landscape applies the sources when an instance becomes associated with the profile, but it doesn't monitor them afterwards. If an instance's sources are later changed outside Landscape, Landscape doesn't detect it.

By default, the profile's sources replace the instance's existing sources. If the profile doesn't include a source such as the Ubuntu archive, the instance can no longer obtain packages from it. You can {ref}`configure Landscape Client <howto-heading-repository-configuration-enforcement>` to keep the existing sources in `/etc/apt/sources.list.d`.

### Mirrored and internal repositories

With {ref}`repository mirroring <explanation-repo-mirroring>`, you can keep your own copy of an upstream repository, optionally limited to selected packages, or create a repository for packages that you supply. In Landscape Server 26.04 LTS and later, you publish these repositories, and your instances download packages from the published repository. Repository mirroring is available in self-hosted Landscape and Managed Landscape, but not in Landscape SaaS. Earlier releases use a different repository model, described in the repository mirroring explanation.

Publishing writes a snapshot of the repository's content at that time. New content isn't available to instances until you publish again, and an instance only sees it after it next refreshes its package lists. Publishing controls only what that repository offers, so an instance that also uses other sources can still obtain packages from them.

Because publishing decides what the repository offers, it's how an organization controls when new content reaches the instances that use it. For example, publishing the same content for a test group first, and later for production, lets you try updates before they reach all instances. To set up repository mirroring, see {ref}`how-to-set-up-repository-mirroring-end-to-end`.

## One-time changes to selected instances

You can {ref}`install, remove, upgrade, downgrade, and hold <how-to-web-portal-manage-snaps>` deb packages on one instance or on several at once. Holding a package prevents it from being upgraded in the background until you remove the hold.

In Landscape Server 26.10 and later, you can {ref}`change deb packages on up to 100 instances at once <how-to-web-portal-manage-packages-multiple-instances>`. This is available on self-hosted Landscape and to select Landscape SaaS accounts. Before you confirm the change, Landscape shows which instances it would apply to and which it would skip, based on each instance's last report. For an installation, an instance can be skipped because the package is already installed, or because no suitable version is available to it. If the instance's last report is out of date, the actual situation might be different.

Landscape makes each change by creating an activity for the instance. The activity records whether the change succeeded, and the instance's next report shows what's installed. APT resolves dependencies as usual, so a change can also install, upgrade, or remove other packages.

A one-time change applies only to the instances you select. Instances that join the group later aren't affected. If a requirement should keep applying to a group, use a package profile instead.

## Requirements for a group of instances

If a group of instances should always have certain deb packages, or never have them, you can define this with a {ref}`package profile <how-to-web-portal-use-package-profiles>`. For example, if every server in a group needs a monitoring agent, installing it once covers only the servers you have today. A package profile that requires the agent also covers servers that join the group later.

A profile applies to instances in an {ref}`access group <how-to-web-portal-manage-access-groups>`, either all of them or only those with specific {ref}`tags <reference-terms-tags>`. Landscape applies matching profiles to newly accepted instances, and updates an instance's profiles when its tags or access group change. Repository profiles and upgrade profiles apply to instances in the same way.

Landscape applies the profile to each instance it covers, and reports instances that don't comply with it. If a required package isn't available from an instance's sources, the installation fails and Landscape reports the instance as not compliant. Make sure that the instances can obtain the packages before you rely on a package profile to install them.

A package profile only covers the packages you list, so other software on the instances can still differ. To prevent a package from being installed, you can combine a package profile with APT preferences, as described in {ref}`how-to-web-portal-manage-snaps`.

## Scheduled upgrades

To keep instances up to date without starting each upgrade yourself, you can use an {ref}`upgrade profile <how-to-web-portal-use-upgrade-profiles>`. It upgrades deb packages on a recurring schedule, and can install all available upgrades or only security upgrades.

At each scheduled time, Landscape creates upgrade activities based on the upgrades that each instance last reported. Each instance runs its activity the next time it contacts Landscape Server, so the schedule sets when Landscape creates the upgrade activities, not the exact time the upgrades are installed.

An upgrade profile controls when upgrades happen. The upgrades that each instance can obtain still depend on its sources. If you use repository mirroring to control when updates reach a group, publishing decides which updates are available, and the upgrade profile decides when they're installed.

For other ways to apply security updates, see {ref}`how-to-apply-security-updates`. For kernel updates and Livepatch, see {ref}`how-to-web-portal-manage-livepatch`.

## Snaps

Snaps are updated differently from deb packages. On each instance, snaps refresh automatically in the background to the latest revision in the channel they track. Changing a snap's channel changes what it refreshes to, and holding a snap stops it from refreshing in the background until you remove the hold.

You can {ref}`install, remove, refresh, hold, and unhold snaps <how-to-web-portal-manage-snaps>`, and change the channel they track. Managing snaps on many instances at once requires Landscape Server 26.10 or later.

The deb features on this page don't apply to snaps. Snaps don't come from APT sources, so repository profiles and repository mirroring don't affect them. To mirror snaps, use [Enterprise Store](https://documentation.ubuntu.com/enterprise-store/main/). Package profiles and upgrade profiles also only manage deb packages.

On Ubuntu Core devices managed with the Landscape Client snap, deb package management isn't available. For those devices, see {ref}`how-to-guides-iot-for-devices-index`.

## Example: A security upgrade on two servers

Consider two servers that run the same Ubuntu release, have the same version of a deb package installed, and use the same upgrade profile, which installs security upgrades. Landscape reports a security upgrade for the package on the first server, but not on the second.

The reports show what each server could obtain when it last reported, but not why they differ. The second server's report might be out of date, or its sources might not offer the update yet. In this case, the administrator finds that the first server gets the package from the Ubuntu archive, while the second gets it from an internal mirror, and that the mirror hasn't been synced and published since the update was released. The reports alone wouldn't show this. The administrator had to check the server's sources and what the mirror has published.

At its next scheduled time, the upgrade profile creates an upgrade activity for the first server but not for the second, because the second server hasn't reported the upgrade. Running the profile more often wouldn't help. The mirror first has to be synced and published. The second server can then obtain it after it next refreshes its package lists, and once it reports the update as a security upgrade, a later run of the upgrade profile can install it.

An organization that doesn't use an internal mirror can see the same pattern for a simpler reason: a server that hasn't reported recently doesn't show the upgrade yet. In either case, the upgrade activity shows whether the upgrade succeeded, and the server's next report shows the new installed version.
