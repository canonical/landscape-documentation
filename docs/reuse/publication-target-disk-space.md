Mirrors that don't preserve upstream signatures need enough local disk space for a full copy of the mirrored packages. The packages stay on the machine that runs the repository mirroring service (Debarchive), even after you publish to S3 or Swift.

Mirrors that preserve upstream signatures need much less local disk space. During publication, the service downloads packages from the upstream repository and writes them directly to the publication target.

In both cases, the publication target also needs enough space for the published repository. With a filesystem target, the published repository uses disk space on the target system. If the target is a directory on the machine that runs the mirroring service, the published repository is stored alongside the synced mirror, so plan for roughly double the repository disk space for a mirror that doesn't preserve upstream signatures. With S3 or Swift targets, the published repository uses space in the object store.
