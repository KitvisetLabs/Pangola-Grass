# PG-BIOMASS-FUEL-R172 — ผลผลิตพลังงานและเครดิตหลีกเลี่ยงการเผาแยกตามชนิดผลิตภัณฑ์

Research-owner: Kanutsanan Pongpanna · R172 · evidence-only
Parent: f0581678807f29372e8773a6d483c6378da91024

## Source / สิทธิ์
Trivedi A, Verma AR, Kaur S, Jha B, Vijay V, Chandra R, Vijay VK, Subbarao PMV, Tiwari R, Hariprasad P, Prasad R (2017) Energy127:310–317. [Source](https://www.sciencedirect.com/science/article/pii/S0360544217305315); [DOI](https://doi.org/10.1016/j.energy.2017.03.138); [Additional bibliographic source](https://hero.epa.gov/reference/3867235/). Indexed publisher original abstract and EPA author-abstract record; 2017 Elsevier all rights reserved, facts only.

## ขอบเขตหลักฐาน
Punjab paddy straw bioenergy case study. Biomethane vs ethanol energy8.0/5.6GJ/t, avoided net GWP2750/2549kgCO2e/t; pellet2459kgCO2e/t. Publisher notes ethanol evidence derived from literature vs measured data for other scenarios; no fuel manufacturing, operating detail or equipment.

## คำนวณตรวจซ้ำ
Inputs: `{"methane_energy":8,"ethanol_energy":5.6,"methane_avoided":2750,"ethanol_avoided":2549,"pellet_avoided":2459}`

Results: `{"ethanol_energy_ratio":0.7,"ethanol_avoided_ratio":0.9269090909090909,"methane_minus_ethanol_avoided":201,"ethanol_minus_pellet_avoided":90,"conditional_ethanol_avoided_per_energy":455.17857142857144}`

## Negative control / ข้อจำกัด
Avoided GWP per energy is conditional ratio of study endpoints, not actual fuel carbon intensity. Separate avoided-burning scenario, product classes, literature-based vs measured evidence; no actual Pangola gasoline/diesel.

## Next / handoff
Find direct finished fuel lifecycle evidence with independently validated counterfactual and coproduct boundaries.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_lca":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
