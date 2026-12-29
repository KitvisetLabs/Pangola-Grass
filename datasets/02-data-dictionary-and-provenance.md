# Pangola Dataset v2 — Data Dictionary and Provenance Rules

## Files
- `pangola-knowledge-v2.csv`: consolidated project knowledge records. Includes research findings, historical user-reported business data, source-manual figures, calculations, scenarios, proposals and open questions.
- `field-observation-template.csv`: blank template for new field measurements. It is not an observation dataset.
- `pangola-chat-research-v1.csv`: retained legacy seed dataset; do not delete or silently rewrite it.

## Dataset v2 schema

| Field | Meaning |
|---|---|
| record_id | Stable unique identifier |
| topic | Broad domain: agronomy, feed_science, animal_nutrition, business, hay, logistics, biomass, biogas, biomaterials, environment, finance, network, marketplace, digital_twin, bioeconomy, research |
| subtopic | More specific category |
| claim_or_measure | Machine-readable claim/metric name |
| value | Value or qualitative description |
| unit | Explicit unit; use qualitative/multistage when not numeric |
| geography | Region, study setting or scenario scope |
| period | Study period, reported date or status |
| evidence_class | Provenance/evidence category |
| source_type | Conversation, peer-reviewed paper, official research, extension, source manual, calculation, proposal |
| source_url | Public source where available; blank if none |
| method_or_assumption | How the value was obtained or what was assumed |
| limitations | Known caveats and conditions |
| validation_status | Source identified, field validation required, quote required, illustrative only, etc. |

## Evidence class vocabulary
- `published_research`: published scientific/technical result.
- `official_guidance`: official or recognized extension guidance.
- `source_manual`: claim transcribed from the project source guide; not automatically validated.
- `user_reported`: project-owner reported business or operational information.
- `field_observation`: measured data with method and metadata.
- `calculated`: reproducible arithmetic with explicit inputs.
- `scenario`: hypothetical case for sensitivity analysis.
- `proposal`: idea, design or intended business model.
- `research_question`: unresolved question requiring evidence.
- `external_market_quote`: dated third-party quotation.

**Legacy class mapping (2026-12-29):** PG2-013 retains raw `user_proposal` as an owner-attributed historical estimate. Normalize to `proposal` only in derived reports; do not rewrite the source row or treat it as a measurement. See the [audit](../research/operations/PG-TASK-001_DM_EVIDENCE_AUDIT_2026-12-29.md). New records should use the documented vocabulary.

## Unit and measurement rules
1. Fresh mass and dry matter are separate measures.
2. Moisture must state wet-basis or dry-basis.
3. Nutrient percentages should state the analytical basis, normally % DM.
4. Specify rai/hectare conversion when converting area units (1 ha = 6.25 rai).
5. Specify whether costs include labor, transport, losses, depreciation, finance and overhead.
6. Hay prices require bale mass, moisture, grade and delivery terms before per-kg comparisons.
7. Every field record should include method, instrument, calibration, replicate and uncertainty where possible.

## Provenance and versioning
- Never overwrite raw observations.
- Corrections create a new record with a supersedes/correction note in the limitations or an accompanying change log.
- Keep source URLs, publication years and access dates.
- A URL alone does not prove that a claim is supported; record the exact source section/table/page in future enriched records.
- Do not combine incompatible trials into one average without a justified meta-analysis.
- Preserve both conflicting claims and document why they differ.

## Privacy and consent
Use farm codes and pseudonymous contributor IDs. Public records must not include private phone numbers, personal names, exact home/farm coordinates, customer order records, bank details or other identifying information without explicit permission and a valid reason. Location precision should be minimized.

## Recommended future extensions
For rigorous field research, create separate normalized tables for:
- farm and plot metadata;
- treatments and inputs;
- harvest measurements;
- laboratory analyses;
- sales transactions;
- transport and storage lots;
- machine operations and energy;
- finance and cost ledger.

Keep raw observations separate from calculated metrics and derived summaries.


## Silage and pellet process records
The dedicated [silage-pellet-observation-template.csv](silage-pellet-observation-template.csv) captures batch-level process data. Key fields include input DM/moisture, chop size, additive and co-ingredient details, silo type, compaction/sealing, fermentation duration, pH and fermentation acids, ammonia-N, DM recovery, aerobic stability, feedstock grinding, conditioner and die settings, pellet moisture, PDI, fines, energy use, laboratory IDs and consent/provenance.

Silage and feed-pellet observations must be kept separate from fuel-pellet data and from hay moisture records. Each process batch/treatment/replicate receives a unique record ID. Do not infer missing process parameters. Add laboratory methods, instrument calibration, uncertainty and source files where available.

**Filename correction:** the consolidated dataset is `pangola-knowledge-v2.csv`; the legacy file is `pangola-chat-research-v1.csv`. The v1 file is retained for history.


## Research Directions 14–18 records
Dataset v2 records PG2-083–PG2-087 index the five new research frameworks. Their evidence_class is proposal and source_type is research_document. These rows describe planned work packages and validation boundaries; they are not experimental measurements. Keep future animal feeding, BMP, materials testing, AI model evaluation and commercial validation data in method-specific records with raw data retained separately.
