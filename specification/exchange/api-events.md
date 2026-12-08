# Read API and revision notification draft

## Immutable revision retrieval

The [OpenAPI contract](openapi.json) specifies
`GET /twins/{twinKey}/revisions/{revision}`. A service maps its opaque
`twinKey` to an external twin URI and returns the exact selected revision.
A successful response carries `application/json`, the composed-twin version
marker and an `ETag`. An `If-None-Match` match returns HTTP 304 without a body.
Malformed requests and unavailable revisions use
[Problem Details](https://www.rfc-editor.org/rfc/rfc9457). The contract leaves
identity, service access policy and making revisions discoverable to the
operator. It defines no mutation endpoint. See [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html).

When an OpenAPI tool reads the local response schema, register the referenced
schema URNs from [the draft directory](../../schemas/0.2.0-draft.1) with its
resolver. The draft uses the same snapshot schema as local validation.

## Revision published event

The event uses the [CloudEvents 1.0 JSON envelope](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md).
Its type is `io.github.open-orbit.twin.revision.published`. `subject` is the
twin URI and `time` is publication time. The `data` contains the version,
revision token and URL at which the immutable snapshot can be retrieved.
Deduplicate by `(source, id)` and tolerate reordered notifications. A consumer
fetches the named revision when authorized and checks that the payload agrees
with the event. Receipt alone has no effect on a running project. Transport,
subscription, delivery guarantees, broker setup and authentication remain
outside this draft.

[Event schema](../../schemas/0.2.0-draft.1/revision-published.schema.json) ·
[Passing event](../../examples/revision-event/published.json) ·
[Invalid revision marker](../../examples/revision-event/invalid-revision.json)
