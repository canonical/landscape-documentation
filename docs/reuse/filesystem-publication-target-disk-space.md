```{note}
If you use a filesystem publication target for a mirror that doesn't preserve upstream signatures, the target system must have enough storage available for both the synced mirror and the published repository. Plan for roughly double the repository disk space. With S3 or Swift publication targets, the published repository consumes storage at the target instead, so the Debarchive machine needs local disk space only for the synced mirror.
```
