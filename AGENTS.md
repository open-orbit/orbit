# Working on ORBIT

1. Read [repository-index.json](repository-index.json) for the starting paths
   and fixture expectations. Read the draft specification and linked decision
   records before changing a data model.
2. For a record-shape change, update its specification, JSON Schema and
   affected fixtures in the same change. Keep the specification and schema
   consistent. If they disagree, surface the discrepancy in review.
3. Register new or moved artifacts and fixtures in the index. Give each
   negative fixture one expected schema keyword.
4. Run `python tools/validate.py` from the repository root after following
   [the setup guide](VALIDATION.md). Report the outcome in the review.
5. Record architecture and licensing proposals under `decisions/` with their
   status. Maintainer approval is required to mark a decision accepted.

Write repository documentation in English and use relative links. Keep draft
examples synthetic and small. Read the indexed files relevant to your task
before searching the rest of the repository.
