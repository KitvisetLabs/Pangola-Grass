# PG-BIOMASS-FUEL-R171 — ต้นทุนแบบจำลองปัจจุบันและฉากอนาคตแยกกัน

Research-owner: Kanutsanan Pongpanna · R171 · evidence-only
Parent: f1d3df9bd3a570d9b65ef45496779816d68475f9

## Source / สิทธิ์
Diep NQ, Sakanishi K, Nakagoshi N, Fujimoto S, Minowa T (2015) Renewable Energy 74:456–463. [Source](https://www.sciencedirect.com/science/article/abs/pii/S0960148114005217); [DOI](https://doi.org/10.1016/j.renene.2014.08.051). Publisher indexed original author abstract, reuse rights unknown. Facts only; no operation or equipment details.

## ขอบเขตหลักฐาน
Mekong Delta historical rice straw ethanol study; modeled production costs1.19USD/L reference and .45USD/L future scenario; delivered feedstock range20.5–65.4USD/dry tonne. Not current quote or actual plant output; publication classified Review on publisher page but contains original modeled economic analysis (abstract).

## คำนวณตรวจซ้ำ
Inputs: `{"reference_USD_L":1.19,"future_USD_L":0.45,"low_straw_USD_t":20.5,"high_straw_USD_t":65.4}`

Results: `{"scenario_gap":0.74,"relative_scenario_reduction":0.6218487394957983,"feedstock_range":44.900000000000006,"feedstock_ratio":3.1902439024390246}`

## Negative control / ข้อจำกัด
Scenario cost gap not realized profit. Feedstock delivery costs are per dry tonne, cannot directly subtract from USD/L or transfer to dried Pangola. No finished gasoline/diesel quality evidence.

## Next / handoff
Acquire source model boundaries and independent product-specific LCA/economics.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_lca":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
