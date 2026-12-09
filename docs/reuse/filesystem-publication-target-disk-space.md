```{note}
If your mirror doesn't preserve upstream signatures, syncing downloads the packages into Debarchive's own storage (under `/var/snap/landscape-debarchive/common` by default), and they stay there after you publish. With a filesystem publication target, the target system also stores the published repository, so plan for roughly double the repository disk space. With S3 or Swift targets, publishing uploads the packages to the target, so the Debarchive machine needs local disk space only for the synced mirror.

Mirrors that preserve the upstream signing key aren't synced into Debarchive storage; publishing downloads the packages from the upstream repository and writes them directly to the target. The Debarchive machine then needs little local disk space for an S3 or Swift target, or the full repository size in the publication directory for a filesystem target.
```
