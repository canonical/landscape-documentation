```{note}
If your mirror doesn't preserve upstream signatures, syncing downloads the packages into Debarchive's own storage (under `/var/snap/landscape-debarchive/common` by default), and they stay there after you publish.

With a filesystem publication target, the target system also stores the published repository, so plan for roughly double the repository disk space. With S3 or Swift publication targets, publishing uploads the packages from Debarchive's storage to the target, so the Debarchive machine needs local disk space only for the synced mirror.
```
