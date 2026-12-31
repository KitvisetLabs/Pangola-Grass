# PG-AIR-N-R167 — N ที่อยู่ในจุลินทรีย์ไม่เท่ากับ N ที่พืชได้รับ

Research-owner: Kanutsanan Pongpanna · R167 · evidence-only
Parent: a3fa50091c5df32093ed27a53ac3aafa420513e3

## Source / สิทธิ์
Deng S, Yang Y, Zheng H et al. (2026) Plant and Soil 526:145–161, published 27 Aug 2026. [Source](https://link.springer.com/article/10.1007/s11104-026-08859-z); [DOI](https://doi.org/10.1007/s11104-026-08859-z). Publisher subscription preview author abstract; dataset on request, not obtained. Rights not verified, facts only.

## ขอบเขตหลักฐาน
Dried Azolla in rice study, source reports 15N tracer indicates longer persistence and greater allocation to microbial pool than urea-derived N. Numeric pool values absent in abstract; not direct air-source fixation quantification.

## คำนวณตรวจซ้ำ
Inputs: `{"synthetic_tracer_total":100,"synthetic_A_plant":25,"synthetic_A_microbes":40,"synthetic_B_plant":35,"synthetic_B_microbes":10}`

Results: `{"synthetic_A_other":35,"synthetic_B_other":55,"synthetic_microbe_delta":30,"synthetic_plant_delta":-10}`

## Negative control / ข้อจำกัด
Constructed integer allocation demonstrates greater microbial retention can coexist with lower recipient plant uptake. No source numerical reconstruction, no evidence this occurred in study; actual uptake and microbial fractions unknown.

## Next / handoff
Locate licensed numeric dataset and distinguish original atmospheric provenance from labelled material transfer and microbial versus crop pools.

Accepted endpoints: `{"air_N_delivered":null,"crop_uptake":null,"qualified_fertilizer":null}`; comparison only. Abhidhamma methodological distinction between observed conditions and inference; no empirical doctrine claim. Independent stream, no double count.
