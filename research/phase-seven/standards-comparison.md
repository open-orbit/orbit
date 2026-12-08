# Comparison with standards and research baselines

The comparison uses primary sources and ties each conclusion to the kind of
evidence available. The registry continues to own the broader
[requirement-to-standard matrix](../coverage.json). Independently operated
implementations and deployment evidence are separate from document coverage.

| Baseline | Reusable capability | Evidence and boundary |
| --- | --- | --- |
| buildingSMART IFC 4.3.2.0 | Asset identifiers, local-to-map conversion, work processes, precedence, resource assignments and evidence references | The [controlled staging comparison](../exchange-comparison.md) preserved 8 of 8 measured groups in the IFC-native path. It preserved `WORKTIME` with a 60-minute lag. The five-domain ORBIT handover has no equivalent measured IFC-native run in this package. [Official IFC release](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/) |
| Native IFC and scheduling files with a crosswalk | Keep original model, schedule and calendar data while declaring the link between authoritative IDs | The controlled case preserved 8 of 8 groups, and source calendar closure evidence stayed in the native schedule. When the explicit crosswalk was withheld, the target staging activity was unresolved. [Comparison](../exchange-comparison.md) |
| Digital Twin Construction ontology and BIM2TWIN | Construction process and resource modeling, planned and actual states, observation ingestion, linked evidence | The ontology and the ConSLAM case provide an implemented research comparator. Use the published graph and ontology to design a common five-domain experiment. Comparable transfer and failure scoring remain unmeasured in this package. [DTC reference architecture](https://doi.org/10.1016/j.autcon.2025.106111) · [DTC ontology](https://dtc-ontology.cms.ed.tum.de/ontology/v2/) · [Case artifacts](https://github.com/jschlenger/DBTP) |
| OGC SensorThings API Sensing 1.1 | Observation time, results, features of interest and sensor metadata | The specification supplies reusable observation semantics. Construction work-package identity, correction linkage and an independent preservation run require a scenario-specific mapping. [OGC SensorThings API](https://docs.ogc.org/is/18-088/18-088.html) |
| OGC Urban Digital Twin Interoperability Pilot | Tested integration across geospatial modules for its urban scenarios | The engineering report addresses urban noise and georeferenced imagery. It provides integration techniques and a different evaluation domain. [OGC pilot report](https://docs.ogc.org/per/24-067r1.html) |
| ISO 23247-1:2021 | Manufacturing twin principles and requirements | The public scope supports architectural comparison. Applicability to temporary construction workspaces and multi-source scheduling remains a separate evaluation. [ISO publication record](https://www.iso.org/standard/75066.html) |
| ORBIT Staging Exchange 0.1.0 | Narrow structural contract for cross-source identities, positions and elapsed finish-to-start lag | The controlled case preserved 8 of 8 groups and its published tests specify the evaluated subset. Working-time lag is outside its domain. [Accepted scope](../../specification/profiles/staging-exchange/README.md) |
| ORBIT composed twin 0.2.0-draft.1 | Identity, spatial context, schedule, resources and observations in a reviewable snapshot | Each of the two SDK directions preserved 22 of 22 predefined groups in the synthetic beam case. Both implementations belong to the ORBIT reference effort. [Phase 7 results](results.json) |

The eight-group staging denominator is distinct from the 22-group composed-twin
denominator. The wider case has no existing baseline result under the same
oracle. Claims about the research gap and adoption remain bounded by the
[assessment](../gap-review/README.md) and its [validation plan](../gap-review/validation-plan.md).
