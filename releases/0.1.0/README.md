# ORBIT 0.1.0

This release publishes the accepted [Staging Exchange 0.1.0
profile](../../specification/profiles/staging-exchange/README.md). Exchange
records preserve source-scoped IDs and revisions, projected easting and
northing in metres, staging links and same-source finish-to-start precedence
with elapsed lag. The universal Core, working calendars, resources and
observations are outside the release's normative scope.

| Use | Artifact |
| --- | --- |
| Read the rules | [Accepted profile](../../specification/profiles/staging-exchange/README.md) |
| Validate a document shape | [JSON Schema](../../schemas/staging-exchange-0.1.0.schema.json) |
| Run conformance cases | [Fixture suite and expected diagnostics](../../conformance/staging-exchange-0.1.0.md) |
| Install a consumer | [ORBIT Validator 0.1.0](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0) |
| Audit the decision | [Accepted RFC](../../rfcs/0001-staging-exchange.md) |

## Release artifacts

Download `orbit-staging-conformance-0.1.0.zip` and `SHA256SUMS` from the
[GitHub release](https://github.com/open-orbit/orbit/releases/tag/v0.1.0).
The archive contains the profile, published schema, eight fixtures,
conformance instructions and licenses. GitHub's source archive includes the
full repository and the tooling referenced by those documents.

```sh
shasum -a 256 -c SHA256SUMS
unzip orbit-staging-conformance-0.1.0.zip
python -m pip install open_orbit_validator-0.1.0-py3-none-any.whl
orbit-validator inspect examples/staging-exchange/0.1.0/staging-area.json
```

Obtain the wheel from the validator release linked above. The machine-readable
[validator manifest](https://github.com/open-orbit/orbit-validator/blob/v0.1.0/validator.json)
records the bundled schema hash and fixture source.

## Verified scope

The repository [conformance suite](../../conformance/staging-exchange-0.1.0.md)
uses Python and JavaScript implementations. In the release check, the
separately installed validator accepted documents emitted by both the Python
and Node.js staging producers and returned equivalent parsed inspection output.
The fixture suite includes one accepted case and seven rejection cases.
Independent survey control and a stated tolerance are needed for positional
conformance. The demo checks use synthetic coordinates.
