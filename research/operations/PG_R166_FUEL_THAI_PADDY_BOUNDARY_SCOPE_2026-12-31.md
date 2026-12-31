# PG-BIOMASS-FUEL-R166 — ต้นทางนาข้าวกับปลายทางเชื้อเพลิงไม่ใช้ตัวหารเดียวกัน

Research-owner: Kanutsanan Pongpanna · R166 · evidence-only
Parent: af7077326746e8b3537012322616c19beba554b6

## Source / สิทธิ์
Yodkhum S, Sampattagul S, Gheewala SH (2018) Environmental Science and Pollution Research 25:17654–17664. [Source](https://pubmed.ncbi.nlm.nih.gov/29667059/); [DOI](https://doi.org/10.1007/s11356-018-1961-y). Original author abstract, source reuse license not verified; factual derivation only.

## ขอบเขตหลักฐาน
Chiang Mai cooperative 2016 cradle-to-farm-gate LCA: 0.64kg CO2-eq/kg paddy, 1.80MJ/kg paddy and 0.42g PM10-eq/kg paddy. Study compares straw management incl burning, incorporation and electricity; no finished fuel measurements.

## คำนวณตรวจซ้ำ
Inputs: `{"ghg_per_kg_paddy":0.64,"mj_per_kg_paddy":1.8,"pm_g_per_kg_paddy":0.42,"synthetic_paddy_kg":1000}`

Results: `{"ghg_per_1000kg":640,"energy_MJ_per_1000kg":1800,"PM10_kg_per_1000kg":0.42}`

## Negative control / ข้อจำกัด
Synthetic allocation example: 640kg ×0.1 /500kg hypothetical straw=.128kg/kg straw vs ×0.2=.256, not study data. Paddy crop inventory cannot be assigned to Pangola or finished fuel without allocation and fuel product-specific boundaries.

## Next / handoff
Retrieve management scenario results and full functional units; seek finished-fuel independently verified product LCA.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"actual_pangola_LCA":null}`; research comparison only. Abhidhamma methodological distinction between observed conditions and inference, not empirical doctrine claim. Independent stream, no double count.
