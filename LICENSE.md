# ORBIT licensing

The [licensing decision](decisions/ORBIT-ADR-0002.md) approves this policy
for material under ORBIT's control. Use the file-specific notices and
path rules below to determine the applicable terms.

| Material | SPDX identifier | Terms |
| --- | --- | --- |
| ORBIT software, SDKs, adapters, test and validation scripts, build configuration and workflows | `Apache-2.0` | [Apache License 2.0](LICENSES/Apache-2.0.txt) |
| ORBIT specifications, JSON Schemas, registry and project metadata, Markdown documentation, and original figures and research results | `CC-BY-4.0` | [Creative Commons Attribution 4.0 International](LICENSES/CC-BY-4.0.txt) |
| ORBIT's original synthetic fixture data under `examples/`, including JSON, IFC and XML | `CC0-1.0` | [CC0 1.0 Universal](LICENSES/CC0-1.0.txt) |

Apply these rules in order.

1. **External or supplied reference material.** Upstream notices and
   permissions apply to external material. The supplied graphics and
   screenshots in [docs/figures/references](docs/figures/README.md) are
   review references with reuse terms unverified. This policy grants
   no license for those files. Preserve third-party notices and verify
   permission before redistribution or public release.
2. **Documentation.** Apply CC BY 4.0 to original Markdown, including
   documentation within software and example directories, to `llms.txt`,
   to the original ORBIT module diagram, and to original machine-readable
   specification, registry, research, citation and project metadata. For
   attribution, credit ORBIT and the identified authors where supplied,
   include the repository or version and license links, and indicate changes.
3. **Fixture data.** Apply CC0 only to original synthetic fixture data under
   `examples/`. Repository fixtures have no external datasets embedded.
4. **Software.** Apply Apache 2.0 to original software and its build
   configuration, dependency manifests, workflow files, tests and validator
   code. Dependencies retain their own licenses.

The license texts under `LICENSES/` are the published terms. Contributions
need provenance and permission compatible with the applicable terms.

The [official logo](docs/brand/README.md) is used with the project owner's
approval. Permission to use the logo as project branding is separate from
permissions for code, specifications and example data.
