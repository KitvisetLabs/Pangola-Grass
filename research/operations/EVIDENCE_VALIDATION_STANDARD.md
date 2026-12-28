# Evidence Validation and Reproducibility Standard

Version 1.0.0 | Created 2026-12-28 | Proposed repository-wide standard

## 1. Evidence classes are not quality scores

Retain existing dataset classes. A peer-reviewed paper may have limited local applicability; a careful field observation may be useful but narrow. Record evidence class separately from relevance, method quality and uncertainty.

## 2. Minimum source record

Record stable URL/DOI/accession; title; author or organization; publication and access dates; source type/version; geography, species/cultivar and experimental conditions; relevant page/table/figure; rights and reuse constraints; claims supported and claims not supported.

Prefer primary research, official datasets, standards and technical manuals. Use reviews for discovery but trace material claims to primary studies where feasible. Search snippets are not evidence.

## 3. Measurement metadata

Every observation should identify stable sample/plot/batch/replicate IDs; date/time; generalized location code; operator role; protocol version and deviations; instrument and calibration; sample handling; units and basis (fresh matter, DM, as-fed); replicates, missing values and exclusions; uncertainty and detection limits; consent, permits and safety controls. Never infer missing metadata; mark unknown or not recorded.

## 4. Domain-specific controls

### Forage and animal nutrition
State moisture and DM basis. Distinguish crude protein from true protein and report analytical method where known. Record NDF/ADF methods, digestibility method and maturity. Ration calculations require animal class, intake assumptions and ingredient analyses. Do not recommend feeding rates from one unrepresentative sample. Animal trials require ethics and veterinary oversight.

### Drying, hay and silage
Record initial/final mass, moisture method, ambient conditions, time, energy and losses. Distinguish wet-basis from dry-basis moisture. Silage records should include packing, sealing, pH, fermentation acids, DM recovery, spoilage and aerobic stability. Generic moisture targets are not universal safety guarantees.

### Bioenergy and materials
Use blanks, controls and replicates for BMP and conversion trials. Report TS/VS, inoculum, loading, temperature, duration, gas correction and gas composition. Material extraction requires mass balance, chemical inventory, effluent characterization and hazard review. Cellulose, biochar, graphene and finished fuels are distinct products.

### Machinery and engineering
Distinguish concept, CAD, fabricated prototype, tested prototype and certified equipment. Record dimensions, materials, guards, emergency stops, operating envelope, calibration, throughput, energy, failure modes and maintenance. Do not claim compliance without competent assessment.

### Markets and economics
Quotes need date, currency, unit, grade, moisture, quantity, delivery terms, tax and validity. Separate observed prices from asking prices and scenario assumptions. Compare costs on consistent functional units, especially delivered THB/kg DM. Show sensitivity and downside cases.

## 5. Reproducibility checklist

Reviewers must be able to locate raw sources; understand sampling and methods; recalculate values; confirm unit conversions; identify exclusions and uncertainty; rerun code or procedure; trace conclusions to evidence; and see limitations and contradictory evidence.

## 6. Independent review

Use a reviewer who did not produce the result for material claims. High-risk animal, feed, chemical, machinery, energy or investment conclusions require qualified domain review. Record reviewer role, date, scope and unresolved comments.

## 7. Corrections and versioning

Never silently erase a published error. Add a correction note, preserve prior dataset versions where practical, identify affected claims and explain the correction. Mark superseded records rather than deleting the audit trail.

## 8. Acceptance states

- unreviewed: submitted but not checked.
- source_checked: source identity and citation checked.
- method_reviewed: method and applicability reviewed.
- reproduced: independent calculation or rerun succeeded.
- field_or_lab_validated: protocol-based empirical validation completed.
- qualified_review: appropriate expert reviewed within stated scope.

These states are not interchangeable. Repository read-back is a content-integrity check, not scientific validation.