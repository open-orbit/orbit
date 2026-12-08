# Research and validation methodology

Potential gaps include cross-domain identity, location-aware production constraints,
provenance across planned and observed states, and portable exchanges between tools.
Evaluate each gap independently against related work and working implementations.

1. Derive scenarios, inputs, outputs and acceptance criteria from the
   [use cases](../use-cases/registry.json) and [requirements](../requirements/registry.json).
2. Define inclusion criteria and document search queries, dates, primary sources,
   versions and access limitations. Compare formally published standards, proposals,
   research artifacts and implementations as distinct kinds of evidence.
3. Build a standards coverage matrix keyed by requirement and standards ID.
   Use direct, partial, mapping required, absent in reviewed scope or unknown as
   outcomes. Cite the relevant evidence and document reviewer disagreements.
4. Test independent exports and imports with synthetic, openly reusable scenarios.
   Measure identity preservation, spatial accuracy within stated tolerances,
   dependency preservation, state traceability, effort and reproducibility.
5. Publish data provenance, tooling versions, failure cases and threats to validity.
   Pair machine checks with domain expert review of consequential outputs.

Candidate questions include which requirements are already met, which mappings
lose semantics, how coverage changes across regions, and whether interoperable
data improves reproducibility or planning quality over a documented baseline.

The [pilot matrix](coverage.json) uses one row per requirement and standards
entry. `partial` means the evidence supports a subset of the requirement.
`mapping-required` means a candidate mechanism exists and the exchange
still needs a crosswalk. `direct` is reserved for reviewed scope that covers
the requirement. Each assessed row cites sources and names the remaining
verification. These are document-level findings before implementation tests.
