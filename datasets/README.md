# Dataset: Pangola Chat Research v1

## Purpose

This dataset converts selected information from the Pangola-Grass project conversation into structured, reusable research records. It is a **conversation-derived seed dataset**, not a peer-reviewed scientific dataset and not a substitute for field measurements.

## Files

- `pangola-chat-research-v1.csv`: compact records with evidence class, units, geography/time context, source URL and limitations.

## Evidence classes

- `published_research`: peer-reviewed research or official technical references.
- `extension_guidance`: agricultural extension recommendations; transfer to Thai tropical conditions requires local validation.
- `user_reported_business_data`: business details/prices reported in conversation; historical and not independently verified.
- `user_proposal`: a proposed concept or target, not an established fact.
- `illustrative_calculation`: arithmetic based on explicit assumptions; not measured performance.
- `research_question`: a question requiring field/lab testing.

## Important cautions

1. Fresh weight, dry matter (DM), and moisture content are different bases. Every mass record must specify basis.
2. Moisture is recorded on a wet basis unless explicitly stated otherwise.
3. Historical sale prices and shipping prices must be re-quoted before use.
4. Yield varies by cultivar/genotype, soil, fertility, irrigation, harvest interval, season and management.
5. A high fresh biomass yield is not a dry-matter yield.
6. Bio-oil is not finished petrol/diesel. Gasification produces syngas that requires cleaning/conditioning and synthesis.
7. A proposed device or process is not a validated design.
8. No personal contact details, private financial account details or personal meditation content are included in this public research dataset.

## Suggested contribution format

For new measurements, create one row per plot × harvest × treatment or one row per biomass lot. Include:
- unique record ID, date/time, site code, method, instrument and calibration;
- cultivar/genotype and management metadata;
- raw mass, moisture basis, DM calculation;
- replicate number and uncertainty;
- source/author and permission for public redistribution;
- quality-control notes and links to raw files.

Do not overwrite raw observations. Append new versioned records and document corrections.

## Source references

- Thai DLD pangola planting-rate experiment (2002–2005; published in DLD research proceedings): https://nutrition.dld.go.th/images/research/research2549/R4907.pdf
- Pangola forage review (2013): https://pmc.ncbi.nlm.nih.gov/articles/PMC3862857/
- Tropical Forages species profile: https://tropicalforages.info/text/entities/digitaria_eriantha.htm
- Virginia Tech hay moisture guide (reviewed 2025): https://spes.vt.edu/content/pubs_ext_vt_edu/en/442/442-106/442-106.html
- University of Minnesota hay storage guidance: https://extension.umn.edu/agriculture/crop-production/forages/preserving-value-dry-stored-hay
- KIT fast pyrolysis: https://www.elab.kit.edu/english/cclab-biomass-pyrolysis.php
- KIT bioliq: https://www.iai.kit.edu/english/4088_1152.php
- IEA Bioenergy gasification pathways: https://www.ieabioenergy.com/blog/publications/gasification-applications-in-existing-infrastructures-for-the-production-of-sustainable-value-added-products/
- FAO soil organic matter and crop residues: https://www.fao.org/4/a0100e/a0100e07.htm

Dataset version: 1.0.0
Created: 2026-12-28
