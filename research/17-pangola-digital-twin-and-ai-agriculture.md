# Research Direction 17 — Pangola Digital Twin, Precision Agriculture and AI Research Infrastructure

- Version: 1.0.0 | Date: 2026-12-28
- Status: Architecture and validation plan. No deployed digital twin or predictive accuracy is claimed.

## Purpose
Design an interoperable decision-support system linking plot production, crop observations, harvest, quality, machinery, storage, logistics, processing, sales and environmental indicators. A digital twin is a versioned model of the production/value chain, not merely a dashboard. Every prediction must trace to data, assumptions, model version and validation.

## Questions
1. Which field and remote-sensing variables predict harvestable biomass and quality locally?
2. Can harvest timing use measured maturity, weather, moisture and buyer specifications?
3. Can supply, machinery, drying, storage and transport be coordinated to reduce loss and cost?
4. What accuracy and uncertainty are acceptable for each decision?
5. How can smallholders participate using phones and offline capture?
6. How are data rights, privacy, provenance and AI training governed across contributors?

## Architecture
A. Identity/spatial registry: stable pseudonymous farm, plot, crop-cycle, harvest-lot, storage-lot, machine, buyer and site IDs. Keep exact coordinates private by default.
B. Data acquisition: manual observations, calibrated scales/meters, lab reports, weather, soil tests, telemetry, imagery and transactions. Record timestamp, unit, method, device, calibration, quality flag and provenance.
C. Canonical data model: separate plot, crop cycle, treatment/input, observation, harvest, sample/lab result, inventory, storage, machine run, shipment, sale, energy and environmental events. Never merge fresh mass with DM or overwrite raw data.
D. Analytics/model registry: start with transparent baselines before complex ML. Store dataset version, features, code/model version, training date, validation geography/season, error, uncertainty and failure modes. Separate research models from production recommendations.
E. Applications/APIs: mobile-first Thai workflows, offline capture/sync, web dashboards, documented APIs/CSV, role-based access and consent/export/correction processes.

## Work packages
### DT-01 — Field data foundation
Pilot consented plots. Define protocols for crop height/cover, harvest mass, moisture/DM, quality, inputs and weather. Calibrate instruments and include duplicate observations.

### DT-02 — Biomass/quality estimation
Pair ground-truth harvest and imagery across seasons, farms and management. Split train/test by farm or season to avoid spatial leakage. Report MAE/RMSE, bias, calibration and prediction intervals against simple baselines.

### DT-03 — Harvest decision support
Build an explainable advisory prototype. Prospectively evaluate missed windows, quality, DM yield, labour and buyer acceptance. Keep recommendations advisory until validated.

### DT-04 — Supply-chain simulation
Model inventory, drying capacity, machine availability, routes, storage loss and demand. Validate against observed tonnes, lead time, energy and cost before investment use.

### DT-05 — Governance/interoperability
Publish schema, API versions, consent, license, retention, provenance and correction processes. Define attribution/value-sharing. Do not expose private contact details, customer records or exact private coordinates.

## Minimum data fields
Entity/event ID; timestamp/timezone; generalized location; variable/value/unit; method; device/calibration; replicate; uncertainty; quality flag; consent/license; source; schema version; model version.

## Validation gates
Baseline model; internal holdout by farm/season; external geography validation; prospective decision trial; operational release with human oversight, monitoring, rollback and incident reporting. Never claim accuracy without sample size, split method, geography, season, metrics and uncertainty. Monitor drift when cultivar, weather, sensors or management change.

## Security and inclusion
Use least privilege, encryption in transit/at rest, audit logs, backups, pseudonymous IDs and incident response. Support low connectivity and accessible interfaces. Contributors must understand public/private sharing and AI-training choices; public visibility is not blanket permission for commercial reuse.

## References to investigate
FAO WaPOR: https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor/en/
FAO e-agriculture: https://www.fao.org/e-agriculture/
OGC API standards: https://ogcapi.ogc.org/
W3C Data on the Web Best Practices: https://www.w3.org/TR/dwbp/
These are architecture references, not proof of a validated Pangola model.

Deliverables: canonical schema, offline field-capture specification, provenance pipeline, baseline model with reproducible validation, supply-chain simulation, API/governance policy. M0 architecture; M1 consented pilot; M2 validated baseline; M3 prospective field validation; M4 monitored deployment. Current status: M0.