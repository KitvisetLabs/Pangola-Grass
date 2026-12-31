# PG-BIOMASS-FUEL-R165 — การเปรียบเทียบ LCA ต้องล็อกตัวหารและชนิดเชื้อเพลิง

Research-owner: Kanutsanan Pongpanna · R165 · evidence-only
Parent: 2a94fa535e84b38a906820a3f84413b6facc2b53

## Source / สิทธิ์
Chang FC, Lin LD, Ko CH, Hsieh HC, Yang BY, Chen WH, Hwang WS (2017) Journal of Cleaner Production 143:973–979. [DOI](https://doi.org/10.1016/j.jclepro.2016.12.024); [source](https://scholars.lib.ntu.edu.tw/entities/publication/40d91469-2a5b-44c1-83d1-d52d2c95700a). © 2016 Elsevier; university bibliographic abstract and publisher abstract; reuse license not confirmed, no copied tables.

## ขอบเขตหลักฐาน
Taiwan LCA rice straw/Napier/Eucalyptus ethanol feedstocks. Abstract weight-based environmental burden reported 47% and 28% lower than rice respectively; ranking differs for acreage and ethanol-yield units.

## คำนวณตรวจซ้ำ
Inputs: `{"rice_normalized":100,"napier_reduction_pct":47,"eucalyptus_reduction_pct":28}`

Results: `{"napier_weight_index":53,"eucalyptus_weight_index":72,"conditional_ratio":0.7361111111111112,"delta_index":19}`

## Negative control / ข้อจำกัด
Synthetic per-weight index 53 with area yield multiplier 2 gives 106 versus reference 100, demonstrating possible ranking reversal; no actual study area yield inferred. Ethanol and pellet/pulp products are not gasoline/diesel and Napier is not Pangola.

## Next / handoff
Find source table functional units and direct finished-product gasoline/diesel lifecycle data including signed coproduct boundaries; no production or equipment instructions.

Accepted endpoints: `{"pangola_finished_gasoline":null,"pangola_finished_diesel":null,"qualified_lca":null}`; research comparison only, no measured local outcome. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrinal claim. Independent stream, no double count.
