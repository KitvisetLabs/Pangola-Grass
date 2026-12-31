# PG-BIOMASS-FUEL-R170 — ตัวจัดสรรผลกระทบเศษวัสดุตามมูลค่าทางเศรษฐกิจ

Research-owner: Kanutsanan Pongpanna · R170 · evidence-only
Parent: cde3401f5f4c79f57dd8973fcd36542356a6d40b

## Source / สิทธิ์
Strobel P, Bezama A, Gheewala SH, Thrän D (2025) Energy Conversion and Management:X 27:101095, Table3. [Source](https://www.sciencedirect.com/science/article/pii/S2590174525002272); [DOI](https://doi.org/10.1016/j.ecmx.2025.101095). Primary publisher article marked open access under Creative Commons, exact variant not verified here; factual arithmetic only.

## ขอบเขตหลักฐาน
Thailand mixed agricultural residues ethanol LCA. Specific new accounting comparison Table3 rice straw allocation .051 vs sugarcane tops/leaves .036 and palm fronds .243. If shared source with earlier PG R127, this is new table-specific denominator evidence, not replication. No operational detail.

## คำนวณตรวจซ้ำ
Inputs: `{"rice_allocation":0.051,"sugarcane_allocation":0.036,"palm_allocation":0.243,"synthetic_each_crop_impact":1000}`

Results: `{"rice_allocated":51,"sugarcane_allocated":36,"palm_allocated":243,"rice_to_sugarcane_factor":1.4166666666666667,"palm_to_rice_factor":4.764705882352941}`

## Negative control / ข้อจำกัด
Equal crop burden is synthetic; rankings can reverse if base totals differ, e.g. rice 500 vs sugarcane1000 gives25.5vs36. Factors are product-value shares, not universal physical emissions, not actual gasoline/diesel/Pangola LCA.

## Next / handoff
Retrieve matched crop burden and price-year provenance; compare direct finished-fuel LCA without assuming co-product allocations.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_lca":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
