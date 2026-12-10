```{note}
Mirrors that don't preserve upstream signatures need local disk space on the repository mirroring service machine. Syncing downloads the packages into the service's own storage (under `/var/snap/landscape-debarchive/common` by default), and they stay there after you publish. Plan for enough storage on that machine for the repository itself.

Mirrors that preserve the upstream signing key need far less. They aren't synced into the service's storage at all. Publishing downloads the packages from the upstream repository and writes them directly to the publication target, so local disk use stays small, nowhere near the repository size.

The publication target adds storage for the published repository on top of that. With a filesystem target, the target system needs additional disk space for the repository itself, for both mirror types. When the target is a directory on the repository mirroring service machine, that comes on top of the synced mirror, so plan for roughly double the repository disk space there for a mirror that doesn't preserve signatures. With S3 or Swift targets, the published repository consumes storage at the target, not on the repository mirroring service machine.
```
