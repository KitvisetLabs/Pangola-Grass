# PG-CORE-R173 — ตรวจตัวหาร TDN ต่อหญ้าที่สัตว์กินและแหล่งข้อมูลรายปี

Research-owner: Kanutsanan Pongpanna · R173 · evidence-only
Parent: 45ce38e5fa393be53d1a8b610442b59b77913c36

## Source / สิทธิ์
Caro-Costas R, Vicente-Chandler J, Abruña F (1976) Journal Agriculture University Puerto Rico 60(2):179–185 Table2 p182. [Source](https://revistas.upr.edu/index.php/jaupr/article/download/10569/8895/10154#page=4); [DOI](https://doi.org/10.46429/jaupr.v60i2.10569). Original journal scan; reuse license not verified; facts only.

## ขอบเขตหลักฐาน
Historical Orocovis year-one Table2 Pangola TDN6996 lb/acre/year, forage consumed13687, apparent digestibility51.1%; Star TDN9008/16044 and56.2%, Congo6715/11978 and56.1%. Footnote OCR appears inverted ('Forage consumed X100 / TDN'); prose and numbers support TDN/forage. No visual confirmation of footnote orientation.

## คำนวณตรวจซ้ำ
Inputs: `{"pangola_TDN":6996,"pangola_consumed":13687,"star_TDN":9008,"star_consumed":16044,"congo_TDN":6715,"congo_consumed":11978}`

Results: `{"pangola_TDN_per_consumed_pct":51.11419595236356,"star_pct":56.14559960109698,"congo_pct":56.06111203873768,"inverse_pangola_pct":195.6403659233848,"pangola_area_gain_to_star":0.716640502354788}`

## Negative control / ข้อจำกัด
Inverse gives >100% and contradicts printed apparent digestibility. In vitro metric distinct from calculated animal TDN. Year-two only weight gains measured; not two independent feed yield years. Consumption estimates not saleable lots or grower cost.

## Next / handoff
Visual source footnote check and paired grower costs/market quantities; preserve first-year denominator.

Accepted endpoints: `{"actual_grower_margin":null,"actual_sale_price":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
