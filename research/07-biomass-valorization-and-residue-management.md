# การเพิ่มมูลค่าชีวมวลหญ้าแพงโกล่า เชื้อเพลิงชีวภาพ และการจัดการเศษวัสดุเพื่อลดการเผา

- สถานะ: กรอบวิจัยและคัดกรองเทคโนโลยี
- ฉบับ: 1.0
- วันที่: 28 ธันวาคม 2026

## 1. เป้าหมาย

ศึกษาการใช้หญ้าแพงโกล่าเป็นวัตถุดิบหลักหรือวัตถุดิบร่วมในระบบชีวอุตสาหกรรม โดยรับเศษวัสดุการเกษตรและป่าไม้ที่เหมาะสม เช่น ฟาง ใบ/ยอดอ้อย ซังข้าวโพด และเศษไม้ เพื่อสร้างตลาดให้การเก็บรวบรวมชีวมวลเป็นทางเลือกแทนการเผาในที่โล่ง

เป้าหมายที่ต้องวัด: ปริมาณชีวมวลแห้งที่เก็บแทนการเผา, ต้นทุนรวบรวม/ขนส่ง, พลังงานสุทธิ, ผลิตภัณฑ์ที่ได้, การปล่อยมลพิษตลอดวัฏจักรชีวิต และผลต่ออินทรียวัตถุ/ธาตุอาหารในดิน

## 2. แยกเส้นทางเทคโนโลยีให้ถูกต้อง

### A. Fast pyrolysis

ชีวมวลแห้งถูกให้ความร้อนในสภาวะออกซิเจนจำกัด/ไม่มีออกซิเจนอย่างรวดเร็ว เกิดผลิตภัณฑ์หลัก ได้แก่ ของเหลวควบแน่น (pyrolysis oil), biochar/char และก๊าซที่ไม่ควบแน่น น้ำมันไพโรไลซิสไม่ใช่เบนซินหรือดีเซลสำเร็จรูปโดยตรง มีน้ำ ออกซิเจน และสารประกอบหลากหลาย จึงต้องประเมินการเก็บรักษา การกัดกร่อน ความเสถียร และการปรับปรุงคุณภาพก่อนใช้เป็นเชื้อเพลิงหรือสารเคมี

KIT ระบุ fast pyrolysis โดยทั่วไปที่ราว 500°C ในระบบวิจัยของตน และได้ condensates, biochar และ fuel gas: https://www.elab.kit.edu/english/cclab-biomass-pyrolysis.php

### B. Gasification และ synthesis

Gasification เปลี่ยนชีวมวลหรือ biosyncrude ให้เป็น syngas ซึ่งมี CO และ H2 เป็นองค์ประกอบสำคัญ จากนั้นต้องทำความสะอาด/ปรับอัตราส่วนก๊าซ ก่อนสังเคราะห์เป็นเมทานอล DME หรือไฮโดรคาร์บอนด้วยกระบวนการเร่งปฏิกิริยา เช่น Fischer–Tropsch ตามการออกแบบโรงงาน

กรณีศึกษา KIT bioliq ใช้ fast pyrolysis เพื่อทำ intermediate ที่มีความหนาแน่นพลังงานสูง ต่อด้วย gasification ที่อุณหภูมิสูงกว่า 1,200°C, gas cleaning/conditioning และ fuel synthesis ไม่ใช่การกลั่นไอชีวมวลดิบให้เป็นน้ำมันรถยนต์โดยตรง:
- https://www.iai.kit.edu/english/4088_1152.php
- https://www.bioliq.de/english/212.php
- IEA Bioenergy report: https://www.ieabioenergy.com/blog/publications/gasification-applications-in-existing-infrastructures-for-the-production-of-sustainable-value-added-products/

### C. Heat and power

การใช้ producer gas หรือ syngas เพื่อผลิตความร้อน/ไฟฟ้าเป็นอีกเส้นทางหนึ่ง ต้องมี gas cleaning, burner/engine ที่ออกแบบเฉพาะ และระบบควบคุม CO/ฝุ่น/ทาร์ ไม่ใช่ก๊าซ LPG และไม่ควรอัดเก็บในถังแรงดันดัดแปลง

## 3. ความร้อน 3,000°C ไม่ใช่ข้อกำหนดทั่วไป

ไม่ควรกำหนดอุณหภูมิ 3,000°C เป็นเป้าหมายโดยไม่มีเหตุผลจากสมดุลพลังงานและเคมีของกระบวนการ อุณหภูมิสูงมากอาจเพิ่มภาระพลังงาน วัสดุทนไฟ และความซับซ้อน ระบบแต่ละขั้นต้องเลือกอุณหภูมิตามปฏิกิริยาและเทคโนโลยีที่ใช้

## 4. ยูเรียและปุ๋ยไนโตรเจน

Syngas ไม่สามารถส่งเข้าผลิตยูเรียโดยตรง ยูเรียต้องใช้ NH3 และ CO2; แอมโมเนียต้องใช้ H2 และ N2 ผ่านกระบวนการสังเคราะห์ที่เหมาะสม ดังนั้นหากต้องการเชื่อมโรงงานชีวมวลกับปุ๋ย ต้องออกแบบระบบแยกก๊าซ ทำความสะอาด และผลิตไฮโดรเจน/แอมโมเนียเป็นสายกระบวนการเฉพาะ พร้อมประเมินต้นทุนและคาร์บอน

อีกหัวข้อหนึ่งคือ plasma nitrogen fixation หรือ plasma-activated water ซึ่งสร้างสารไนโตรเจนออกซิไดซ์ในน้ำได้ในงานวิจัย แต่ต้องประเมิน kWh/kg-N, ความเข้มข้น nitrate/nitrite, pH, ozone/NOx, ความปลอดภัย และผลต่อพืชก่อนสรุปว่าแข่งขันกับปุ๋ยเชิงพาณิชย์ได้

แหล่งทบทวนอุปกรณ์ PAW: https://www.sciencedirect.com/science/article/pii/S2452223624000993

## 5. การออกแบบระบบรวบรวมชีวมวลโดยไม่ทำลายดิน

การสร้างตลาดรับซื้อชีวมวลอาจลดแรงจูงใจในการเผา แต่ไม่ควรเก็บเศษวัสดุออกจากแปลงทั้งหมด FAO อธิบายว่าเศษพืชที่จัดการเหมาะสมช่วยเพิ่มอินทรียวัตถุ กักเก็บคาร์บอน เพิ่มการซึมน้ำ ลดการชะล้างพังทลาย และช่วยรักษาความชื้นในดิน: https://www.fao.org/4/a0100e/a0100e07.htm

จึงต้องกำหนดอัตราเก็บเกี่ยวเศษวัสดุอย่างยั่งยืนตามชนิดดิน ความลาดชัน ระบบปลูก ผลผลิต และการคืนธาตุอาหาร อาจเก็บเฉพาะส่วนเกินหรือเศษที่ไม่จำเป็นต่อการคลุมดิน พร้อมคืนเถ้าหรือ biochar เมื่อผ่านการตรวจคุณภาพและความปลอดภัย

## 6. โครงสร้างโรงงานแบบเป็นระยะ

1. **ศูนย์รวบรวม/เตรียมชีวมวล:** ชั่ง วัดความชื้น คัดสิ่งปนเปื้อน สับ/บด และทำให้แห้ง
2. **โรงงานต้นแบบ:** ทดลอง pyrolysis ขนาดเล็กพร้อมวัดสมดุลมวลและพลังงาน วิเคราะห์ของเหลว char และก๊าซ
3. **สายปรับปรุงคุณภาพ:** ทดลอง upgrading หรือ gasification/syngas cleaning ตามผลวิเคราะห์
4. **โรงงานเชิงพาณิชย์:** ลงทุนเมื่อมี feedstock contracts, product offtake, permit, LCA และ feasibility ที่ตรวจสอบได้

ไม่ควรเริ่มจากโรงงานผลิตดีเซล/เบนซินเต็มรูปแบบก่อนพิสูจน์คุณภาพวัตถุดิบ ผลได้ พลังงาน และตลาดผลิตภัณฑ์

## 7. ชุดข้อมูลที่ต้องเก็บ

ต่อหนึ่งล็อตชีวมวล:
- ชนิดวัตถุดิบ แหล่งที่มา วันเก็บเกี่ยว/รวบรวม
- น้ำหนักสด ความชื้น wet basis และน้ำหนัก DM
- เถ้า ค่าความร้อน HHV/LHV และองค์ประกอบธาตุ C/H/N/S/Cl
- ขนาดอนุภาค ความหนาแน่นรวม และสิ่งปนเปื้อน
- ระยะทาง/รูปแบบขนส่งและต้นทุน
- ผลได้ผลิตภัณฑ์ต่อ kg DM: bio-oil, biochar, gas
- องค์ประกอบผลิตภัณฑ์ คุณสมบัติ การปนเปื้อน
- พลังงานไฟฟ้า/ความร้อน/เชื้อเพลิงที่ใช้และกู้คืน
- emissions, wastewater, ash disposal, safety incidents
- ต้นทุนต่อหน่วยผลิตภัณฑ์และราคาขายที่มีหลักฐาน

## 8. กรอบทดลองเริ่มต้น

ศึกษาความเป็นไปได้ของต้นแบบ 1 ตัน DM/วันเป็นเพียงขนาดสำหรับทำแบบจำลอง ไม่ใช่ข้อเสนอให้ก่อสร้างทันที ก่อนออกแบบต้องเก็บข้อมูลวัตถุดิบหลายฤดูกาลและทดสอบในห้องปฏิบัติการ/หน่วยทดลองที่ได้รับอนุญาต

ตัวชี้วัด:
- kg bio-oil / tonne DM
- kg biochar / tonne DM
- Nm3 gas / tonne DM และองค์ประกอบก๊าซ
- net energy efficiency
- kWh และ MJ heat / tonne DM
- บาท/ลิตรหรือบาท/GJ ผลิตภัณฑ์
- CO2e ต่อหน่วยผลิตภัณฑ์
- ตันเศษวัสดุที่เก็บแทนการเผา โดยมีหลักฐานเทียบฐานก่อนโครงการ

## 9. ข้อควรระวัง

- ไม่ใช้อุปกรณ์ gasifier แบบถังง่าย ๆ เป็นระบบผลิตเชื้อเพลิงเหลวหรือระบบก๊าซปลอดภัยโดยไม่ผ่านวิศวกรรม
- CO เป็นพิษร้ายแรง; NOx, tar, ฝุ่น และไอระเหยต้องมีระบบควบคุม
- ห้ามอัด producer gas ลงถังดัดแปลงหรือทดลองในพื้นที่ปิด
- น้ำมันไพโรไลซิสและ biochar ต้องตรวจองค์ประกอบ/สารปนเปื้อนก่อนใช้
- ไม่อ้างว่า biochar กลายเป็น graphene โดยตรง; ต้องมีขั้นสังเคราะห์และตรวจโครงสร้าง
- ประเมิน LCA ทั้งระบบ รวมการเก็บเกี่ยว ขนส่ง พลังงานเสริม และการเปลี่ยนแปลงคาร์บอนในดิน

## 10. แหล่งอ้างอิง

1. KIT Energy Lab, Fast Pyrolysis for Biomass Conversion: https://www.elab.kit.edu/english/cclab-biomass-pyrolysis.php
2. KIT bioliq project: https://www.iai.kit.edu/english/4088_1152.php
3. bioliq FAQs: https://www.bioliq.de/english/212.php
4. IEA Bioenergy Task 33, Gasification applications (2022): https://www.ieabioenergy.com/blog/publications/gasification-applications-in-existing-infrastructures-for-the-production-of-sustainable-value-added-products/
5. FAO, The importance of soil organic matter: https://www.fao.org/4/a0100e/a0100e07.htm
6. Review of plasma-treated water for nitrate-based nitrogen fertilizer: https://www.sciencedirect.com/science/article/pii/S2452223624000993

---
เอกสารนี้เป็นกรอบวิจัย ไม่ใช่การรับรองความพร้อมเชิงพาณิชย์ของเทคโนโลยีใด

## 16:10 opportunity-cost and source boundary
[Soil/AWG residue audit](operations/PG_RESIDUE_SOIL_AWG_OPPORTUNITY_GATE_2026-12-29.md) preserves historical surface carbon decline despite positive aggregate and separates feed/soil return before hypothetical material allocation; no local sorbent or actual residue diversion proof.

## Second 16:10 independent primary evidence
[Organic grazing source audit](operations/PG_ORGANIC_GRAZING_PRIMARY_CONDITION_AUDIT_2026-12-29.md) distinct upland study, period/units/source contradictions and soil C non-significance; cannot transfer to residue diversion or material proof.

[Historical harvest denominator audit](operations/PG_CUT_N_1999_SOURCE_CONSISTENCY_2026-12-29.md) does not support current residue availability or allocation.

[Historical quantity-quality contrast](operations/PG_CUT_HEIGHT_1998_YIELD_QUALITY_CONTRAST_2026-12-29.md) does not establish current residue or feed allocation.

[Historical N type/time contrast](operations/PG_N_SOURCE_IV_1999_TIMING_COUNTEREXAMPLE_2026-12-29.md) cannot establish current residue or feed availability.

[Historical on-farm nutrient denominator](operations/PG_ONFARM_2009_NUTRIENT_DENOMINATOR_AUDIT_2026-12-29.md) does not establish current residue, soil return or free inputs.

[Historical sulfur/N balance](operations/PG_SULFUR_2007_N_BALANCE_PRIMARY_AUDIT_2026-12-29.md) no current residue or quality proof.

[Historical hay moisture basis](operations/PG_SEASON_HAY_2010_DRY_MATTER_BASIS_AUDIT_2026-12-29.md) not evidence for current residue availability.

[Historical group economics](operations/PG_DLD_2010_NET_INCOME_SOURCE_AUDIT_2026-12-29.md) no free inputs or current residue value assumed.

[Market intake gate](operations/PG_MARKET_EVIDENCE_INTAKE_FIXTURE_2026-12-29.md) no current residue buyer evidence.

[Historical quality proxy limits](operations/PG_DLD_2010_CLUSTER_PROXY_LIMITS_2026-12-29.md) no residue/current feed claim.

[Reciprocal water budget stress](operations/PG_AWG_DLD_2024_PAID_WATER_BUDGET_STRESS_2026-12-29.md) no free inputs or current material/water performance.

[Historical NIRS source consistency](operations/PG_DLD_2010_NIRS_CALIBRATION_SOURCE_AUDIT_2026-12-29.md) no current material/quality proof.

[Thai SWP survey](operations/PG_THAI_SWP_2025_WTP_DENOMINATOR_AUDIT_2026-12-29.md) no free inputs or actual water/material value.

[Loei 2026 two-cut scope](operations/PG_LOEI_2026_TWO_CUT_SCOPE_AUDIT_2026-12-29.md) no current residue/feed proof.

[Historical enteric methane denominator](operations/PG_CHOBTANG_2012_METHANE_DENOMINATOR_AUDIT_2026-12-29.md) not biogas yield or carbon credit.

[R5017 2007: six local historical arithmetic checks; ADF narrative63.04 vs table63.40; daily energy closure11.23 Mcal, intake denominator unresolved. No actual feed/market.](operations/PG_R5017_ENERGY_BASIS_AUDIT_2026-12-29.md)

[DLD 2014 project 56(1)-0214-016: six historical source tests, methane denomination and English/Thai energy-retention treatment discrepancy; no actual feed/price/carbon claim.](operations/PG_DLD2014_METHANE_SCOPE_CONTRADICTION_2026-12-29.md)


## R121 evidence scope
- [Air-derived nitrogen: dry-mass and origin audit](operations/PG_R121_AIR_N_AZOLLA_ORIGIN_SCOPE_2026-12-31.md)
- [Rice-straw product-class audit](operations/PG_R121_BIOMASS_FUEL_PRODUCT_SCOPE_2026-12-31.md)
No actual usable fertilizer or finished fuel established.


## R122
- [R122 PG-AIR-N](operations/PG_R122_AIR_N_TRACER_PARTITION_SCOPE_2026-12-31.md)
- [R122 PG-BIOMASS-FUEL](operations/PG_R122_FUEL_DME_LCA_BASELINE_SCOPE_2026-12-31.md)


## R123
- [R123 PG-AIR-N](operations/PG_R123_AIR_N_CULTIVAR_TRACER_SCOPE_2026-12-31.md)
- [R123 PG-BIOMASS-FUEL](operations/PG_R123_FUEL_STRAW_PROFITABLE_POTENTIAL_SCOPE_2026-12-31.md)


## R124
- [R124 PG-AIR-N](operations/PG_R124_AIR_N_SOIL_HETEROGENEITY_SCOPE_2026-12-31.md)
- [R124 PG-BIOMASS-FUEL](operations/PG_R124_FUEL_STRAW_LOGISTICS_COST_SCOPE_2026-12-31.md)


## R125
- [R125 PG-AIR-N](operations/PG_R125_AIR_N_TRACER_SOURCE_DENOMINATOR_SCOPE_2026-12-31.md)
- [R125 PG-BIOMASS-FUEL](operations/PG_R125_FUEL_ETHANOL_LCA_RANGE_SCOPE_2026-12-31.md)


## R126
- [R126 PG-AIR-N](operations/PG_R126_AIR_N_TRANSFER_VS_TOTAL_SCOPE_2026-12-31.md)
- [R126 PG-BIOMASS-FUEL](operations/PG_R126_FUEL_ETHANOL_PAIRED_LCA_SCOPE_2026-12-31.md)


## R127
- [R127 PG-AIR-N](operations/PG_R127_AIR_N_CYANOBACTERIA_TRACER_SOURCE_SCOPE_2026-12-31.md)
- [R127 PG-BIOMASS-FUEL](operations/PG_R127_FUEL_THAI_CANDIDATE_INTERSECTION_SCOPE_2026-12-31.md)


## R128
- [R128 PG-AIR-N](operations/PG_R128_AIR_N_BIOMASS_VS_CROP_N_SCOPE_2026-12-31.md)
- [R128 PG-BIOMASS-FUEL](operations/PG_R128_FUEL_DIESEL_ECONOMIC_ENDPOINT_SCOPE_2026-12-31.md)


## R129
- [R129 PG-AIR-N](operations/PG_R129_AIR_N_RESIDUE_INTERACTION_SCOPE_2026-12-31.md)
- [R129 PG-BIOMASS-FUEL](operations/PG_R129_FUEL_COPRODUCT_RANK_SCOPE_2026-12-31.md)


## R130
- [R130 PG-AIR-N](operations/PG_R130_AIR_N_RESIDUE_CN_SCOPE_2026-12-31.md)
- [R130 PG-BIOMASS-FUEL](operations/PG_R130_FUEL_BIODIESEL_MODEL_BOUNDARY_SCOPE_2026-12-31.md)


## R131
- [R131 PG-AIR-N](operations/PG_R131_AIR_N_LEGUME_RETENTION_SCOPE_2026-12-31.md)
- [R131 PG-BIOMASS-FUEL](operations/PG_R131_FUEL_HISTORICAL_LGE_SCOPE_2026-12-31.md)


## R132
- [R132 PG-AIR-N](operations/PG_R132_AIR_N_STAGE_RATE_SCOPE_2026-12-31.md)
- [R132 PG-BIOMASS-FUEL](operations/PG_R132_FUEL_PRODUCT_EVIDENCE_SCOPE_2026-12-31.md)


## R133
- [R133 PG-AIR-N](operations/PG_R133_AIR_N_ROOT_ATTRIBUTION_SCOPE_2026-12-31.md)
- [R133 PG-BIOMASS-FUEL](operations/PG_R133_FUEL_AVOIDED_EMISSIONS_SCOPE_2026-12-31.md)


## R134
- [R134 PG-AIR-N](operations/PG_R134_AIR_N_LONG_TERM_YIELD_SCOPE_2026-12-31.md)
- [R134 PG-BIOMASS-FUEL](operations/PG_R134_FUEL_NATIONAL_MODEL_RECONCILIATION_SCOPE_2026-12-31.md)


## R135
- [R135 PG-AIR-N](operations/PG_R135_AIR_N_AZOLLA_ENDPOINT_RANK_SCOPE_2026-12-31.md)
- [R135 PG-BIOMASS-FUEL](operations/PG_R135_FUEL_LIFECYCLE_ECONOMIC_SCOPE_2026-12-31.md)


## R136
- [R136 PG-AIR-N](operations/PG_R136_AIR_N_GENOTYPE_ESTIMATE_SCOPE_2026-12-31.md)
- [R136 PG-BIOMASS-FUEL](operations/PG_R136_FUEL_QUALITY_COST_DENOMINATOR_SCOPE_2026-12-31.md)


## R137
- [R137 PG-AIR-N](operations/PG_R137_AIR_N_REFERENCE_INTERVAL_SCOPE_2026-12-31.md)
- [R137 PG-BIOMASS-FUEL](operations/PG_R137_FUEL_PURITY_COST_SCOPE_2026-12-31.md)


## R138
- [R138 PG-AIR-N](operations/PG_R138_AIR_N_GRAIN_RECOVERY_SCOPE_2026-12-31.md)
- [R138 PG-BIOMASS-FUEL](operations/PG_R138_FUEL_COST_BOUNDARY_SCOPE_2026-12-31.md)


## R139
- [R139 PG-AIR-N](operations/PG_R139_AIR_N_AZOLLA_REFERENCE_MASS_SCOPE_2026-12-31.md)
- [R139 PG-BIOMASS-FUEL](operations/PG_R139_FUEL_HISTORICAL_PRICE_BOUNDARY_SCOPE_2026-12-31.md)


## R140
- [R140 PG-AIR-N](operations/PG_R140_AIR_N_RESIDUAL_RECOVERY_BASIS_SCOPE_2026-12-31.md)
- [R140 PG-BIOMASS-FUEL](operations/PG_R140_FUEL_SOCIOECONOMIC_RATIO_SCOPE_2026-12-31.md)


## R141
- [R141 PG-AIR-N](operations/PG_R141_AIR_N_REFERENCE_SENSITIVITY_SCOPE_2026-12-31.md)
- [R141 PG-BIOMASS-FUEL](operations/PG_R141_FUEL_MULTI_IMPACT_SCOPE_2026-12-31.md)


## R142
- [R142 PG-AIR-N](operations/PG_R142_AIR_N_ROOT_RATE_SCOPE_2026-12-31.md)
- [R142 PG-BIOMASS-FUEL](operations/PG_R142_FUEL_BOUNDARY_PRICE_SCOPE_2026-12-31.md)


## R143
- [R143 PG-AIR-N](operations/PG_R143_AIR_N_CARRYOVER_SCOPE_2026-12-31.md)
- [R143 PG-BIOMASS-FUEL](operations/PG_R143_FUEL_E5_REDUCTION_SCOPE_2026-12-31.md)


## R144
- [R144 PG-AIR-N](operations/PG_R144_AIR_N_HARVEST_DENOMINATOR_SCOPE_2026-12-31.md)
- [R144 PG-BIOMASS-FUEL](operations/PG_R144_FUEL_HISTORICAL_COST_SCOPE_2026-12-31.md)


## R145
- [R145 PG-AIR-N](operations/PG_R145_AIR_N_LONG_TERM_BALANCE_SCOPE_2026-12-31.md)
- [R145 PG-BIOMASS-FUEL](operations/PG_R145_FUEL_ECONOMIC_ENVIRONMENT_RANK_SCOPE_2026-12-31.md)


## R146
- [R146 PG-AIR-N](operations/PG_R146_AIR_N_ROTATION_BALANCE_SCOPE_2026-12-31.md)
- [R146 PG-BIOMASS-FUEL](operations/PG_R146_FUEL_COPRODUCT_LCA_SCOPE_2026-12-31.md)


## R147
- [R147 PG-AIR-N](operations/PG_R147_AIR_N_FRESH_BIOMASS_SCOPE_2026-12-31.md)
- [R147 PG-BIOMASS-FUEL](operations/PG_R147_FUEL_FEEDSTOCK_COMPARATOR_SCOPE_2026-12-31.md)


## R148
- [R148 PG-AIR-N](operations/PG_R148_AIR_N_RESIDUAL_YIELD_SCOPE_2026-12-31.md)
- [R148 PG-BIOMASS-FUEL](operations/PG_R148_FUEL_NER_FEEDSTOCK_SCOPE_2026-12-31.md)


## R149
- [R149 PG-AIR-N](operations/PG_R149_AIR_N_ESTABLISHMENT_COST_SCOPE_2026-12-31.md)
- [R149 PG-BIOMASS-FUEL](operations/PG_R149_FUEL_PARTIAL_CARBON_BOUNDARY_SCOPE_2026-12-31.md)


## R150
- [R150 PG-AIR-N](operations/PG_R150_AIR_N_AREA_BASIS_SCOPE_2026-12-31.md)
- [R150 PG-BIOMASS-FUEL](operations/PG_R150_FUEL_ALLOCATION_SCOPE_2026-12-31.md)
