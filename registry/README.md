# Registries

Repository contributors maintain [modules](modules.json) and
[standards and technologies](standards.json) as structured research artifacts.
The [manifest](../orbit.json) locates their schemas. The module registry is the
canonical source for candidate scope, priority, maturity and dependencies.

For standards candidates, `unverified` indicates a research lead, including
working names, provisional classification and suggested integrations.
`source-checked` indicates that primary links support identification and scope.
It does not establish current version, license, edition, or ORBIT support.
Unknown metadata is null. Multiple landscape labels can apply to one entry.

The [independent ORBIT Registry](https://github.com/open-orbit/orbit-registry)
owns the standards and technology evidence. ORBIT retains a
[pinned offline snapshot](snapshot.json) so standards IDs resolve without
network access. Publish evidence changes in the registry first and refresh
the four snapshot files and hashes from an immutable registry revision.
The module catalog remains canonical in this repository.
