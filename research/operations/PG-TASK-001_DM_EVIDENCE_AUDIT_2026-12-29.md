# PG-TASK-001 — Evidence and dry-matter unit audit

Date: 2026-12-29 | Task PG-TASK-001/M0, linked PG-TASK-002 and PG-TASK-016 | **Evidence: software validation and calculated scenarios only.** Source snapshot: [main db89739c7f9be1e1f6b2e1ecfb4ff7fed511f532](https://github.com/KitvisetLabs/Pangola-Grass/commit/db89739c7f9be1e1f6b2e1ecfb4ff7fed511f532); [task registry](RESEARCH_TASK_REGISTRY.csv), [Pangola v2 data dictionary](../../datasets/02-data-dictionary-and-provenance.md).

## Research question and actual result

Can the current knowledge register support an auditable dry-matter calculation without confusing fresh harvest mass, assumed moisture, area and time basis? The raw CSV has **87 rows and 87 unique source IDs**; its field template has **52 columns and zero measurements**. One legacy label (PG2-013 `user_proposal`) was missing from the documented class list. Preserve that original class; normalize only for reporting to `proposal` with owner attribution. No current farm observation inferred.

The [audit script](../../scripts/pangola_dm_audit.py) extracted those counts from the actual committed inputs and verified expected fields, source units, evidence classes and unique IDs. It also passed three valid arithmetic cases and rejected six invalid mass/moisture/area inputs including NaN/Infinity. The [derived record, including source hashes](../../datasets/derived/pg-task-001-dm-audit-2026-12-29.json) records the results. No external farm data copied.

## Explicit calculations and point-of-use provenance

Formula: DM kg = fresh kg × (1 − wet-basis moisture % / 100); DM kg/rai = DM kg × 1600 / area m². Area conversion 1 ha = 6.25 rai is documented in the [repository data dictionary](../../datasets/02-data-dictionary-and-provenance.md). The project uses this as an accounting convention, not a measured yield.

| Result | Inputs and original evidence | Interpretation |
|---|---|---|
| 500–875 kg DM/rai/cut | PG2-016 source-manual fresh-mass range 2,000–3,500 kg/rai/cut; PG2-020 illustrative 75% wet-basis moisture. [Pinned register](https://github.com/KitvisetLabs/Pangola-Grass/blob/db89739c7f9be1e1f6b2e1ecfb4ff7fed511f532/datasets/pangola-knowledge-v2.csv) (KitvisetLabs, 2026-12-28). | Scenario only. Moisture not measured; original manual conditions need verification. |
| 6,000 kg DM/rai/year | PG2-013 owner-attributed 24,000 kg fresh/rai/year estimate; same PG2-020 assumed moisture. [Pinned register](https://github.com/KitvisetLabs/Pangola-Grass/blob/db89739c7f9be1e1f6b2e1ecfb4ff7fed511f532/datasets/pangola-knowledge-v2.csv) (KitvisetLabs, 2026-12-28). | Owner proposal converted to a scenario, not a forecast or observed value. |
| 1,600–3,200 kg DM/rai; source time basis unchanged | PG2-004 technical profile range 10–20 t DM/ha, originally sourced to [Tropical Forages Digitaria eriantha profile](https://tropicalforages.info/text/entities/digitaria_eriantha.htm) (Tropical Forages project; register records access 2026-12-28). Unit conversion only; no additional period inferred. | Do not compare directly with per-cut or annual scenarios without original period, site and conditions; source rights not independently verified. |

The existing [agronomy synthesis](../02-agronomy-and-feed-science.md) also records a site-specific DLD planting-rate trial versus the source-manual rates. These proposed estimates do not validate that comparison. Source: Thailand Department of Livestock Development, trial report published 2006, [direct report](https://nutrition.dld.go.th/images/research/research2549/R4907.pdf), register PG2-001; external publication rights not established and no full text copied. No yield from that report is reclassified as local evidence.

## Reproduction and scope

```sh
python scripts/pangola_dm_audit.py
```

The proposed script and actual CSV contents were exercised in memory on CPython 3.12.16 in a read-only environment. Expected audit: 87 unique rows; legacy alias only PG2-013; 52 template columns/0 measurements, scenario outputs above; tests 3 positive/6 negative. The script uses Python Software Foundation/CPython contributors' standard library [Decimal](https://docs.python.org/3.12/library/decimal.html) and [CSV](https://docs.python.org/3.12/library/csv.html) (Python 3.12 API; [PSF license](https://docs.python.org/3.12/license.html); accessed 2026-12-29). No external code was copied; new script/report are project-original, Apache-2.0 subject to repository rights boundaries.

## Handoff and falsifier

- Status PG-TASK-001 remains M0: audit and calculation tests complete; field protocol and measurements not complete.
- Next: use [field template](../../datasets/field-observation-template.csv) and [evidence standard](EVIDENCE_VALIDATION_STANDARD.md) to preregister matched plot sampling with field team; record actual fresh mass, representative wet-basis moisture, positive plot area, season and replicates, instrument/calibration, uncertainty, measurement method, coded farm/plot IDs and consent. Don’t publish identifying data or undertake field work without consent/authorization.
- Falsifier: independently measured dry matter differs from scenario after comparable units, period and uncertainty; report rather than overwrite the original estimates. Compare separately priced production/conservation/delivery cost per kg DM under PG-TASK-016 only once verified data exists.
- Limitations: no field experiment, lab assay, current price, safety certification, site-specific crop yield, or market forecast. Derived JSON is data-quality/calc evidence, not raw measurements. Repository provenance and third-party rights audit remain incomplete.
