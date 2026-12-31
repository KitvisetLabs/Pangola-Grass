# PG-CORE-R169 — เปอร์เซ็นต์ย่อยได้กับมวลย่อยได้มีทิศตรงข้าม

Research-owner: Kanutsanan Pongpanna · R169 · evidence-only
Parent: c1a7a8cb6db85f90bc877a35f9d6644311984f2f

## Source / สิทธิ์
Fianu FK (1977) University of Guelph thesis, Table 4.3 lower panel, compared with R166 Table 4.8; Legon Ghana 1975. [Source](https://ugspace.ug.edu.gh/server/api/core/bitstreams/84cbddaa-5dc4-4e79-a560-8eaf7cc5ecf2/content#page=126). 1977 author copyright; reuse permission unknown, factual OCR extract and fresh arithmetic only, no tables copied.

## ขอบเขตหลักฐาน
New metric from same historical source, not new replication. Table 4.3 OCR whole-plant in vitro dry matter digestibility Pangola week8 52.9% and week9 50.3%; R166 corresponding Table4.8 digestible dry matter 2190 and2299 kg/ha. No visual validation of significance suffixes.

## คำนวณตรวจซ้ำ
Inputs: `{"w8_IVD":0.529,"w9_IVD":0.503,"w8_digestible_DM":2190,"w9_digestible_DM":2299}`

Results: `{"IVD_delta_pp":-2.6000000000000023,"digestible_DM_delta":109,"conditional_w8_DW":4139.886578449905,"conditional_w9_DW":4570.576540755467,"conditional_ratio":1.1040342420363665}`

## Negative control / ข้อจำกัด
Ratio of already averaged outcomes does not identify actual whole DM mean (E[Y×q]/E[q] ≠ E[Y] if covary). Synthetic two plots X100/q.8 and X200/q.4 gives mean digestible80 and mean q.6, ratio133.33 vs actual DM mean150. No harvest timing prescription or realized sale.

## Next / handoff
Visually verify scan and retrieve direct total dry mass table and independent cost evidence.

Accepted endpoints: `{"actual_grower_margin":null,"actual_price":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
