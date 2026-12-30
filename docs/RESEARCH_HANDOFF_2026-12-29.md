# Research continuity handoff — 2026-12-29

- Scope: Pangola-Grass; maintenance task CI-APACHE-20261229; repository operations.
- Status: documentation and deterministic CI guard repair, not scientific/engineering validation; next research task open.
- Input: [prior canonical main](https://github.com/KitvisetLabs/Pangola-Grass/commit/a202897095d85b10e10dc399f50e51a1f59365b4), existing [Apache-2.0 adoption](https://github.com/KitvisetLabs/Pangola-Grass/commit/6c30182f9f0ec33b54b7cbe1797efb2266a45cdb), [prior MITNC-1.1](https://github.com/KitvisetLabs/Pangola-Grass/commit/591beb28ffdff5509f08198e3574d062a4b39af6); no private source or paid action. Root LICENSE unchanged.
- Changed: `scripts/open_source_guard.py`, `.github/workflows/open-source-records.yml`, `LICENSE-MIGRATION-PROPOSAL.md`, `OPEN_SOURCE_PRINCIPLES.md`, `NOTICE`, `docs/OPEN_SOURCE_PROTECTION_SYSTEM.md`, README pointer and this handoff. The provenance and third-party inventory remain templates, not audited.
- Baseline: obsolete guard required MITNC-1.1 in the root LICENSE, despite Apache adoption. Corrected current/historical distinctions, project NOTICE heading, workflow reference and record checks; preserve historical links and existing grants.
- Reproduce: from repository root, run `python scripts/open_source_guard.py --self-test`; expected positive baseline plus deliberate missing-record/marker, tampered-license and wrong-NOTICE tests. Review GitHub Actions for this particular commit. The guard is only a documentation-integrity gate; passing does not certify ownership, legal compliance, or full provenance. Historical records are linked by SHA; this handoff's own main SHA is obtained with `git log -1 --format=%H -- docs/RESEARCH_HANDOFF_2026-12-29.md`.
- Open blocker: complete component/source inventory and rights review before any release claims; preserve unknown values and third-party terms.

## Next independent research task (PG-TASK-001, M0)
- Start at [task registry](../research/operations/RESEARCH_TASK_REGISTRY.csv), [agronomy evidence](../research/02-agronomy-and-feed-science.md), [evidence standard](../research/operations/EVIDENCE_VALIDATION_STANDARD.md), [field template](../datasets/field-observation-template.csv) and [dictionary](../datasets/02-data-dictionary-and-provenance.md).
- Hypothesis: establishment practices may change time to crop cover and dry-matter yield under local conditions; preserve null results. The repo's source comparison reports variable planting-rate results, not a universal optimum.
- Next action: design a matched, replicated plot sampling protocol with cultivars, plot area, soil and weather, planting method, harvest date, fresh mass and representative moisture samples. Test row validation and unit conversion using explicitly synthetic data only until approved/consented measurements exist: dry-matter mass = fresh mass × (1 − moisture percent wet basis / 100), DM kg/rai = DM mass kg × 1600 / plot area m². The example is calculation specification, not measured biomass.
- Deliverable: versioned protocol and template validation; then an approved field team's calibrated weights, replicate data, uncertainty, source IDs, methods and consent/publication fields, leading to PG-TASK-002 and PG-TASK-016. No field trial or crop performance measurement happened here.
- Blockers: farm consent, plot availability, actual calibrated scales, lab/moisture methods and safety/permission for any field work. Do not invent private farm locations or values.

## Continuation instructions
A new contributor/AI agent should fetch current main, read README and linked canonical entrypoints, inspect CI and prior work, choose the bounded next task, record the actual method and result with provenance and limits, then publish a small traceable commit with explicit next action. Do not treat unexecuted protocols, synthetic examples or passing policy CI as empirical findings.

## Research scope correction — later re-audit 2026-12-29
Read [PG-SCOPE-R01](../research/operations/OWNER_INTENT_SCOPE_HANDOFF_2026-12-29.md) before the next substantive research. It foregrounds growers planting and selling for themselves, financial capability, paid mutual-benefit exchange (no asking or reliance on giveaways), and the level 0–8 pathway to distributed industrial networks. Field prerequisites remain intact; market evidence PG-TASK-015 and desk source economics PG-TASK-016 now advance in parallel with PG-TASK-001. Historical gross-value and price conflicts are logged as hypotheses needing source verification; no new measurements, current quotations or experiment resulted from this scope correction.

## PG-TASK-015/016 research increment
[Grower decision aid and source economics](../research/operations/PG-TASK-015_016_GROWER_ECONOMICS_2026-12-29.md) with historical calculation, synthetic fresh/dry cost scenarios and tests, [blank market evidence template](../datasets/market-evidence-template-v1.csv) and [18-direction evidence grid](../research/operations/RESEARCH_ROUND_2026-12-29_EVIDENCE_GRID.md). Local arithmetic tests 7/7 pass. No new measurements, verified market quotes, contact, financial or industrial action; future measured model remains M0 pending data/consent.

## 15:00 ICT cold start
Read [PG-TASK-001/003/015/016](../research/operations/PG-TASK-001_015_016_PLANTING_RATE_PRIMARY_AUDIT_2026-12-29.md) and [all directions](../research/operations/RESEARCH_ROUND_2026-12-29_1500_EVIDENCE_GRID.md); reproduce with `python scripts/pangola_planting_rate_audit.py` and `python -m unittest discover -s scripts -p 'test_pangola_planting_rate_audit.py' -v`. Eight local stdin-equivalent tests passed; CI tests file-based. Independently verify DLD R4907 pp90 and 98–101 (Table 4/6/7) and original LM-026 p10, then draft qualified/consented replicated local plot and lot sampling; obtain actual dated material/market evidence if authorized. No current prices, source full tables, raw observations or empirical claim added. Maintain source discrepancy and published-data rights limitations.

## 15:10 ICT cold start
[PG-ABH-R01](../research/operations/PG_ABHIDHAMMA_GROWER_DECISION_GATE_2026-12-29.md) integrates 18 directions and source-attributed Abhidhamma concepts as interpretation; ten local tests on market evidence metadata and material delta. Next PG-TASK-015/016 dated consented evidence, explicit unit conversion and verified actual costs; PG-TASK-001/003 field/lot protocol and independent historical source audit. No new current prices, quotes or trial. Reproduce `python -m unittest discover -s scripts -p 'test_grower_decision_gate.py' -v`.

## 15:10 second packet
[PG-ABH-R01B](../research/operations/PG_ABH_R01B_QUALITY_BASIS_2026-12-29.md) five quality basis tests; next actual lot sampling and measured CP, delivered cost and buyer evidence. No simulated price or religious quality classification.

## 15:20 ICT
[PG-TASK-003/004/016](../research/operations/PG_TASK_003_004_R4924_HAY_DIGESTIBILITY_AUDIT_2026-12-29.md) six arithmetic tests against actual cited historical R4924; next independent source audit and approved matched sampling of local lot/season/age, then verified costs. No new assay, price or contact.

## Second 15:20 packet
[Kalasin 2007 historical grower economics](../research/operations/PG_KALASIN_2007_HISTORICAL_GROWER_ECONOMICS_2026-12-29.md) seven local tests and primary source locators. Next real metered water/local lot/dated market evidence and full costs; no invented water volume or market value, no wastewater recommendation.

## 15:30 ICT
[PG/AWG field meter protocol](../research/operations/PG_AWG_FIELD_METER_PROTOCOL_2026-12-29.md) seven synthetic tests and blank linked records. Next actual consented qualified plot and calibrated inlet meter, quality, no double-counting, DM and cost evidence; current water and value unknown. No unsafe reuse or outreach.

## Second 15:30 packet
[Matched plot protocol and tests](../research/operations/PG_PAIRED_PLOT_WATER_DM_PROTOCOL_2026-12-29.md) seven synthetic cases; next consented agronomic protocol, calibration, randomized replicated matched design and actual independently verified costs. All 18 lanes retained.

## 15:40 ICT
[Primary nitrogen conditionality audit](../research/operations/PG_NITROGEN_PRIMARY_CONDITION_AUDIT_2026-12-29.md) 6 tests, explicit method baseline/conditions/negatives/revision/non-harm. Next qualified soil/plot context and measured cost/quality/water, no recommendation; all 18 gates retained.

## Second 15:40 packet
[Split-N conditionality counterexample](../research/operations/PG_SPLIT_NITROGEN_COUNTEREXAMPLE_2026-12-29.md) six tests, historical primary source and exact conditions. Next qualified local soil/plot/harvest timing protocol and independently verified quality/water/cost; no dose recommendation. All 18 lanes remain.

## 15:50 ICT
[JIRCAS history sign consistency audit](../research/operations/PG_JIRCAS_ENERGY_BALANCE_CONTRADICTION_2026-12-29.md), five tests and visually checked source. Next independent sign verification and qualified lot/energy protocol, no animal or field work, no current price/biogas claim. All 18 lanes retained.

## Second 15:50 packet
[Historical silage endpoint](../research/operations/PG_R5008_SILAGE_ENDPOINT_CONDITION_AUDIT_2026-12-29.md) six tests, no endpoint/feed safety/sale proof. Next qualified batch protocol and measured input/output DM, pH/acid/time and independent feed safety review; no actual field/market action. All 18 lanes retained.

## 16:00 ICT
[R4909 additive consistency audit](../research/operations/PG_R4909_ADDITIVE_CONSISTENCY_AUDIT_2026-12-29.md) six tests, visual primary source. Next independent discrepancy review, qualified lot/stability/food-feed safety and actual costs; no trial or price. All 18 directions retained.

## Second 16:00 packet
[Goat feed cost denominator historical audit](../research/operations/PG_WIYABOT_GOAT_COST_DENOMINATOR_AUDIT_2026-12-29.md) six tests and visual primary source. Next independently verify duration and cost definitions and qualified actual lot/nutrition review; no feed recommendation/current price. All 18 directions preserved.

## 16:10 ICT
[Soil/residue AWG source interface](../research/operations/PG_RESIDUE_SOIL_AWG_OPPORTUNITY_GATE_2026-12-29.md) six tests, historical depth and synthetic non-diversion. Next actual consented mass/soil/feed opportunity cost and independent qualified material/usable-water evidence. No current price/material or physical action.

## Second 16:10 packet
[Organic grazing primary source audit](../research/operations/PG_ORGANIC_GRAZING_PRIMARY_CONDITION_AUDIT_2026-12-29.md) six tests; next independent unit/time/scope review and qualified local soil/quality/meter/cost protocol. No actual field, price, carbon credit or grazing recommendation. All 18 directions retained.

## 16:20 ICT
[CP-Pangola N × cutting primary source](../research/operations/PG_CUT_N_1999_SOURCE_CONSISTENCY_2026-12-29.md) six tests, next independent edition/denominator review and qualified protocol, all 18 lanes. No actual market, field, dose or feed recommendation.

## Second 16:20 packet
[1998 harvest quantity–quality audit](../research/operations/PG_CUT_HEIGHT_1998_YIELD_QUALITY_CONTRAST_2026-12-29.md) six tests; next translation and source-edition check, qualified replicated sampling and paid cost/quality design. All 18, no actual field/feed/market.

## 16:30 ICT
[Historical N source IV](../research/operations/PG_N_SOURCE_IV_1999_TIMING_COUNTEREXAMPLE_2026-12-29.md) six tests, next cohort/source/time consistency check and actual saleable DM cost protocol, all 18. No actual field/feed/market.

## Second 16:30 packet
[2009 on-farm source audit](../research/operations/PG_ONFARM_2009_NUTRIENT_DENOMINATOR_AUDIT_2026-12-29.md) six tests, next independent total/replicate/denominator review and actual paid cost protocol, all 18 lanes. No actual activity.

## 16:40 ICT
[Historical sulfur study](../research/operations/PG_SULFUR_2007_N_BALANCE_PRIMARY_AUDIT_2026-12-29.md) six tests, next source N carrier/time and qualified local cost/quality protocol, all 18. No actual activity.

## Second 16:40 packet
[Historical hay seasonal mass audit](../research/operations/PG_SEASON_HAY_2010_DRY_MATTER_BASIS_AUDIT_2026-12-29.md) six tests; next qualified lot measure and cost protocol, all 18, no actual activity.

[LM-026 edition and market evidence handoff](../research/operations/PG_LM026_EDITION_MARKET_HANDOFF_2026-12-29.md) — public release identity/page-row distinction, historical references preserved; next one eligible de-identified already-occurring inquiry/quote/sale, no new data, outreach or current price.

## 16:50 ICT
[Historical DLD cost/net source audit](../research/operations/PG_DLD_2010_NET_INCOME_SOURCE_AUDIT_2026-12-29.md) six tests, independent source reconciliation next; Na Phu actual eligible market evidence still pending. All 18, no outreach or field.

## Second 16:50 packet
[Synthetic market intake](../research/operations/PG_MARKET_EVIDENCE_INTAKE_FIXTURE_2026-12-29.md) seven tests; actual eligible deidentified already-occurring local inquiry/quote/sale still pending, all 18. No outreach or price invention.

## 17:00 ICT
[Historical cluster source](../research/operations/PG_DLD_2010_CLUSTER_PROXY_LIMITS_2026-12-29.md) six tests, source/quality basis review; actual eligible Na Phu market observation pending. All 18.

## Second 17:00 packet
[AWG reciprocal budget stress](../research/operations/PG_AWG_DLD_2024_PAID_WATER_BUDGET_STRESS_2026-12-29.md) seven tests; direct primary access blocked this run, actual meter and paid terms unresolved; all 18, no action.

## 17:10 ICT
[Historical NIRS calibration audit](../research/operations/PG_DLD_2010_NIRS_CALIBRATION_SOURCE_AUDIT_2026-12-29.md) six tests, independent source review and qualified lot QA design; market register still empty. All 18.

## Second 17:10 packet
[SWP survey source audit](../research/operations/PG_THAI_SWP_2025_WTP_DENOMINATOR_AUDIT_2026-12-29.md) six tests, not actual demand or quote; Na Phu eligible market record pending. All 18.

## 17:20 ICT
[Loei 2026 primary study](../research/operations/PG_LOEI_2026_TWO_CUT_SCOPE_AUDIT_2026-12-29.md) six tests; next abstract/raw-block scope and paid local protocol; market blank. All 18.

## Second 17:20 packet
[Historical methane denominator audit](../research/operations/PG_CHOBTANG_2012_METHANE_DENOMINATOR_AUDIT_2026-12-29.md) six tests; next full source footnote, qualified lot/animal and energy scope; no actual activity or market data. All 18.

[R5017 2007: six local historical arithmetic checks; ADF narrative63.04 vs table63.40; daily energy closure11.23 Mcal, intake denominator unresolved. No actual feed/market.](../research/operations/PG_R5017_ENERGY_BASIS_AUDIT_2026-12-29.md)

[DLD 2014 project 56(1)-0214-016: six historical source tests, methane denomination and English/Thai energy-retention treatment discrepancy; no actual feed/price/carbon claim.](../research/operations/PG_DLD2014_METHANE_SCOPE_CONTRADICTION_2026-12-29.md)

[Khon Kaen historical sponsored member fee stress against prior hypothetical grower paid budget; six local tests, no actual price/field claim.](../research/operations/PG_KHONKAEN_HISTORICAL_FEE_PAID_BUDGET_2026-12-29.md)

[Chainat 2010 DLD historical cash-only hay cost, denominator and hypothetical moisture/loss stress, six local tests. Not current price or full paid cost.](../research/operations/PG_CHAINAT2010_CASH_COST_BASIS_AUDIT_2026-12-29.md)

[DLD 2015 historical Chainat 2009 dairy trial cost denominator and ranking discrepancy, six local tests, no actual market/feed recommendation.](../research/operations/PG_CHAINAT2009_DAIRY_COST_DENOMINATOR_AUDIT_2026-12-29.md)

[Saraburi 2006–07 historical aggregate commercial sales and cost source, six local checks; not present local market data or feed recommendation.](../research/operations/PG_SARABURI2007_SILAGE_AGGREGATE_SALES_AUDIT_2026-12-29.md)

[DLD June 2010 historical stock capacity versus paid working capital counterexample; six local tests, no current prices or inventory.](../research/operations/PG_DLD2010_STOCK_CAPITAL_CAPACITY_AUDIT_2026-12-29.md)

[AW-G03I reciprocal paid displacement evidence cap, six synthetic condition tests; no actual meter/price/field.](../research/operations/PG_AWG_G03I_DISPLACEMENT_EVIDENCE_CONDITION_2026-12-29.md)

[R4919 2004 historical 45-farmer survey fresh/hay returns and product-of-means audit, six tests; not current market.](../research/operations/PG_R4919_2004_GROWER_RETURN_SCOPE_2026-12-29.md)

[KKU 2007 survey production-purpose denominator + LM025 owner model conditional economics; six local tests, source-pinned LM002/015/025/026, no current market.](../research/operations/PG_KKU2007_OWNER_CORPUS_ECONOMIC_SCOPE_2026-12-29.md)

[Yasothon 2008 primary purple guinea grower comparator (not Pangola), household denominator and cost scope, six tests.](../research/operations/PG_YASOTHON2008_OTHER_SPECIES_MARKET_SCOPE_2026-12-29.md)

[JICA 2004/05 Chainat DLD historical comparison shows printed totals exclude fixed depreciation in all four cells; six arithmetic tests, not current or corrected profit.](../research/operations/PG_JICA2004_COST_DEPRECIATION_SCOPE_2026-12-29.md)

[DLD 2010 historical project aggregate all-forage market and Pangola area share, six tests, not current Pangola unit price.](../research/operations/PG_DLD2010_NATIONAL_MARKET_SCOPE_AUDIT_2026-12-29.md)

[DLD June2010 historical machine fee revenue-versus-surplus interpretation and no verified payback, six tests; not current pricing advice.](../research/operations/PG_DLD2010_MACHINE_FEE_SURPLUS_SCOPE_2026-12-29.md)

[KU 2005 field machinery-process cost indexed 2007, historical nominal bale/DM basis and missing complete case; six tests.](../research/operations/PG_KU2005_MACHINE_PROCESS_COST_BASIS_2026-12-29.md)

[KU2005 machine-stage bottleneck and abstract/body moisture distinction, six historical arithmetic tests; not actual throughput or procurement.](../research/operations/PG_KU2005_STAGE_BOTTLENECK_CONDITION_2026-12-29.md)

2026-12-29: [DLD2017 historical silage cost condition](../research/operations/PG_DLD2017_SILAGE_COST_CONDITION_2026-12-29.md); utilization and precision tested, no full cost or market/field evidence.

2026-12-29 [DLD2017 historical physical/acid quality and DM denominator audit](../research/operations/PG_DLD2017_SILAGE_QUALITY_SCOPE_2026-12-29.md); paired masses missing, no actual market or safety proof.

2026-12-29 [AW-G03P reciprocal paid-water denominator gate](../research/operations/PG_AWG_G03P_PAID_WATER_SALEABLE_SCOPE_2026-12-29.md); hypothetical cost only, unknown basis blocks, no double counting.

2026-12-29 [DLD2019 historical GAP attitude/practice marginal audit](../research/operations/PG_DLD2019_GAP_ATTITUDE_PRACTICE_SCOPE_2026-12-29.md); expectations not actual prices or sales.

2026-12-29 [DLD2019 GAP regression scope](../research/operations/PG_DLD2019_GAP_REGRESSION_SCOPE_2026-12-29.md); rounding consistent, method and scale unresolved, no causal market estimate.

2026-12-29 [KC/AWG reciprocal site and crop gate](../research/operations/PG_KC_AWG_SITE_CROP_SCOPE_GATE_2026-12-29.md); source conflicts provisional, no transfer to actual Pangola local evidence.

2026-12-29 [Historical GAP grower recordkeeping bounds](../research/operations/PG_DLD2019_GAP_RECORDKEEPING_BOUNDS_2026-12-29.md); separate paid input, process and quality records, no actual certification.

2026-12-29 [DLD2009 other-species container utilization audit](../research/operations/PG_DLD2009_RUZI_CONTAINER_COST_SCOPE_2026-12-29.md); partial historical cost and quality distinction only.

2026-12-29 [AW-G03T reciprocal exact accepted-output threshold](../research/operations/PG_AWG_G03T_UTILIZATION_OUTPUT_SCOPE_2026-12-29.md); hypothetical only and no species transfer.

2026-12-29 [DLD2009 historical buyer-side cost denominator](../research/operations/PG_DLD2009_CALF_BUYER_COST_BASIS_2026-12-29.md); no actual market price or feed advice.

2026-12-29 [AWG-G03U reciprocal inventory timing](../research/operations/PG_AWG_G03U_INVENTORY_TIMING_SCOPE_2026-12-29.md); original hypothetical mass balance, no actual local stock or sale.

2026-12-29 [DLD2011 historical partial margin omitted-cost condition](../research/operations/PG_DLD2011_HEIFER_PARTIAL_MARGIN_SCOPE_2026-12-29.md); no actual sale or feed advice.

2026-12-29 [AW-G03V reciprocal stock-service conditional cost](../research/operations/PG_AWG_G03V_STOCK_SERVICE_COST_SCOPE_2026-12-29.md); no actual sale or quality proof.

2026-12-29 [KKU2018 historical buyer hay cost basis audit](../research/operations/PG_KKU2018_HAY_BUYER_COST_BASIS_2026-12-29.md); conflicting unit labels and no current price.

2026-12-29 [R5013 historical buyer return reconciliation](../research/operations/PG_R5013_HISTORICAL_RETURN_RECONCILIATION_2026-12-29.md); partial reported aggregate, no local actual sale evidence.

2026-12-29 [R5013 historical dry-mass cost condition](../research/operations/PG_R5013_HISTORICAL_DM_COST_RECONCILIATION_2026-12-29.md); conditional conversion only, no market or feed advice.

2026-12-29 [R5013/AW-G03W conditional accepted-DM threshold](../research/operations/PG_R5013_AWG_G03W_ACCEPTED_DM_REVERSAL_2026-12-29.md); no actual acceptance or local price.

2026-12-29 [R5014 historical composition/model scope](../research/operations/PG_R5014_HISTORICAL_COMPOSITION_MODEL_SCOPE_2026-12-29.md); extrapolation and abstract conflict, no actual quality approval.

2026-12-29 [R07 conditional accepted-DM robust interval](../research/operations/PG_R5013_ACCEPTED_DM_INTERVAL_SCOPE_2026-12-29.md); no actual local confidence interval or price.

2026-12-29 [R5014/R4924 historical shared witness](../research/operations/PG_R5014_R4924_SHARED_WITNESS_SCOPE_2026-12-29.md); prediction and measured endpoints not independent.

2026-12-29 [AW-G03X reciprocal acceptance dependence](../research/operations/PG_AWG_G03X_ACCEPTANCE_DEPENDENCY_SCOPE_2026-12-29.md); identical ranges not evidence of common acceptance; no actual market.

2026-12-29 [Conditional additional paid cost headroom](../research/operations/PG_R5013_ACCEPTANCE_PAID_COST_HEADROOM_2026-12-29.md); historical denominator only, no actual price.

2026-12-29 [Historical R4907 early coverage discrepancy](../research/operations/PG_R4907_EARLY_COVERAGE_SOURCE_CONFLICT_2026-12-29.md); establishment timing not annual equivalence, no real local data.

2026-12-29 [R4907 fresh/DM denominator audit](../research/operations/PG_R4907_FRESH_DM_DENOMINATOR_SCOPE_2026-12-29.md); historical mean discrepancy, no local evidence.

2026-12-29 [Na Phu proposed supply and paid autonomy](../research/operations/PG_NA_PHU_PROPOSED_SUPPLY_PAID_AUTONOMY_2026-12-29.md); official survey not actual capacity or entitlement.

2026-12-29 [Distinct Na Phu primary project stage scope](../research/operations/PG_NA_PHU_WATER_PROJECT_IDENTITY_SCOPE_2026-12-29.md); award of other project not farm supply.

2026-12-29 [R11 shared capacity non-duplication](../research/operations/PG_R11_SHARED_CAPACITY_NON_DUPLICATION_2026-12-29.md); no actual allocation or free water.

2026-12-29 [DLD2017 Saraburi cut-age source scope](../research/operations/PG_DLD2017_SARABURI_CUT_AGE_SOURCE_SCOPE_2026-12-29.md); fresh/dry ranking, source discrepancies, no actual lot.

2026-12-29 [DLD2017 Saraburi CPY mean scope](../research/operations/PG_DLD2017_SARABURI_CPY_MEAN_SCOPE_2026-12-29.md); English author names confirmed from PDF180, use that exact attribution; no actual lot or price.

2026-12-29 [DLD2017 historical CPY paid-cut threshold](../research/operations/PG_DLD2017_SARABURI_CPY_PAID_CUT_THRESHOLD_2026-12-29.md); cost and output scope conditional, no actual lot.

2026-12-29 [DLD2017 TDN/RFV precision](../research/operations/PG_DLD2017_SARABURI_TDN_RFV_PRECISION_2026-12-29.md); formula-of-means discrepancy, no actual lot.

2026-12-29 [R13 accepted output sensitivity](../research/operations/PG_R13_CPY_ACCEPTED_OUTPUT_SENSITIVITY_2026-12-29.md); conditional only, no actual lot.

2026-12-29 [R14 robust accepted CPY interval](../research/operations/PG_R14_CPY_ACCEPTANCE_ROBUST_INTERVAL_2026-12-29.md); unknown/overlap unresolved, no actual lot.

2026-12-29 [R14 paired scenario dependence](../research/operations/PG_R14_CPY_JOINT_SCENARIO_SCOPE_2026-12-29.md); matching margins not joint evidence.

2026-12-29 [R15 CPY normalization invariant](../research/operations/PG_R15_CPY_COST_RENORMALIZATION_INVARIANT_2026-12-29.md); common numerator/denominator, no actual price.

2026-12-29 [KKU2013 primary Nakhon Sawan source conflicts](../research/operations/PG_KKU2013_NAKHON_SAWAN_SOURCE_DISCREPANCIES_2026-12-29.md); historical only, no actual lot.

2026-12-29 [KKU2013 leaf/stem unit scope](../research/operations/PG_KKU2013_LEAF_STEM_UNIT_SCOPE_2026-12-29.md); source labels unresolved, no actual quality.

2026-12-29 [KKU2013 alternate CP product scope](../research/operations/PG_KKU2013_ALTERNATE_CP_PRODUCT_SCOPE_2026-12-29.md); not measured CPY or current lot.

2026-12-29 [KKU2007 cash vs fresh denominator](../research/operations/PG_KKU2007_CASH_FRESH_DENOMINATOR_SCOPE_2026-12-29.md); historical means not matched marketed output.

2026-12-29 [Historical Prachuap buyer intake scope](../research/operations/PG_DLD_Prachuap_BUYER_INTAKE_SCOPE_2026-12-29.md); abstract-only evidence, no actual producer sale.

2026-12-29 [KKU2013 independent sheep buyer FCR scope](../research/operations/PG_KKU2013_SHEEP_FCR_DURATION_SCOPE_2026-12-29.md); distinct duration/aggregation, no local sale.

2026-12-29 [Historical sheep mixture mass basis](../research/operations/PG_KKU2013_SHEEP_MIXTURE_DM_BASIS_2026-12-29.md); uncertain source denominator not a recipe.

2026-12-29 [Tikam2015 as-is energy mass basis](../research/operations/PG_TIKAM2015_AS_IS_ENERGY_SCOPE_2026-12-29.md); historical primary endpoint distinction, no actual lot.

2026-12-29 [Tikam2015 energy method reversal](../research/operations/PG_TIKAM2015_ME_METHOD_AS_IS_REVERSAL_2026-12-29.md); point ranking not actual lot or price.

[Tikam2015 model-fit scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_TIKAM2015_GAS_FIT_OBSERVED_SCOPE_2026-12-29.md): observed 96h volumes exceed fitted B; raw fits and actual paid/accepted batch unknown. No actual market or feed advice.

[Tikam2017 cattle scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_TIKAM2017_CATTLE_PAID_INPUT_SCOPE_2026-12-29.md): 90/111 days, 15/16 reported animals, additive DM and paid input denominator; no actual local accepted lot or price.

[Tikam2014 primary thesis Table9](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_TIKAM2014_CATTLE_RATION_DENOMINATOR_2026-12-29.md): whole ration closes; supplemental DM .60–.66 kg/day means forage-only denominator is incomplete, no actual prices or paid acceptance.

[Tikam2014 ADG precision](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_TIKAM2014_CATTLE_ADG_PRECISION_2026-12-29.md): gain/90 rounding overlaps printed Pangola ADG but not Ruzi; raw animal evidence absent, not source correction or actual market.

[Tikam2014 as-fed denominator](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_TIKAM2014_CATTLE_AS_FED_RATION_COST_BASIS_2026-12-29.md): separate forage and supplemental DM conversions; paid accepted mass and actual price unknown.

[Tikam2014 cattle CP reconstruction](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_TIKAM2014_CATTLE_RATION_CP_RECONSTRUCTION_2026-12-29.md): whole-ration CP includes purchased supplements, rounded range matches paper prose; hay CP table/prose conflict retained, no actual paid acceptance.

[CMU2009 nutrient efficiency scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_NUTRIENT_EFFICIENCY_DENOMINATOR_2026-12-29.md): higher R total yield, ST/R efficiency >2 by mixed nutrient labels but <1.4 by nitrogen-only; not paid cost or advice.

[CMU2009 partial N accounting](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_NUTRIENT_REMOVAL_SCOPE_2026-12-29.md): ST applied minus mean harvest N sign varies by site; not full soil balance, actual prices or application guidance.

[CMU2009 oxide-element conflict](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_OXIDE_ELEMENT_SOURCE_CONFLICT_2026-12-29.md): first-crop extracted parentheticals incompatible with FAO conversions; later values round correctly. No source correction or actual paid input.

[CMU2009 elemental nutrient efficiency](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_ELEMENTAL_NUTRIENT_EFFICIENCY_2026-12-29.md): apparent >2× mixed-label ratio becomes <2× on elemental basis, not a paid economic ratio.

[CMU2009 period-total visual verification](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_NUTRIENT_PERIOD_TOTAL_CONFLICT_2026-12-29.md): four regular rates recover Table4, first+3 does not; original PDF confirms earlier oxide conflict; paid lot absent.

[CMU2009 conditional product mass](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_PRODUCT_MASS_PERIOD_PAID_SCOPE_2026-12-29.md): establishment scope changes paid-input coefficients; six-month manure distinct from annual label, no actual quantity or price advice.

[CMU2009 conditional paid accepted threshold](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_CMU2009_PAID_ACCEPTED_THRESHOLD_SCOPE_2026-12-29.md): cost/accepted mass can reverse apparent yield ranking; ratio limits conditional only, no actual paid observation.

[DLD2010 new historical grower economics](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_HAD_ASA_REPORTED_MARGIN_REVERSAL_2026-12-29.md): visually verified Table5 Had Asa reported +101.70 margin versus gross-minus-cost −36.40 change; no correction/current price.

[DLD2010 historical itemized cost closure](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_HAD_ASA_ITEMIZED_COST_CLOSURE_2026-12-29.md): printed totals differ from five shown cost categories; no corrected invoices or market claim.

[DLD2010 historical gross ratio scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_HAD_ASA_GROSS_RATIO_SCOPE_2026-12-29.md): gross/yield ratios inside reported historical bands, conditional acceptance bound not measured actual paid lot.

[DLD2010 quality/economic period scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_HAD_ASA_QUALITY_PERIOD_SCOPE_2026-12-29.md): Table4/5 yield differences distinct; no matched CP payment premium or actual lot.

[KU2008 historical interview sale scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_KU2008_NONG_SUA_HISTORICAL_SALE_SCOPE_2026-12-30.md): reported one grower using/selling hay per bale, no matched paid mass or current price, non-identifying only.

[KU2008 economic adoption stage scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_KU2008_NONG_SUA_ADOPTION_STAGE_ECONOMIC_SCOPE_2026-12-30.md): ordinal interest/late-stage counts, not actual paid cost reduction or transactions.

[DOAE2025 reported historical harvest ranges](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DOAE2025_SUPHANBURI_REPORTED_HARVEST_SCOPE_2026-12-30.md): dated official interview, conditional revenue bounds not measured gross or actual paid accepted lot, non-identifying data.

[OAE2014 Napier other-species chain comparator](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_OAE2014_NAPIER_MARKET_CHAIN_COMPARATOR_2026-12-30.md): primary marketing spread discrepancy, explicitly no Pangola transfer or actual current price.

[DLD2021 commercial-area denominator](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2021_COMMERCIAL_AREA_DENOMINATOR_SCOPE_2026-12-30.md): administrative planted area not sale volumes; item extraction gap retained, no local paid market claim.

[MOAC2025 Chainat product-purpose scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_MOAC2025_CHAINAT_PRODUCT_PURPOSE_SCOPE_2026-12-30.md): indexed provisional official source headline includes planting material, own use separate, two-round cost not annual paid unit cost.

- Lamphun DLD 2025 historical warehouse report [audit](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2025_LAMPHUN_STORAGE_PERIOD_SCOPE_2026-12-30.md): 120,000 THB ambiguous period, conditional 12x annual cost, no current price or actual accepted paid volume; ownership funding not assumed free.

- Chainat 2010 [postharvest cash audit](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_CHAINAT_POSTHARVEST_COST_SCOPE_2026-12-30.md): visually checked original 3/5-round tables, harvest+inward transport shares 36.09%/54.62%; not accepted buyer delivery or full cost.

- [DLD 2010 historical group machine pool](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_MACHINE_POOL_CAPITAL_SCOPE_2026-12-30.md): 10×434,770 grant pool closes, not earned capital; paid machinery, working reserve, accepted actual revenue required for independent autonomy.

- [DLD 2010 historical fresh group cash chain](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_FRESH_GROUP_CASH_CHAIN_SCOPE_2026-12-30.md): reported machine downtime and nonpayment; synthetic settlement-sensitive cash balance, no actual lot or current rate.

- [Historical grade-A hay spread](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_HAY_GRADE_SPREAD_SCOPE_2026-12-30.md): DLD 2010 source p12–13, conditional .5–1 THB/kg before buyer delivery and losses, no actual paid/accepted margin.

- [Historical Chainat/Sing Buri protein aggregate](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2005_2008_HAY_PROTEIN_AGGREGATE_SCOPE_2026-12-30.md): source mean4.30±1.91 vs historical reference8–10.9; no actual sample grade pass or paid acceptance, conditional mathematical bound only.

- [Chainat cash-cost source dependency](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_CHAINAT_COST_SOURCE_DEPENDENCY_2026-12-30.md): historical tables match across two DLD manuals, one dependent evidence group; establishment1510 already counted, no actual paid/accepted lot.

- [Historical DLD machine fee scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_MACHINE_SERVICE_FEE_SCOPE_2026-12-30.md): trial cost8.57/bale versus proposed17–18 fee, gross spread8.43–9.43; actual payment/payback absent.

- [Historical warehouse capacity vs working capital](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_WAREHOUSE_WORKING_CAPITAL_SCOPE_2026-12-30.md): conditional full grade-A stock gap250–500k, historical proposal not actual paid stock or capital.

- [Historical hay freight denominator](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_HAY_FREIGHT_DENOMINATOR_SCOPE_2026-12-30.md): approximate 200km/20% account, conditional denominator changes delivered6 vs6.25, no current rate or actual matched freight.

- [New 2026 Loei Pangola trial two-harvest scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_LRU2026_TWO_HARVEST_SCOPE_2026-12-30.md): second-cut vs cumulative wording, conditional totals1940/1860 reverse second-only ranking, no statistical claim or local dose recommendation.

- [Loei 2026 conditional paid establishment threshold](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_LRU2026_PAID_ESTABLISHMENT_THRESHOLD_2026-12-30.md): selected two-cut mean gap320/200=1.6 descriptive ratio, actual paid and accepted inputs absent; quality acceptance can reverse.

- [Loei2026 plot conversion discrepancy](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_LRU2026_PLOT_CONVERSION_DISCREPANCY_2026-12-30.md): selected fresh second-cut conversion 5644 vs reported5780, residual136 exceeds simple rounding; source not corrected or used for economic water claim.

- [Loei2026 fresh CV scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_LRU2026_FRESH_CV_SCOPE_2026-12-30.md): second cut CV13.90 vs19.13 differs5.23pp despite simple scale invariance, raw observations needed; no corrected data.

- [Historical DLD 20→8 participant attrition](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_FARMER_TRIAL_ATTRITION_SCOPE_2026-12-30.md): actual retention40%, missing success unknown; no generalization of paid outcomes.

- [Historical DLD consignment/purchase distinction](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_CONSIGNMENT_PURCHASE_SCOPE_2026-12-30.md): actual reported consignment vs member purchase, physical stock not ownership and cash not net profit; paid lot absent.

- [Historical group development outcome](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_GROUP_DEVELOPMENT_OUTCOME_SCOPE_2026-12-30.md): 14 activities, 91/31 distinct event counts not retention, two pilot groups not all nine strong criteria after one year; paid autonomy unproven.

- [Historical bank loan/lease continuity](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2010_BANK_LOAN_LEASE_CONTINUITY_SCOPE_2026-12-30.md): actual historical loan described, distinct equipment lease expired 2006; debt not earned revenue, no free access or current financing assumption.

## Cross-disciplinary and model research continuity (2026-12-30)
[Research foundations, all 18 directions and versioned open-model intake](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/CROSS_DISCIPLINARY_MODEL_RESEARCH_2026-12-30.md). Math, physics, chemistry, biology, social/political science, money/economics, psychology, scriptures and historical occult beliefs distinctly scoped. Models unexecuted, deterministic baseline and source/rights gate; no fabricated current costs, paid lot, field observations or prescriptions; independent paid grower business remains central.

- Supplemental open-model continuity: [central Kitviset registry](https://github.com/KitvisetLabs/Kitviset-AI-App/blob/f51ee233c3d51a89a8e41ed2b2051900441af4d3/docs/model-registry/open-model-registry-2026-12-30.json) and [DeepSeek V4.1-Flash-1214 verified publisher revision](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/commit/1589ebaad349c28fa53ee02584ff0b48c1728522) newer candidate, previous V4-Flash-0731 retained for comparison; local intake not run.

- [Provisional 2025 BCE public spend/projection scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_BCE2025_PROJECT_SPEND_IMPACT_SCOPE_2026-12-30.md): indexed primary report actual demonstration5→10rai vs projected150rai gross, public spend167,520 not paid business cost; no actual accepted settlement, direct original access unresolved.

- [Provisional BCE2025 water and pump scope](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_BCE2025_WATER_POWER_SCOPE_2026-12-30.md): nominal550W, separate 1/12m³/h claims not matched simultaneous meter; conditional physical bound only, no actual paid energy or water rate.

- [DLD2006 directly verified calf buyer-cost components](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2006_CALF_COST_COMPONENT_SCOPE_2026-12-30.md): historical aggregate five-species hay, first-stage cost gap6; no current price, Pangola-only sale or feeding advice.

- [DLD2006 actual intake duration boundary](https://github.com/KitvisetLabs/Pangola-Grass/blob/main/research/operations/PG_DLD2006_CALF_INTAKE_DURATION_SCOPE_2026-12-30.md): total300.37/76 matches ratio3.95, daily2.725×150 differs total108.38; no actual buyer paid Pangola or feeding advice.

- 2026-12-30 [DLD2006 observed calf choice share versus quantity](../research/operations/PG_DLD2006_CALF_PANGOLA_SHARE_SCOPE_2026-12-30.md): historical small trial, relative share falls as quantity rises; no species-specific paid cost, acceptance or current market claim.

- 2026-12-30 [DLD2006 chemical rank versus observed calf choice](../research/operations/PG_DLD2006_CALF_QUALITY_RANK_SCOPE_2026-12-30.md); protein ranking reverses early intake ranking in small trial; no paid grade or market demand inference.

- 2026-12-30 [KKU2007 grower mixed-use cash scope](../research/operations/PG_KKU2007_GROWER_CASH_SCOPE_2026-12-30.md): direct primary survey, conditional cash difference only, mixed own use/sale, no matched payment or current price.

- 2026-12-30 [KKU2007 historical fresh all-sold counterexample](../research/operations/PG_KKU2007_GROWER_ALL_SOLD_COUNTEREXAMPLE_2026-12-30.md): product-of-means and hypothetical all-sold gross not reported cash or actual matched lot; no current price.

- 2026-12-30 [KKU2007 mixed-use rounding scope](../research/operations/PG_KKU2007_GROWER_USE_ROUNDING_SCOPE_2026-12-30.md): published percentage cannot reconstruct exact integer counts under conditional n=130; no raw counts or paid acceptance.

- 2026-12-30 [KKU2007 learning attendance vs accounting capability](../research/operations/PG_KKU2007_GROWER_TRAINING_ACCOUNTING_SCOPE_2026-12-30.md): historical reported activity, storage/accounting application gap, no causal financial effect or free input assumption.

- 2026-12-30 [JICA2013 storage project capital estimate scope](../research/operations/PG_JICA2013_STORAGE_CAPITAL_ESTIMATE_SCOPE_2026-12-30.md): direct original PDF text; installed model dimensions and estimated rate, no paid facility cost/current price/actual capacity.

- 2026-12-30 [JICA2013 storage usable-volume scope](../research/operations/PG_JICA2013_STORAGE_USABLE_VOLUME_SCOPE_2026-12-30.md); conditional gross geometry does not prove usable capacity, model 90% counterexample, no safe layout/paid stock.

- 2026-12-30 [JICA2013 provisional storage plan vs installed report](../research/operations/PG_JICA2013_STORAGE_PLAN_INSTALLED_SCOPE_2026-12-30.md); official indexed project sheet vs direct paper, conditional difference not paid cost/saving or independent enterprise.

- 2026-12-30 [JICA2013 provisional equipment acceptance scope](../research/operations/PG_JICA2013_EQUIPMENT_ACCEPTANCE_SCOPE_2026-12-30.md); official indexed monitoring, aid provision/refusal/transferred distinct, no paid autonomous enterprise.

- 2026-12-30 [DLD2010 goat historical partial return scope](../research/operations/PG_DLD2010_GOAT_PARTIAL_RETURN_SCOPE_2026-12-30.md); direct Table3 selected facts close, omitted cost counterexample, no full profit/paid Pangola lot or feed guidance.

- 2026-12-30 [DLD2010 goat Pangola DM/cost implied mass scope](../research/operations/PG_DLD2010_GOAT_PANGOLA_COST_MASS_SCOPE_2026-12-30.md); direct primary selected table values different conditional denominators, no matched actual paid lot or feed advice.

- 2026-12-30 [KKU2020 cattle cash return denominator scope](../research/operations/PG_KKU2020_CATTLE_CASH_RETURN_SCOPE_2026-12-30.md); primary PDF text + indexed detail, difference of means not reported net cash, no corrected or current market claim.

- 2026-12-30 [KKU2020 cattle component means and own roughage scope](../research/operations/PG_KKU2020_CATTLE_COST_COMPONENT_SCOPE_2026-12-30.md); provisional indexed detailed source, component sum gap118.01, own-grown not free or paid lot.

- 2026-12-30 [JARQ2008 actual energy-balance sign scope](../research/operations/PG_JARQ2008_ENERGY_BALANCE_SCOPE_2026-12-30.md); direct visual trial table and prose discrepancy, no corrected source/market/feeding claim.

- 2026-12-30 [JARQ2008 historical as-is energy cost denominator](../research/operations/PG_JARQ2008_ENERGY_AS_IS_COST_SCOPE_2026-12-30.md); selected direct trial sample basis, normalized index only, no actual paid value or feed advice.

- 2026-12-30 [JARQ2008 historical energy ratio denominator](../research/operations/PG_JARQ2008_ENERGY_RATIO_DENOMINATOR_SCOPE_2026-12-30.md); direct trial sample ratios vs animal aggregate, no corrected source/paid energy/feeding claim.

- 2026-12-30 [JARQ2008 historical cage recovery variance scope](../research/operations/PG_JARQ2008_CAGE_RECOVERY_VARIATION_SCOPE_2026-12-30.md); source table/prose SD disagreement, no corrected calibration/carbon/feed/market claim.

- 2026-12-30 [DLD2008 Saraburi direct historical silage cost range](../research/operations/PG_DLD2008_SARABURI_SILAGE_COST_RANGE_SCOPE_2026-12-30.md); abstract vs Table4 discrepancy, no corrected/current price or process guidance.

- 2026-12-30 [DLD2008 Saraburi reported historical revenue and acceptance scope](../research/operations/PG_DLD2008_SARABURI_SILAGE_REVENUE_ACCEPTANCE_SCOPE_2026-12-30.md); actual source survey aggregate vs conditional product means, subjective buyer quality not paid matched grade.

- 2026-12-30 [DLD2008 Saraburi production vs future intent](../research/operations/PG_DLD2008_SARABURI_SILAGE_INTENT_SCOPE_2026-12-30.md); 121 reported vs198 intended, not future stock/demand/payment.

- 2026-12-30 [DLD2008 Saraburi conditional cost denominator](../research/operations/PG_DLD2008_SARABURI_SILAGE_COST_DENOMINATOR_2026-12-30.md); arithmetic aggregate606/5=121.2 consistent with rounded appendix121, not observed invoice or matched lot.

- 2026-12-30 [DLD2008 Saraburi group price interval](../research/operations/PG_DLD2008_SARABURI_SILAGE_PRICE_GROUP_SCOPE_2026-12-30.md); historical reported mean at conditional grouped upper endpoint, rounding precludes certainty, no current actual price.

- 2026-12-30 [DLD2008 Ruzi comparative asking price, no actual sales](../research/operations/PG_DLD2008_RUZI_SILAGE_ASKING_PRICE_NO_SALES_SCOPE_2026-12-30.md); historical adverse example, assessed cash/noncash separate, no transfer to Pangola or current market.

- 2026-12-30 [DLD2008 Ruzi comparative quality window](../research/operations/PG_DLD2008_RUZI_SILAGE_STORAGE_QUALITY_SCOPE_2026-12-30.md); two downgrades and later measurements unavailable due own use; no shelf-life or Pangola transfer.

- 2026-12-30 [DLD2008 Ruzi concentration vs retained mass](../research/operations/PG_DLD2008_RUZI_SILAGE_CONCENTRATION_RETENTION_SCOPE_2026-12-30.md); conditional mean product, 98% hypothetical mass reverses; no actual retention or species transfer.

- 2026-12-30 [DLD2008 Ruzi missed cycle and competing own use](../research/operations/PG_DLD2008_RUZI_SILAGE_MISSED_CYCLE_SCOPE_2026-12-30.md); only two cycles, no full-area or third-cycle quantity, no species transfer.

- 2026-12-30 [DLD2008 Ruzi actual supported bags and borrowed equipment](../research/operations/PG_DLD2008_RUZI_SILAGE_SPONSORED_INPUT_SCOPE_2026-12-30.md); assessed costs not paid invoices or independent capital, no species transfer.

- 2026-12-30 [DLD2008 Ruzi planned vs observed sampling](../research/operations/PG_DLD2008_RUZI_SILAGE_PLANNED_SAMPLE_SCOPE_2026-12-30.md);15 planned slots vs10 observed, 5 missing not zero/safe or Pangola transfer.

- 2026-12-30 [DLD2008 Ruzi assessed labor day denominator](../research/operations/PG_DLD2008_RUZI_SILAGE_IMPUTED_LABOR_DAY_SCOPE_2026-12-30.md); conditional 8h compatibility, alternate day changes imputation, no actual payroll/current price.

- 2026-12-30 [DLD2010 Pangola industrial capital provenance](../research/operations/PG_DLD2010_PANGOLA_INDUSTRIAL_CAPITAL_ORIGIN_SCOPE_2026-12-30.md); pooled historical grants not earned capital, separate acquisition/reserve unknown, no current price.

- 2026-12-30 [DLD2010 historical mixed program output/value](../research/operations/PG_DLD2010_PANGOLA_PROGRAM_AGGREGATE_SCOPE_2026-12-30.md); aggregate value/output not Pangola-only price, separate area/target scope.

- 2026-12-30 [DLD2010 Pangola historical group cash-cycle interruption](../research/operations/PG_DLD2010_PANGOLA_GROUP_CASH_CYCLE_INTERRUPTION_SCOPE_2026-12-30.md); source reported machinery/nonpayment interaction, synthetic cash vs booked counterexample not actual amount.

- 2026-12-30 [DLD2010 Pangola grade gross spread](../research/operations/PG_DLD2010_PANGOLA_GRADE_GROSS_SPREAD_SCOPE_2026-12-30.md); historical warehouse quoted spread excludes transport and actual paid accepted quantity; hypothetical collection threshold not observed.

- 2026-12-30 [DLD2010 historical Pangola quality survey mean](../research/operations/PG_DLD2010_PANGOLA_HISTORICAL_QUALITY_SURVEY_SCOPE_2026-12-30.md); 4.30±1.91 vs reference8–10.9, spread type/sample n absent and no compliance count.

- 2026-12-30 [DLD2010 Pangola historical seasonal service gap](../research/operations/PG_DLD2010_PANGOLA_SEASONAL_SERVICE_AVAILABILITY_SCOPE_2026-12-30.md); equal synthetic total output different service timing, actual reserve/accepted paid orders unknown.

- 2026-12-30 [DLD2010 Pangola shared machinery proposed fee and reserve](../research/operations/PG_DLD2010_PANGOLA_MACHINE_RESERVE_ACCOUNTING_SCOPE_2026-12-30.md); assessed8.57 vs proposed17–18, revenue multiple not surplus double, actual payback unknown.

- 2026-12-30 [DLD2010 Pangola warehouse working-capital denominator](../research/operations/PG_DLD2010_PANGOLA_WAREHOUSE_WORKING_CAPITAL_SCOPE_2026-12-30.md); proposed25k capacity and1.75m imply conditional70 per slot, not actual price or paid stock.

- 2026-12-30 [DLD2010 Pangola historical freight share denominator](../research/operations/PG_DLD2010_PANGOLA_HISTORICAL_FREIGHT_DENOMINATOR_SCOPE_2026-12-30.md); reported20%/200km, synthetic normalized base/delivered alternatives, no actual freight quote.

- 2026-12-30 [DLD2010 Pangola product-format proposal](../research/operations/PG_DLD2010_PANGOLA_PRODUCT_FORMAT_PROPOSAL_SCOPE_2026-12-30.md); historical proposals/foreign examples distinct from verified conversion, synthetic acceptance sensitivity only.

- 2026-12-30 [DLD2010 historical Pangola sales channels](../research/operations/PG_DLD2010_PANGOLA_SALES_CHANNEL_PAYMENT_SCOPE_2026-12-30.md); synthetic gross vs collected net ranking reversal, no actual paid rates or required channel.

- 2026-12-30 [DLD2010 Pangola traceability proposal](../research/operations/PG_DLD2010_PANGOLA_TRACEABILITY_PROPOSAL_SCOPE_2026-12-30.md); brand/origin not matched lot or lab/paid evidence, synthetic adverse join.

- 2026-12-30 [DLD2015 primary Pangola dairy assessed cost and conditional acceptance](../research/operations/PG_DLD2015_PANGOLA_DAIRY_COST_ACCEPTANCE_SCOPE_2026-12-30.md); 2009 trial distinct daily costs, no proven paid lot or current rate.

- 2026-12-30 [DLD2015 primary Pangola dairy unit cost denominator](../research/operations/PG_DLD2015_PANGOLA_DAIRY_RATIO_DENOMINATOR_SCOPE_2026-12-30.md); ratio of displayed daily means differs printed unit cost, no correction/actual full profit.

- 2026-12-30 [DLD2015 historical dairy cost component scope](../research/operations/PG_DLD2015_PANGOLA_DAIRY_COST_COMPONENT_SCOPE_2026-12-30.md); displayed total/component difference and rounding order unresolved, no invoice or actual price.

- 2026-12-30 [DLD2015 Pangola dairy experimental grade label scope](../research/operations/PG_DLD2015_PANGOLA_DAIRY_GRADE_LABEL_SCOPE_2026-12-30.md); trial ≥5 cutoff, measured7.91 vs historical good8–10 distinct, no current grade/acceptance.

- 2026-12-30 [DLD2015 Pangola dairy estimated energy formula](../research/operations/PG_DLD2015_PANGOLA_DAIRY_ESTIMATED_ENERGY_SCOPE_2026-12-30.md); rounded input estimate vs printed, no direct energy/paid evidence or prescriptions.

- 2026-12-30 [DLD2015 Pangola dairy as-is protein basis](../research/operations/PG_DLD2015_PANGOLA_DAIRY_AS_IS_PROTEIN_DENOMINATOR_SCOPE_2026-12-30.md); conditional as-is conversion and normalized cost denominator, no current paid/accepted invoice.

- 2026-12-30 [DLD2015 Pangola dairy intake ratio scope](../research/operations/PG_DLD2015_PANGOLA_DAIRY_INTAKE_RATIO_SCOPE_2026-12-30.md); displayed ratio-of-means differs reported percentages, no merchant acceptance or feed prescription.

- 2026-12-30 [DLD2015 Pangola dairy FCR denominator](../research/operations/PG_DLD2015_PANGOLA_DAIRY_FCR_RATIO_SCOPE_2026-12-30.md); ordinary and corrected milk ratio-of-means differ printed, no correction or feed advice.

- 2026-12-30 [Historical FCM formula estimator boundary](../research/operations/PG_DLD2015_PANGOLA_DAIRY_FCM_FORMULA_SCOPE_2026-12-30.md), ratio of means not paired estimator, no current market or feeding claim; next new primary or matched paid/accepted evidence.

- 2026-12-30 [New historical Chainat household income/debt coverage](../research/operations/PG_DLD2015_CHAINAT_UPLAND_INCOME_DEBT_MISSINGNESS_2026-12-30.md), 189–218 matched response count possible only; debt stock not expense or Pangola return.

- 2026-12-30 [Historical nested Pangola adoption denominator](../research/operations/PG_DLD2015_CHAINAT_PANGOLA_ADOPTION_DENOMINATORS_2026-12-30.md), 87/173 vs87/300; training overlap and merchant demand unobserved.

- 2026-12-30 [Historical area/water denominator conflict](../research/operations/PG_DLD2015_CHAINAT_AREA_WATER_DENOMINATOR_CONFLICT_2026-12-30.md), no volume or current price; source uncertainty retained.

- 2026-12-30 [Historical labor overlap bounds](../research/operations/PG_DLD2015_CHAINAT_HIRED_OWN_LABOR_SCOPE_2026-12-30.md), own labor not free, no actual payment amount or local quote.

- 2026-12-30 [Historical satisfaction weighting scope](../research/operations/PG_DLD2015_CHAINAT_SATISFACTION_WEIGHTING_SCOPE_2026-12-30.md), perception not price, measured quality or acceptance.

- 2026-12-30 [Historical non-grower count discrepancies](../research/operations/PG_DLD2015_CHAINAT_NON_GROWER_COUNT_SCOPE_2026-12-30.md), scope resource/coping not actual paid demand.

- 2026-12-30 [Historical desired traits intersection bounds](../research/operations/PG_DLD2015_CHAINAT_DESIRED_TRAIT_OVERLAP_2026-12-30.md), preference not actual accepted product/paid market.

- 2026-12-30 [Historical herd satisfaction nonmonotone source](../research/operations/PG_DLD2015_CHAINAT_HERD_SATISFACTION_NONMONOTONE_2026-12-30.md), reported association not causal, no paid demand.

- 2026-12-30 [Historical herd subgroup weighting ambiguity](../research/operations/PG_DLD2015_CHAINAT_HERD_SUBGROUP_WEIGHTING_SCOPE_2026-12-30.md), conditional90 allocations not actual sample, no causal market claim.

- 2026-12-30 [New historical different-species commerce comparator](../research/operations/PG_DLD2015_MOMBASA_CASH_NONCASH_COMPARATOR_2026-12-30.md), noncash labor identified, no paid collection or current Pangola rate.

- 2026-12-30 [Historical Mombasa break-even source conflict](../research/operations/PG_DLD2015_MOMBASA_BREAK_EVEN_CONFLICT_2026-12-30.md), no current price or transfer.

- 2026-12-30 [Historical Mombasa plot yield scope](../research/operations/PG_DLD2015_MOMBASA_PLOT_YIELD_MEAN_SCOPE_2026-12-30.md), source mean discrepancy and provided seedlings, different species only.

- 2026-12-30 [Historical seed assistance and assessed opportunity scope](../research/operations/PG_DLD2015_MOMBASA_SEED_SUPPORT_OPPORTUNITY_COST_SCOPE_2026-12-30.md), no independent cash payment or current rates.

- 2026-12-30 [Historical Mombasa protein yield aggregation](../research/operations/PG_DLD2015_MOMBASA_PROTEIN_YIELD_AGGREGATION_2026-12-30.md), matched products vs aggregate product, not Pangola or feeding guidance.

- 2026-12-30 [Historic Mombasa fresh/dry/protein denominator](../research/operations/PG_DLD2015_MOMBASA_FRESH_DRY_PROTEIN_BASIS_SCOPE_2026-12-30.md), different species, no dry sale rate or feeding advice.

- 2026-12-30 [Distinct official historical Pangola cash-cost periods](../research/operations/PG_DLD_CHAINAT2010_PANGOLA_CASH_COST_PERIOD_2026-12-30.md), first-year weighted cash category vs later, no current market.

- 2026-12-30 [Historical Pangola bale mass sensitivity](../research/operations/PG_DLD_CHAINAT2010_PANGOLA_BALE_MASS_SCOPE_2026-12-30.md), nominal20 vs hypothetical18kg, no actual paid accepted mass.

- 2026-12-30 [Donsawai 2026 Pangola review cost-period scope](../research/operations/PG_DONSAWAI2026_PANGOLA_REVIEW_COST_SCOPE_2026-12-30.md), exact full PDF review, not primary current price or actual payment.

- 2026-12-30 [Donsawai review dated price mass scope](../research/operations/PG_DONSAWAI2026_PANGOLA_DATED_PRICE_MASS_SCOPE_2026-12-30.md), Nov2021–Feb2022 historic, no current matching paid lot.

- 2026-12-30 [Official dated Pangola standard numeric boundary](../research/operations/PG_TAS8801_2012_PANGOLA_GRADE_BOUNDARY_2026-12-30.md), synthetic cell not certification/current quality.

- 2026-12-30 [Official dated Pangola lot sampling scope](../research/operations/PG_TAS8801_2012_PANGOLA_LOT_SAMPLING_SCOPE_2026-12-30.md), composite/selection not individual clearance or paid acceptance.

- 2026-12-30 [Official dated lot label and acceptance/payment linkage](../research/operations/PG_TAS8801_2012_PANGOLA_LOT_LABEL_ACCEPTANCE_LINK_2026-12-30.md), synthetic only, no actual sale or certification.

- 2026-12-30 [Synthetic paid event deduplication scope](../research/operations/PG_TAS8801_2012_PANGOLA_PAYMENT_EVENT_DEDUP_SCOPE_2026-12-30.md), no actual payment/accepted mass or certification.

- 2026-12-30 [New Isuwan2016 station Pangola dry-matter period](../research/operations/PG_ISUWAN2016_PANGOLA_DM_PERIOD_SCOPE_2026-12-30.md), five cut aggregate and rounding, not annual or paid lot.

- 2026-12-30 [Isuwan2016 conditional CP period weighting](../research/operations/PG_ISUWAN2016_PANGOLA_CP_PERIOD_WEIGHTING_SCOPE_2026-12-30.md), estimator changes numeric threshold, no actual grade or feed advice.

- 2026-12-30 [Isuwan2016 replicate hierarchy](../research/operations/PG_ISUWAN2016_PANGOLA_REPLICATION_SCOPE_2026-12-30.md), repeated measurements not independent units; no enterprise claim.

- 2026-12-30 [Isuwan2016 stage-age and nonsignificance boundary](../research/operations/PG_ISUWAN2016_PANGOLA_DEGRADABILITY_STAGE_SCOPE_2026-12-30.md), assay ranges not equivalent/merchant outcome.

- 2026-12-30 [Independent 2018 forage program audit scope](../research/operations/PG_SAO2018_FORAGE_PROGRAM_REPORTED_OBSERVED_SCOPE_2026-12-30.md), observed subset vs administrative area, not Pangola-specific or commercial paid evidence.

- 2026-12-30 [Historical forage audit water and own-use scope](../research/operations/PG_SAO2018_FORAGE_PROGRAM_WATER_OWN_USE_SCOPE_2026-12-30.md), no Pangola-specific payment or water price.

- 2026-12-30 [DLD 2004 commercial Pangola primary survey and mean scope](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_MEAN_SCOPE_2026-12-30.md), no current claim.

- 2026-12-30 [DLD 2004 Pangola assessed cost and household area scope](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_AREA_WEIGHT_SCOPE_2026-12-30.md), no verified paid cost or present rate.

- 2026-12-30 [DLD 2004 Pangola establishment cost formula scope](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_ESTABLISHMENT_SCOPE_2026-12-30.md), missing costs not free.

- 2026-12-30 [DLD 2004 Pangola harvest/transport handover scope](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_LOGISTICS_SCOPE_2026-12-30.md), no matched paid denominator.

- 2026-12-30 [DLD 2004 Pangola conflicting historical mean source values](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_PRICE_SOURCE_CONFLICT_2026-12-30.md), no current quote.

- 2026-12-30 [DLD 2004 Pangola gross mean versus mean-product](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_GROSS_MEAN_PRODUCT_SCOPE_2026-12-30.md), historical reconciliation only.

- 2026-12-30 [DLD 2004 Pangola annual/cycle mean compatibility](../research/operations/PG_DLD2004_COMMERCIAL_PANGOLA_CYCLE_ANNUAL_COMPATIBILITY_2026-12-30.md), historical scope only.

- 2026-12-30 [DLD 2003 program aggregate quoted by 2004 survey, mass and period](../research/operations/PG_DLD2003_PROGRAM_AGGREGATE_MASS_PERIOD_SCOPE_2026-12-30.md), underlying report unavailable.

- 2026-12-30 [DLD 2003 as-of vs later annual series source scope](../research/operations/PG_DLD2003_PROGRAM_ASOF_ANNUAL_SOURCE_SCOPE_2026-12-30.md), unmatched period and coverage.

- 2026-12-30 [DLD May2010 area appendix count and concentration](../research/operations/PG_DLD2010_PANGOLA_AREA_APPENDIX_COUNT_SCOPE_2026-12-30.md), historical text-source scope only.

- 2026-12-30 [DLD May2010 visual province appendix and totals](../research/operations/PG_DLD2010_PANGOLA_AREA_APPENDIX_VISUAL_AUDIT_2026-12-30.md), historical scope.

- 2026-12-30 [DLD May2010 region chart reconciliation and area denominator](../research/operations/PG_DLD2010_PANGOLA_AREA_REGION_CHART_RECONCILIATION_2026-12-30.md), historical area only.

- 2026-12-30 [Historical visual physical grading scale scope](../research/operations/PG_DLD2010_PANGOLA_PHYSICAL_GRADING_SCALE_SCOPE_2026-12-30.md), no certification.

- 2026-12-30 [Historical impurity rubric threshold overlap and gap](../research/operations/PG_DLD2010_PHYSICAL_GRADING_IMPURITY_THRESHOLD_SCOPE_2026-12-30.md), no grade certification.

- 2026-12-30 [Loei2026 visual table scaling and mean adverse](../research/operations/PG_LOEI2026_VISUAL_TABLE_SCALING_MEAN_ADVERSE_2026-12-30.md), no actual cultivation or market.

- 2026-12-30 [Loei2026 two-stage acceptance threshold](../research/operations/PG_LOEI2026_TWO_STAGE_ACCEPTANCE_THRESHOLD_SCOPE_2026-12-30.md), purely conditional no market evidence.

- 2026-12-30 [R4907 measured material fraction overlap](../research/operations/PG_R4907_MATERIAL_FRACTION_OVERLAP_SCOPE_2026-12-30.md), no recovered industrial output.

- 2026-12-30 [R4907 conditional analytical cellulose and establishment scope](../research/operations/PG_R4907_CELLULOSE_POTENTIAL_ESTABLISHMENT_SCOPE_2026-12-30.md), not usable industrial product.

- 2026-12-30 [2012 primary Pangola downstream stage yield scope](../research/operations/PG_WONGWATANAPAIBOON2012_ETHANOL_STAGE_YIELD_SCOPE_2026-12-30.md), experimental extrapolation only.

- 2026-12-30 [Chula2011 Pangola lab methane species and stage scope](../research/operations/PG_CHULA2011_BIOMASS_METHANE_SPECIES_STAGE_SCOPE_2026-12-30.md), no operational or market transfer.

- 2026-12-30 [2012 primary Pangola biomass stage mass denominator](../research/operations/PG_WONG2012_BIOMASS_STAGE_MASS_DENOMINATOR_SCOPE_2026-12-30.md), separate assay scope only.

- 2026-12-30 [2012 Pangola downstream output denominator sensitivity](../research/operations/PG_WONG2012_DOWNSTREAM_OUTPUT_COST_DENOMINATOR_SCOPE_2026-12-30.md), no actual cost or price.

- 2026-12-30 [2022 primary manure VS denominator scope](../research/operations/PG_CHAINETR2022_MANURE_VS_DENOMINATOR_SCOPE_2026-12-30.md), no direct plant or operational inference.

- 2026-12-30 [2017 primary edible mushroom substrate mass scope](../research/operations/PG_COLMENARES2017_MUSHROOM_SUBSTRATE_MASS_SCOPE_2026-12-30.md), historical experimental output only.

- 2026-12-30 [2008 mushroom historical output index](../research/operations/PG_SANCHEZ2008_MUSHROOM_OUTPUT_INDEX_SCOPE_2026-12-30.md), no actual market denominator.

- 2026-12-30 [2017 distinct historical mushroom controls](../research/operations/PG_COLMENARES2017_DISTINCT_CONTROL_SCOPE_2026-12-30.md), no commercial inference.

- 2026-12-30 [2017 bag attrition denominator](../research/operations/PG_COLMENARES2017_BAG_ATTRITION_SCOPE_2026-12-30.md), no accepted market output.

- 2026-12-30 [2009 historical mushroom comparison](../research/operations/PG_COELLO2009_MUSHROOM_COMPARATOR_SCOPE_2026-12-30.md), no accepted market output.

- 2026-12-30 [Vietnam 2019 historical drying cost scope](../research/operations/PG_BUI2019_HISTORICAL_DRYING_COST_SCOPE_2026-12-30.md), estimated stage cost not local market.

- 2026-12-30 [Vietnam 2019 storage composition scope](../research/operations/PG_BUI2019_STORAGE_COMPOSITION_SCOPE_2026-12-30.md), not physical loss or accepted stock.

- 2026-12-30 [Vietnam 2019 dry mass cost scope](../research/operations/PG_BUI2019_DRY_MASS_COST_SCOPE_2026-12-30.md), conditional not measured accepted stock.

- 2026-12-30 [Vietnam 2019 conditional accepted cost](../research/operations/PG_BUI2019_ACCEPTANCE_COST_REVERSAL_SCOPE_2026-12-30.md), hypothetical fraction not measured stock.

- 2026-12-30 [Vietnam 2019 historical drying component allocation](../research/operations/PG_BUI2019_DRYING_COMPONENT_COST_SCOPE_2026-12-30.md), estimated partial stage only.

- 2026-12-30 [1970 bilingual Dominican Pangola mass scope](../research/operations/PG_MARTINEZ1970_BILINGUAL_MASS_SCOPE_2026-12-30.md), historical abstract discrepancy only.

- 2026-12-30 [1970 historical two-plot mass](../research/operations/PG_BALBUENA1970_PLOT_MASS_SCOPE_2026-12-30.md), no annual or accepted market inference.

- 2026-12-30 [1970 historical observation window](../research/operations/PG_BALBUENA1970_OBSERVATION_WINDOW_SCOPE_2026-12-30.md), not annual or accepted market inference.

- 2026-12-30 [2005 historical forage seed economics comparator](../research/operations/PG_DLD2005_SEED_ECONOMIC_DENOMINATOR_SCOPE_2026-12-30.md), no species/product transfer.

- 2026-12-30 [2005 historical seed payment timing scope](../research/operations/PG_DLD2005_SEED_PAYMENT_TIMING_SCOPE_2026-12-30.md), distinct product not current market.

- 2026-12-30 [2005 historical non-Pangola seed cost accounting](../research/operations/PG_DLD2005_SEED_COST_ACCOUNTING_SCOPE_2026-12-30.md), not pure cash/current market.

- 2026-12-30 [2005 historical seed area weighting scope](../research/operations/PG_DLD2005_SEED_AREA_WEIGHTING_SCOPE_2026-12-30.md), distinct product and not current market.

- 2026-12-30 [2005 Chainat historical Pangola program target](../research/operations/PG_DLD2005_R4824_CHAINAT_TARGET_SCOPE_2026-12-30.md), subsidized historical scope not independent net.

- 2026-12-30 [2005 historical Pangola income distribution](../research/operations/PG_DLD2005_R4824_CHAINAT_INCOME_DISTRIBUTION_SCOPE_2026-12-30.md), conditional counts not current market.

- 2026-12-30 [2005 historical investment response denominator](../research/operations/PG_DLD2005_R4824_INVESTMENT_DENOMINATOR_SCOPE_2026-12-30.md), no actual missingness inferred.

- 2026-12-30 [2005 historical grant and output scopes](../research/operations/PG_DLD2005_R4824_SUBSIDY_OUTPUT_SCOPE_2026-12-30.md), grants not earned revenue.

- 2026-12-30 [2005 historical Pangola area cohort discrepancy](../research/operations/PG_DLD2005_R4824_AREA_COHORT_SCOPE_2026-12-30.md), no area extrapolation.

- 2026-12-30 [2005 historical national/provincial budget scope](../research/operations/PG_DLD2005_R4824_NATIONAL_BUDGET_SCOPE_2026-12-30.md), no grant dependence or full cost inference.

- 2026-12-30 [2005 historical Pangola satisfaction outcome scope](../research/operations/PG_DLD2005_R4824_SATISFACTION_OUTCOME_SCOPE_2026-12-30.md), subjective rather than net revenue.

- 2026-12-30 [2005 historical Pangola service event denominator](../research/operations/PG_DLD2005_R4824_SERVICE_EVENT_DENOMINATOR_SCOPE_2026-12-30.md), no sales or unique participant inference.

- 2026-12-30 [2005 historical buyer preference scope](../research/operations/PG_DLD2005_R4824_BUYER_PREFERENCE_SCOPE_2026-12-30.md), unlike bases, no current quote.

- 2026-12-30 [2005 historical sales ratio scope](../research/operations/PG_DLD2005_R4824_SALES_RATIO_SCOPE_2026-12-30.md), not actual unit price or matched sale.

- 2026-12-30 [2005 historical ranked grower constraints](../research/operations/PG_DLD2005_R4824_RANKED_CONSTRAINT_SCOPE_2026-12-30.md), no prevalence or current market.

- 2026-12-30 [2005 historical before/after denominator](../research/operations/PG_DLD2005_R4824_BEFORE_AFTER_DENOMINATOR_SCOPE_2026-12-30.md), no causal or paired inference.

- 2026-12-30 [R4824 occupation and entry denominator scope](../research/operations/PG_DLD2005_R4824_OCCUPATION_ENTRY_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [R4824 planted-area denominator scope](../research/operations/PG_DLD2005_R4824_AREA_DENOMINATOR_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [R4824 yield class scope](../research/operations/PG_DLD2005_R4824_YIELD_CLASS_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [R4824 zero marginal overlap scope](../research/operations/PG_DLD2005_R4824_ZERO_MARGINAL_OVERLAP_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [DLD2018 Sakon Nakhon dry-output scope](../research/operations/PG_DLD2018_SAKON_NAKHON_DRY_YIELD_ABSTRACT_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [DLD2018 soil carbon stock scope](../research/operations/PG_DLD2018_SAKON_NAKHON_CARBON_STOCK_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [DLD2018 density period and units](../research/operations/PG_DLD2018_SAKON_NAKHON_DENSITY_PERIOD_UNIT_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [DLD2018 carbon aggregate reconstruction limit](../research/operations/PG_DLD2018_SAKON_NAKHON_CARBON_AGGREGATE_LIMIT_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan historical Pangola production share](../research/operations/PG_TAIWAN2014_PANGOLA_PRODUCTION_SHARE_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2007 district rounding scope](../research/operations/PG_TAIWAN2007_PANGOLA_DISTRICT_ROUNDING_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2015 producer valuation scope](../research/operations/PG_TAIWAN2015_PANGOLA_PRODUCER_VALUE_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2024 historical valuation basis](../research/operations/PG_TAIWAN2024_PANGOLA_VALUATION_BASIS_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2015 valuation revision in 2016/17](../research/operations/PG_TAIWAN2016_PANGOLA_2015_REVISION_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan revised valuation bridge 2015–2024](../research/operations/PG_TAIWAN2015_2024_REVISED_VALUATION_BRIDGE_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2023 historical valuation gap closure](../research/operations/PG_TAIWAN2023_PANGOLA_VALUATION_GAP_CLOSURE_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2022–23 valuation decomposition](../research/operations/PG_TAIWAN2022_2023_PANGOLA_VALUE_DECOMPOSITION_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [TLRI 2010–11 machinery energy scope](../research/operations/PG_TLRI2011_PANGOLA_MACHINERY_ENERGY_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Taiwan 2024 dryer fuel denominator scope](../research/operations/PG_CHEN2024_PANGOLA_DRYER_FUEL_DENOMINATOR_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Chen2024 pooled fuel denominator](../research/operations/PG_CHEN2024_PANGOLA_DRYER_WEIGHTED_FUEL_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Chen2024 incomplete batch fuel-cost scope](../research/operations/PG_CHEN2024_PANGOLA_DRYER_INCOMPLETE_COST_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Chen2024 conditional dry-mass denominator](../research/operations/PG_CHEN2024_PANGOLA_DRYER_DRY_MASS_DENOMINATOR_SCOPE_2026-12-30.md), historical only.

- 2026-12-30 [Chen2024 dry mass change scope](../research/operations/PG_CHEN2024_PANGOLA_DRYER_DRY_MASS_CHANGE_SCOPE_2026-12-30.md), historical only.
