# Working on ORBIT

ORBIT specifies interoperable digital twin information for the built environment.
The initial research focus is construction execution planning and production control.

## Find the source of truth

- Open [orbit.json](orbit.json) for indexed paths and maturity. Follow only the entries
  relevant to your task. [llms.txt](llms.txt) serves as a short reading list.
- Read [specification/](specification/README.md) and the owning schema before
  modifying an exchange shape. For the composed-twin draft, start with
  [RFC 0002](rfcs/0002-composed-twin.md) and [draft conformance](conformance/composed-twin-0.2.0-draft.1.md).
  Prose defines semantics. Schemas define machine
  checks. Surface contradictions in review.
- Read the [requirements](requirements/registry.json), [use cases](use-cases/registry.json)
  and applicable [decision records](decisions/README.md). Registry JSON owns its
  entries, including status and links. Use the [Phase 2 baseline](requirements/README.md)
  to trace an actor or competency question to acceptance cases and standards evidence.

## Make and verify a change

1. Work on a reviewable branch. Use English, lowercase kebab-case filenames for
   new ordinary files, and the documented uppercase IDs for registry records and ADRs.
2. Use JSON Schema Draft 2020-12 for bootstrap schemas. Keep schemas local,
   declare the dialect, link schemas and fixtures in the manifest, and use synthetic examples.
3. Change proposed specification prose, schemas, fixtures, and relevant trace links
   together. For changes to normative semantics, get approval through an RFC and
   record compatibility effects, migration guidance and the versioning decision.
   Identify breaking changes explicitly, including changes to experimental fixtures.
4. Preserve identifiers and review dependencies. Use the
   [ADR procedure](decisions/README.md) for architecture and
   [RFC procedure](rfcs/README.md) for substantial changes.
   Only recorded approval changes a decision to Accepted.
5. Verify research claims at primary sources. Record provenance and verification
   scope in the relevant registry or bibliography. For measured case evidence,
   use the [Phase 7 evaluation](research/phase-seven/README.md) and its pinned inputs.
   Never invent sources, identifiers,
   standards metadata, licenses or integration capabilities. Mark unknowns as unknown.
   Avoid duplicating instructions or copying proprietary material.
6. Follow [VALIDATION.md](VALIDATION.md), then run `python tools/check.py`.
   Add tests when changing validator behavior and a fixture for changed exchange rules.

Done means the checks pass, status and compatibility effects are explicit, paths and
trace links resolve, and the review states the evidence and unresolved questions.

## Working across repositories

Use the [agent guide](agent/README.md) for capability scopes or tool contracts.
Read [ecosystem.json](ecosystem.json) to identify the owning repository and
[specification/modules/index.json](specification/modules/index.json) to locate
a module manifest. Propose standards evidence changes in the
[ORBIT Registry](https://github.com/open-orbit/orbit-registry). Refresh the
pinned snapshot here when integrating a reviewed registry commit.
