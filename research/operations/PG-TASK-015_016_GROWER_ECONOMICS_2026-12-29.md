# PG-TASK-015/016 — ต้นทุนและจุดตัดสินใจสำหรับผู้ปลูกเองขายเอง

2026-12-29 | **Status:** M0 documentary source arithmetic and reproducible synthetic model; no current market observation, farm measurement, trial or financial recommendation.  
Baseline [894997c8ec81325978d6298a3b950e36d3419a47](https://github.com/KitvisetLabs/Pangola-Grass/tree/894997c8ec81325978d6298a3b950e36d3419a47); original owner manual [LM-026 JSONL at pinned Love Money dataset commit 6a58b3f03d14ec6a11d19d1a5a5c752a460698ad](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl), blob `186fc95f57805cb2c15b1e930f25213f50f8e5aa`. The source is a previously published owner-provided corpus. Source records remain unchanged, with no personal details copied; rights/provenance review ongoing. New code, input and output records are project-original research artifacts under repository rights boundaries.

## 1. ตรวจสมมติฐานต้นฉบับก่อนตัดสินใจ

This increment addresses [PG-SCOPE-R01](OWNER_INTENT_SCOPE_HANDOFF_2026-12-29.md) and preserves the purpose of growers learning, planting and selling for themselves, exchanging value without depending on giveaways, and advancing to paid cooperative services and industrial networks when evidence supports each step.

| Historical source evidence | Reproducible arithmetic; not present market facts |
|---|---|
| LM-026 [p.3](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L3) reports paddy threshold 57 THB/kg; [pp.11,13,15](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L11-L15) report 92 under listed comparisons. | No p.3 alternative derivation was found in the cited comparison. Deliberately do **not** choose 57 or 92 as correct. If (and only if) hypothetical paddy yield 700 kg/rai/year and grass estimate 24,000 kg fresh/rai/year are reused, 57 × 700 = 39,900 THB/rai; implied gross-equivalent grass price 1.66 THB/kg. This reverse calculation illustrates an assumption needed to reconcile figures, not a recovered owner assumption. |
| [p.13](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L13) states 24,000 kg fresh/rai/year × 2.70 THB/kg; paddy 700 kg/rai/year. | 64,800 THB/rai/year gross; quotient 92.57 THB/kg. Gross-value comparison **does not** establish net profit or local yield. |
| [p.14](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L14): cassava 5,000 kg/rai/year, cane 10,000 kg/rai/year. | 64,800 / 5,000 = 12.96 THB/kg cassava (source reports 12); cane 6.48 THB/kg or 6,480 THB/t. Preserve reported values and arithmetic separately. |
| [pp.12–13](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L12-L13) use assumed cattle weight gain, 20,000 THB after stated other costs, 7,300 kg fresh annual intake. | 20,000/7,300 = 2.74 THB/kg, source uses approximate 2.70. Neither establishes a universal feed cost floor; diet, animal class, intake DM, quality, health and full costs must be measured/reviewed. |
| [p.11](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L11) lists thresholds at assumed cattle prices 100, 80 and 50 THB/kg. | Threshold scaling is a proposed sensitivity of a historical source. Do not assume all cattle costs, feed use, gains or Pangola prices change proportionally. The new model requires explicit independent inputs. |

Rights: source-linked numerical claims are attributed summaries for research; they are not independently confirmed market or experimental data. [Direction 03](../03-business-and-unit-economics.md) already distinguishes full delivered cost; [Direction 02](../02-agronomy-and-feed-science.md) distinguishes fresh mass vs DM and differing agronomic settings. [PG-TASK-001 evidence audit](PG-TASK-001_DM_EVIDENCE_AUDIT_2026-12-29.md) found no local field observations in the template. No market prices were fetched in this run, no business contacted.

## 2. เครื่องช่วยตัดสินใจแบบปรับตัวแปรได้ (synthetic only)

[Input scenarios](../../datasets/derived/pg-task-016-economic-scenarios-v1.json) label historical source values separately from arbitrary illustrative inputs. [Output snapshot](../../datasets/derived/pg-task-016-economic-results-v1.json) records actual arithmetic. Run:

```sh
python scripts/pangola_economic_model.py
python -m unittest discover -s scripts -p 'test_pangola_economic_model.py' -v
```

Method (all inputs annual per rai; money THB; wet-basis moisture fractions):
- Fresh harvest DM = fresh kg × (1 − moisture).
- Fresh route saleable product = fresh harvest × saleable fraction; saleable DM = original DM × saleable fraction.
- Dry route saleable DM = original DM × DM retention × saleable fraction; saleable product = saleable DM/(1 − measured or explicitly assumed final moisture). Higher dried price per kg is not enough to show an increased return when weight decreases, processing energy, losses and delivery costs increase.
- Modeled annual costs = explicit annual fixed + harvested-fresh variable × harvest + sold-product delivery × sold product + processing. Positive fixed/variable/delivery/processing inputs are teaching choices. In real work include land opportunity cost, own labor, inputs, utilities, repairs, equipment depreciation, storage, reject/return losses, financing, taxes, administrative costs, buyer payment delays and other actual obligations; model only counts the listed cost buckets. Price, cost, moisture and mass must use comparable units; no assumption is an observed measurement.
- Modeled margin = gross minus those cost buckets only, before any unlisted financing/tax. Cost per kg **sold DM**, product break-even price and an alternative crop threshold on the same modeled annual-cost boundary are reported; alternate net-equality price = (Pangola modeled margin + alternative annual cost) / alternative saleable kg. It is an equality under entered assumptions, not a recommended sale price. A negative mathematical threshold indicates the other modeled crop can meet that margin even with zero revenue under these assumptions, not that anyone should sell below zero.

The fixture includes four arbitrary fresh/dry and downside examples; **not estimates of any actual farm, yield, price, future return or investment recommendation**:

| Scenario | Saleable product kg/rai/year | DM sold kg | Gross THB | Cost THB | Modeled margin THB | Cost THB/kg DM | Product break-even THB/kg |
|---|---:|---:|---:|---:|---:|---:|---:|
| PG-SYN-FRESH-BASE | 7200.00 | 1800.00 | 18000.00 | 14280.00 | 3720.00 | 7.93 | 1.98 |
| PG-SYN-FRESH-DOWNSIDE | 5400.00 | 1350.00 | 10800.00 | 12860.00 | -2060.00 | 9.53 | 2.38 |
| PG-SYN-DRY-BASE | 1905.88 | 1620.00 | 15247.06 | 15543.53 | -296.47 | 9.59 | 8.16 |
| PG-SYN-DRY-DOWNSIDE | 1270.59 | 1080.00 | 7623.53 | 14316.47 | -6692.94 | 13.26 | 11.27 |

Actual local results: on CPython 3.12.16, executed exact proposed code/test contents and fixture from stdin (read-only local environment, imports/file-input adapted to in-memory), 7/7 tests passed, including positive scenarios, historical source preservation, gross/net comparison, invalid-input rejection and missing input fail-closed. File-based CI verifies the repository entrypoints. Input bounded canonical decimal strings (up to 6 decimal places, research safety bounds 1e9), synthetic evidence class, no inference of missing fields. Standard library Decimal [Python 3.12 documentation](https://docs.python.org/3.12/library/decimal.html) referenced 2026-12-29; no external source code copied.

## 3. แนวทางผู้เริ่มปลูกเองขายเอง — decision aid, not a field prescription

Use [Direction 09 levels 0–2](../09-inclusive-grower-to-industrial-wealth-pathway.md) and [agronomy synthesis](../02-agronomy-and-feed-science.md). Start with affordable manageable plot and verified buyer use-case, not debt-funded equipment on speculative yields:

1. **เลือกตลาดก่อนลงทุน:** decide whether planting for own feed, selling rooted planting material/cuttings to growers, local fresh, or processing. Record actual buyer grade, quantity, delivery window, payment/rejection terms and comparable price unit. Use the [blank market evidence template](../../datasets/market-evidence-template-v1.csv); distinguish public price listing, written quote, actual observed sale, binding order and consent. No contact initiated by this research.
2. **วางแผนแปลงเล็ก:** record plot area, cultivar/source, soil, reliable irrigation/drainage, season, labor, planting material and paid services. Manual [p.10](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L10) proposed 400–500 kg cuttings/rai; Direction 02 reports a DLD trial comparison 150–500 kg/rai in lowland Sukhothai, not general recommendation (source [DLD 2006 report](https://nutrition.dld.go.th/images/research/research2549/R4907.pdf), already cited in repository; full source not independently re-reviewed in this increment). Choose appropriate replicated local protocol and qualified advisory review rather than a fixed universal planting allowance.
3. **เก็บข้อมูลจริง:** planting date, actual purchased planting material, input/paid labor expenses, survival, cover/weed conditions, weather, water, cuts, fresh kg, representative wet-basis moisture and DM, losses, buyer grades and quality. Use [field observation template](../../datasets/field-observation-template.csv); no fabricated rows. Trial/safety/consent and site-specific soil/water prerequisites.
4. **ขาย/บริการด้วยผลตอบแทนที่เป็นธรรม:** compare own use, planting-material sales and fresh sales with actual full delivered cost and customer value. Pay transparent service charges or contract mutually beneficial partnerships, do not make the business dependent on free resources. Confirm stock and terms only from actual dated evidence; track repeat purchases and collection/delivery losses.
5. **ตัดสินใจหลังมีตัวเลขจริง:** use calculator concept with explicitly validated inputs when sufficient data exists (current script accepts synthetic examples only, so future measured adapter needs provenance/evidence validation). Test downside low yield/prices, high freight, delayed buyer payment and interest before expansion. Maintain distinct margins and cash available for consumption/debt; do not equate loan proceeds with profits.
6. **ขยายตามหลักฐาน:** smallholder → paid collection/machinery/drying → storage → modular regional processing → wider markets. Explore higher-value sectors, not compulsory large borrowings; animal feeding trials, food, energy, machinery and industrial claims require qualified safety, testing and compliance independently. No guaranteed return.

## 4. Handoff

PG-TASK-015: blank evidence register and practical buyer/specification checklist prepared; **zero current market observations**, no outreach. Next qualified contributor may research directly verifiable public prices/specs with dates; external contacts only with authorization, consent where needed. PG-TASK-016: historical arithmetic and synthetic cost/DM sensitivity tests complete; **no observed enterprise economics**. Next source review reconcile original 57 vs 92 context, extend model to separately include planting-material yield/rate, inventory, finance/tax and actual cost fields plus validated measured adapter, then PG-TASK-002/005/015 data collection and explicit local/time comparability. PG-TASK-001 remains a required agronomic evidence prerequisite. Preserve raw source, report contradictions, update task/indices/log only on actual verified result.

See [all-direction round grid](RESEARCH_ROUND_2026-12-29_EVIDENCE_GRID.md) for explicit progress and blockers across all 18 directions. This increment remains M0 and does not establish a market opportunity, profitability, crop performance or validated industrial process.

[Next milestone and edition-specific correction](PG_LM026_EDITION_MARKET_HANDOFF_2026-12-29.md): one de-identified eligible already-occurring inquiry/quote/sale, no new market observation, contact or current price.

[Synthetic intake gate](PG_MARKET_EVIDENCE_INTAKE_FIXTURE_2026-12-29.md) seven tests distinguish inquiry from quote/sale, template unchanged; no actual data.
