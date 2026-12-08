# Portable digital twin package investigation

Status: experimental. The [example directory](../../examples/portable-package)
contains a manifest and a payload tree for one immutable snapshot. This is a
candidate transport for exchanging a twin and selected local representations.
It keeps the snapshot wire shape and version intact.

| Candidate | Scope considered |
| --- | --- |
| [BagIt 1.0](https://www.rfc-editor.org/rfc/rfc8493) | File inventories and checksum preservation in established packaging conventions |
| [RO-Crate 1.1](https://www.researchobject.org/ro-crate/specification/1.1/) | Linked metadata and packaging of research artifacts |
| ORBIT directory experiment | A small profile-specific manifest binding a twin revision, payload roles and representation references |

The experiment tests the minimum portable handover. A future profile may place
an ORBIT snapshot inside an existing packaging format if the selected transport
can retain identities, exact bytes, media types and authorization boundaries.
No archive format, file extension, compression, signature or storage protocol
is selected by this investigation.

## Experiment layout

```text
manifest.json
payload/
  twin.json
  control.gltf
```

Use [package.schema.json](../../schemas/0.2.0-draft.1/package.schema.json).
`twinId`, `revision` and `specificationVersion` must match the JSON document at
`twinPath`. Each `files` entry records a lower-case relative payload path,
media type, length in bytes and SHA-256 of the exact bytes. Unique optional
`resourceUri` values map representation URIs to included files. If the
snapshot gives a media type or digest for a mapped representation, it must
agree with the manifest. Unmapped external URIs stay external.

Check paths as regular files beneath `payload/` with no symlink components.
Verify lengths and digests before using payloads. Files absent from the
manifest are outside the package inventory. The directory check verifies
integrity and snapshot links. Authenticity, decryption, authorization,
archive unpacking and validation of external file formats have separate trust
and implementation requirements.

- [Passing manifest](../../examples/portable-package/manifest.json)
- [Manifest with a failing digest](../../examples/portable-package/wrong-digest.json)
