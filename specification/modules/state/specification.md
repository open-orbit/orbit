# State module draft

Version `0.2.0-draft.1`. Dependency: Core. A `state-assertion` applies a property
URI and scalar value to an identified subject. `planned` expresses intent,
`observed` quotes evidence, `inferred` names a derived claim and `actual`
asserts a real-world state at `effectiveAt`. Observed, inferred and actual
assertions cite evidence. `recordedAt` is when the assertion became available.
The source and derivation are retained independently from that timestamp.

A correction preserves the subject, property and assertion kind. It refers to
the previous record using `supersedes` and has a later `recordedAt`. At a
reporting cutoff, an assertion must be effective at or before the cutoff and
available by that time. Separate planned from actual results. Use an explicit
correction chain to replace prior evidence visible at the cutoff. Report
unresolved competing claims or insufficient evidence when the records cannot
establish one answer. No automatic best-source or conflict-resolution rule is
part of the draft checker.

[State schema](../../../schemas/0.2.0-draft.1/state.schema.json) ·
[Combined example](../../../examples/composed-twin/staging-site.json)
