```{note}
Mirrors that don't preserve upstream signatures require local disk space on the repository mirroring service machine. Syncing downloads the packages into the service's own storage (under `/var/snap/landscape-debarchive/common` by default), and the packages remain there after publication. The machine must have enough storage for the repository itself.

Mirrors that preserve the upstream signing key require much less. These mirrors aren't synced into the service's storage. Publishing downloads the packages from the upstream repository and writes them directly to the publication target, so local disk usage is small relative to the repository size.

The publication target requires additional storage for the published repository. With a filesystem target, the target system requires disk space for the repository itself, for both mirror types. If the target is a directory on the repository mirroring service machine, the published repository is stored alongside the synced mirror, so plan for roughly double the repository disk space for a mirror that doesn't preserve signatures. With S3 or Swift targets, the published repository consumes storage at the target rather than on the repository mirroring service machine.
```
