```{note}
If your mirror doesn't preserve upstream signatures, syncing downloads the packages into Debarchive's own storage (under `/var/snap/landscape-debarchive/common` by default), and they stay there after you publish.

With a filesystem publication target, the target system also stores the published repository, so plan for roughly double the repository disk space. With S3 or Swift publication targets, publishing uploads the packages from Debarchive's storage to the target, so the Debarchive machine needs local disk space only for the synced mirror.

Mirrors that preserve the upstream signing key aren't synced into Debarchive storage. When you publish, Debarchive downloads the packages from the upstream repository and writes them directly to the publication target. With an S3 or Swift target, this needs little local disk space on the Debarchive machine. With a filesystem target, the packages are written to the publication directory on the Debarchive machine, so plan for the full repository size there.
```
