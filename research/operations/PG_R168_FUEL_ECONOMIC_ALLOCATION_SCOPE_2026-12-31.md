# PG-BIOMASS-FUEL-R168 — เครดิตผลผลิตร่วมและขอบเขตบัญชี LCA ทำให้เครื่องหมายเปลี่ยน

Research-owner: Kanutsanan Pongpanna · R168 · evidence-only
Parent: b5261129cc40a0359426fed5ed29f24fc26facf8

## Source / สิทธิ์
Sreekumar A, Shastri Y, Wadekar P, Patil M, Lali A (online 2019; issue 2020) Clean Technologies and Environmental Policy 22:409–422. [Source](https://link.springer.com/article/10.1007/s10098-019-01791-0); [DOI](https://doi.org/10.1007/s10098-019-01791-0). Subscription preview author's abstract, reuse license not confirmed; facts and new calculations only.

## ขอบเขตหลักฐาน
India rice-straw ethanol cradle-to-gate model. Economic allocation GWP2.82kgCO2e/L, hydroelectricity scenario .07, added benefits −.392, alternative no-allocation/system expansion 3.35. Electricity share86%; source water-use lower bound507.4L/L. Not Pangola or gasoline/diesel.

## คำนวณตรวจซ้ำ
Inputs: `{"economic":2.82,"electricity_share":0.86,"hydropower":0.07,"additional_benefits":-0.392,"system_expansion":3.35}`

Results: `{"electricity_attributed":2.4252,"not_electricity_residual":0.39480000000000004,"hydropower_gap":2.75,"system_expansion_gap":0.5300000000000002,"additional_benefits_gap":3.2119999999999997}`

## Negative control / ข้อจำกัด
Replacing electricity with zero modeled impact alone would leave .3948, not .07; source scenarios differ/rounding, cannot identify marginal cause or add benefits a second time. No current price or finished-product LCA.

## Next / handoff
Obtain full allocation, coproduct and uncertainty boundaries; seek independent finished fuel LCA.

Accepted endpoints: `{"qualified_gasoline":null,"qualified_diesel":null,"pangola_lca":null}`; comparison only. Abhidhamma methodological distinction between observed conditions and inference; no empirical doctrine claim. Independent stream, no double count.
