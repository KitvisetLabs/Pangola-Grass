# PG-TASK-001/003/015/016 — ตรวจหลักฐานอัตราพันธุ์ปลูกและการค้าของผู้ปลูกเอง

รอบ 15:00 ICT, 2026-12-29 | M0 (งานทบทวนหลักฐานและการคำนวณ) | [ฐานก่อนรอบ](https://github.com/KitvisetLabs/Pangola-Grass/commit/da5d1f99940cbb71ba77c63814d30092e60c533e)

## ผลสำคัญ
- คู่มือผู้ก่อตั้ง LM-026 หน้า 10 เสนอ 400–500 กก./ไร่ ([เอกสารต้นทางที่ตรึงเวอร์ชัน](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/agriculture/LM-026-pangola-grass.jsonl#L10), historical source_manual). ผลวิจัยกรมปศุสัตว์เสนอ 150 กก./ไร่สำหรับการทดลองที่สุโขทัยเท่านั้น ทั้งสองค่าใช้ตั้งคำถามเปรียบเทียบ ไม่ใช่คำสั่งปลูกสากล
- [DLD R4907](https://nutrition.dld.go.th/images/research/research2549/R4907.pdf), รายงานปี 2549 โครงการ 45(1)-0514-016 หน้า 90–103, ผลการทดลอง เม.ย. 2545–ธ.ค. 2548 ในพื้นที่ลุ่ม ดินชุดกำแพงแสน จ.สุโขทัย, randomized complete block 4 ซ้ำ แปดอัตราปลูกโดยหว่านท่อนพันธุ์. ค่าเฉลี่ยรายปีของ DM ตามผู้วิจัยไม่ต่างอย่างมีนัยสำคัญ (P>0.05) แต่ไม่ใช่การพิสูจน์ความเท่าเทียมกันหรือผลแน่นอนในแปลงอื่น (หน้า 98–101, ตาราง 4 หน้า 99).
- ตรวจพบข้อแตกต่างภายในรายงาน: บทคัดย่อภาษาไทย หน้า 90 ระบุค่าต่ำสุด DM ปีที่สอง 4,372 กก./ไร่ แต่ตาราง 4 หน้า 99 แถว 150 กก./ไร่ แสดง 4,357; ค่าเฉลี่ยรายปีต่ำสุดในบทคัดย่อ 4,611 แต่แถว 350 กก./ไร่ รายงาน 4,554 กก./ไร่/ปี. คงข้อมูลทั้งคู่ไว้ คำนวณส่วนต่าง 15 และ 57 ตามลำดับ ไม่ตัดสินว่าแหล่งใดผิด จนมีการตรวจซ้ำอิสระและข้อมูลดิบ.
- ต้นทุนเริ่มปลูกในรายงานเดิม ตาราง 7 หน้า 101 ที่ 150 กับ 500 กก./ไร่ อยู่ที่ 1,740 และ 2,090 บาท/ไร่ ต่าง 350 บาท ตามราคาพันธุ์ในงานเก่า 1 บาท/กก. และต้นทุนส่วนอื่นรวม 1,590 บาท/ไร่. **ไม่ใช่ราคาในปัจจุบัน ไม่ใช่ต้นทุนดำเนินงานเต็มปี ไม่ใช่การเปรียบเทียบกำไร.**
- คุณภาพอาหารหยาบ: ตัวอย่าง CP ตามตาราง 6 หน้า 100 ที่ 150 และ 500 กก./ไร่เท่ากับ 6.45% และ 6.48% ของ DM ในชุดทดลองนั้น ไม่ใช้รับประกัน CP ของล็อตขายจริง ต้องตรวจล็อตและระบุวิธีวิเคราะห์ ไม่ผสมฐานสด/แห้ง.

## การตัดสินใจเชิงปฏิบัติ (ผู้ปลูกมีทางเลือกเอง)
1. บันทึกพื้นที่จริง ดิน น้ำ วัตถุประสงค์ปลูกเองเพื่อเลี้ยงสัตว์หรือขาย และชนิดพันธุ์ที่เสนอ (ท่อนพันธุ์หรือกอมีราก); อย่าใช้สูตรหว่านท่อนพันธุ์กับกอมีรากโดยอัตโนมัติ.
2. สูตรเปรียบเทียบปริมาณเท่านั้น: กก.พันธุ์ = พื้นที่ ตร.ม. × อัตรา กก./ไร่ ÷ 1,600. ตัวอย่างบนพื้นที่ 400 ตร.ม. (1/4 ไร่) ที่อัตรา 150/400/500 ต้องใช้ 37.5/100/125 กก.; ไม่ใช่คำแนะนำอัตราปลูกหรือผลผลิต. ที่ 1 ไร่ ส่วนต่างพันธุ์ระหว่าง 150–500 คือ 350 กก.; หากมีใบเสนอราคาปัจจุบันจริง C บาท/กก. ส่วนต่างค่าพันธุ์อย่างเดียวคือ 350 × C บาท/ไร่ ไม่สมมติราคา C หรือเทียบกำไรจากส่วนต่างนี้.
3. วางแผนแลกเปลี่ยนแบบมีค่าตอบแทน: เปรียบเทียบใบเสนอราคาที่ระบุชนิด/มวลสุทธิ/ล็อต/วันที่ตัดหรือขุด/สภาพจริง/ค่าเดินทาง/ขนส่ง/เงื่อนไขชำระและการรับของ. ราคาถูกกว่าอาจไม่ใช่ต้นทุนต่ำกว่าถ้าส่วนสูญเสียมาก. ผู้ปลูกเลือกผู้ขายและช่องทางขายเองได้ ไม่ต้องพึ่งของแจกหรือให้หน้าที่ซื้อ/ขายกับโครงการ.
4. บันทึกต้นทุนตั้งแปลงจริง แยกจากค่าแรง น้ำ ปุ๋ย ตัด เก็บ ขนส่ง เก็บรักษา สูญเสียและเครดิตตามช่วงเวลา. ชั่งมวลจริงและสุ่มวัด DM. เปรียบเทียบปลูกเองสำหรับใช้เอง จำหน่ายพันธุ์ ขายสด หรือขายแห้ง โดยเทียบฐานเดียวกันและเงื่อนไขผู้ซื้อ; ใช้ [แบบจำลองรอบก่อน](PG-TASK-015_016_GROWER_ECONOMICS_2026-12-29.md) เมื่อมีหลักฐาน.
5. สำหรับงานขายผ่านช่องทางที่ผู้ปลูกเลือก เช่น เพจ Facebook เดิมตาม [Direction 03](../03-business-and-unit-economics.md) ให้ยืนยันสต็อก วันส่ง น้ำหนัก ชนิดพันธุ์ ค่าขนส่งจริง สิ่งที่ผู้ซื้อจะได้รับและเงื่อนไขการค้า. ไม่รับประกันการรอด ผลผลิต คุณภาพอาหารสัตว์ หรือรายได้โดยไม่มีหลักฐาน. ไม่ได้สร้างเว็บไซต์/โฆษณา ไม่ได้ติดต่อใครในงานรอบนี้.
6. ผู้เก็บข้อมูลใช้ [ทะเบียนข้อมูลตลาดว่าง](../../datasets/market-evidence-template-v1.csv) และ [แบบฟอร์มภาคสนาม](../../datasets/field-observation-template.csv) หลังมีสิทธิและความยินยอม. แยกประกาศสาธารณะ ใบเสนอราคาลงวันที่ รายการขายสำเร็จ และคำสั่งซื้อผูกพัน; ไม่เผยแพร่ชื่อ เบอร์ ที่อยู่ หรือข้อมูลลูกค้าที่ไม่ได้รับอนุญาต.

## Reproduction and source boundaries
Read selected facts and exact locators in [v1 JSON](../../datasets/derived/pg-task-001-015-planting-rate-source-audit-v1.json); only a few numeric observations from DLD Tables 4, 6 and 7 and original calculations are included, not its complete tables, PDF, images or copied prose. DLD copyright/redistribution terms not independently confirmed; preserve attribution and original terms, do not assume the repo license covers third-party content. LM-026 numeric claim is paraphrased from the owner-provided public record. Original raw dataset remains unchanged. The source's abstract/table discrepancy, geographic scope and P-value limitation are explicit; no local harvest, price, quality, customer interview, commercial transaction or contemporary price was acquired.

Run:
```sh
python scripts/pangola_planting_rate_audit.py
python -m unittest discover -s scripts -p 'test_pangola_planting_rate_audit.py' -v
```
Expected observed arithmetic: abstract-minus-selected-row 15 and 57 kg DM/rai, historical initial cost delta 350 THB/rai, 400m² cuttings 37.5/100/125 kg, current price null. Eight tests passed locally in read-only stdin equivalent; in-repo file-based execution added to CI. Tests prove deterministic arithmetic and input boundaries, not the study's accuracy or current prices.

## Next independent work
- PG-TASK-001: independently reread DLD printed pp90, 98–101 and original LM-026 p10; preserve discrepant source fields. Draft a matched plot protocol with local agronomist/consented growers, compare rates without claiming equivalence, include plot area, planting material quality, soil/water, stock, replicate, time to coverage, survival, measured fresh/DM, labor and cash costs. No field action without authorization.
- PG-TASK-003: define representative lot sampling for DM/CP/NDF/ADF through a qualified lab; no presumed quality from historical CP numbers.
- PG-TASK-015/016: first collect dated, consented actual local planting material offer and delivered cost components, lot and buyer specs, not fictitious market figures. Compare same-unit full costs for own-use and self-selling routes, cash timing, actual quality and losses. Preserve source-only unresolved LM-026 paddy 57/92; this round addresses establishment-rate evidence, not the historical paddy contradiction.
- PG-TASK-019/020/021: independent transcription verification, provenance rights and local-language review; cite this source by report/project/page and commit. [18-direction grid](RESEARCH_ROUND_2026-12-29_1500_EVIDENCE_GRID.md).

Fresh independent primary published Oct 2026 [Loei source audit](PG_LOEI_2026_TWO_CUT_SCOPE_AUDIT_2026-12-29.md), no pooling with DLD historical trials or universal rate recommendation.
