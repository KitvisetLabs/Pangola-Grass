# PG-BIOMASS-FUEL-R167 — ต้นทุนและเครดิต LCA ของเอทานอลขึ้นกับการใช้ที่ดิน

Research-owner: Kanutsanan Pongpanna · R167 · evidence-only
Parent: a3fa50091c5df32093ed27a53ac3aafa420513e3

## Source / สิทธิ์
Orikiasa T, Roy P, Tokuyasu K, Park JY, Ike M, Kondo M, Arai-Sanoh Y, Nakamura N, Koide S, Shiina T (2015) Engineering in Agriculture, Environment and Food 8:161–168 (publisher author spelling retained). [Source](https://www.jstage.jst.go.jp/article/eaef/8/3/8_161/_article/-char/en); [DOI](https://doi.org/10.1016/j.eaef.2015.01.007). J-STAGE free access, copyright 2015 Asian Agricultural and Biological Engineering Association; reuse license not confirmed; no diagrams or procedures.

## ขอบเขตหลักฐาน
Japan Leafstar/common rice straw ethanol lifecycle study. Three scenarios A/B/C published percentage CO2 reduction 59/42/−3.5, NER 2.7/2.1/1.0, modeled costs 102/134/151 Yen/L. Authors report reduction decreases with land-use-change consideration; overlapping authors Roy2012 prior study, not independent replication.

## คำนวณตรวจซ้ำ
Inputs: `{"reduction_A":59,"reduction_B":42,"reduction_C":-3.5,"cost_A":102,"cost_B":134,"cost_C":151}`

Results: `{"remaining_A":41,"remaining_B":58,"remaining_C":103.5,"cost_C_minus_A":49,"cost_C_over_A":1.4803921568627452}`

## Negative control / ข้อจำกัด
Synthetic land-use penalty of 60 index points makes A 101 (not source measured), demonstrating reduction not robust to unmodeled boundary. Historical model Yen/L ethanol not modern gasoline/diesel price or Pangola.

## Next / handoff
Acquire matched functional units and land-use scenarios in source table; compare independently finished fuel class LCA.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_LCA":null}`; comparison only. Abhidhamma methodological distinction between observed conditions and inference; no empirical doctrine claim. Independent stream, no double count.
