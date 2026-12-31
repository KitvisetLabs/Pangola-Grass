# PG-BIOMASS-FUEL-R173 — ความไวราคาวัตถุดิบต่อผล LCA เป็นคนละแกนกับต้นทุน

Research-owner: Kanutsanan Pongpanna · R173 · evidence-only
Parent: 45ce38e5fa393be53d1a8b610442b59b77913c36

## Source / สิทธิ์
Soam S, Kapoor M, Kumar R, Börjesson P, Gupta RP, Tuli DK (2016) Applied Energy184:353–364 new source-specific sensitivity follow-up to earlier PG R126. [Source](https://portal.research.lu.se/en/publications/global-warming-potential-and-energy-analysis-of-second-generation/); [DOI](https://doi.org/10.1016/j.apenergy.2016.10.034); [Additional source](https://www.sciencedirect.com/science/article/abs/pii/S0306261916314738). Author abstract on academic institution/publisher; reuse license unknown, new factual sensitivity arithmetic only.

## ขอบเขตหลักฐาน
India rice straw ethanol LCA author abstract price sensitivity: +12.5% rice straw price from base corresponds to +2.3% GHG. Scenario-specific model allocation sensitivity, not marginal physical emission from price alone. New sensitivity comparison, same source as earlier R126, not independent replication. No operations.

## คำนวณตรวจซ้ำ
Inputs: `{"source_price_change_pct":12.5,"source_GHG_change_pct":2.3}`

Results: `{"conditional_finite_ratio":0.184,"synthetic_base_price_index":100,"synthetic_changed_price_index":112.5,"synthetic_changed_GHG_index":102.3}`

## Negative control / ข้อจำกัด
Finite normalized sensitivity .184 is not elasticity proven over range; cannot extrapolate by doubling or compounding without model. Price-only difference under fixed physical inventory could yield unchanged emission, depending on allocation; no actual finished fuel or Pangola price/impact.

## Next / handoff
Validate price-related allocation basis and full model, independently compare finished fuel classes.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_lca":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
