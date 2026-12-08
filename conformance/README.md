# Conformance

Repository contributors maintain [the trace registry](traceability.json) from
requirements to current or planned conformance checks. Available checks
identify the supported profile and exact version. The Phase 2 planned rows
link proposed requirements to their [positive and negative acceptance cases](../requirements/registry.json).
A planned row is a test specification with no passing fixture claim.

The [Phase 5/6 reference check](reference-implementation.md) compares pinned SDKs, adapters and agent tools.
Use [VALIDATION.md](../VALIDATION.md) for repository checks. The
[composed-twin draft suite](composed-twin-0.2.0-draft.1.md) covers the proposed
Core, modules, package and revision notification. The suites track distinct
format markers and fixture sets.

The [staging-area pilot](../research/staging-area-results.md) provides experimental
evidence for ORBIT-TEST-0001 through ORBIT-TEST-0003. The formal checks remain
planned. Run the independent tool exercise with the
[pilot runner](../tools/staging-pilot/README.md).

The [Staging Exchange 0.1.0 suite](staging-exchange-0.1.0.md) covers structural
conformance. The historical draft still has a separate fixture set.
