# PG-BIOMASS-FUEL-R169 — เปรียบเทียบผลกระทบต่อ L เอทานอลและพลังงานสะสมแยกกัน

Research-owner: Kanutsanan Pongpanna · R169 · evidence-only
Parent: c1a7a8cb6db85f90bc877a35f9d6644311984f2f

## Source / สิทธิ์
Patel K, Singh SK (2024) Environmental Science and Pollution Research 31:51431–51446. [Source](https://link.springer.com/article/10.1007/s11356-024-34612-z); [DOI](https://doi.org/10.1007/s11356-024-34612-z). Subscription preview original abstract, reuse license not confirmed; factual paraphrase and arithmetic only.

## ขอบเขตหลักฐาน
Rice straw vs municipal waste cradle-to-gate bioethanol study, functional unit1L. GWP2.1 vs4.4kg CO2e and cumulative energy18.6 vs71.5MJ. Same authors as R148 different DOI; no independence claim. No operational details.

## คำนวณตรวจซ้ำ
Inputs: `{"rice_GWP":2.1,"municipal_GWP":4.4,"rice_CED":18.6,"municipal_CED":71.5}`

Results: `{"GWP_ratio":0.47727272727272724,"CED_ratio":0.2601398601398602,"GWP_gap":2.3000000000000003,"CED_gap":52.9}`

## Negative control / ข้อจำกัด
GWP/CED are distinct dimensions. Their quotient 2.1/18.6 ≈.1129 does not measure grid carbon intensity, because GWP includes other sources and energy categories. No finished gasoline/diesel or Pangola evidence.

## Next / handoff
Check allocation boundaries and local product-specific evidence, no process or fuel manufacturing.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_LCA":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
