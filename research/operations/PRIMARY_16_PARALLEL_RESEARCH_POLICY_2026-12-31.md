# หลักการวิจัย 16 สายหลักอย่างขนาน / Sixteen primary research streams
Research-owner: Kanutsanan Pongpanna

## ขอบเขตและการนับ
ทั้ง 16 สายเป็นงานวิจัยหลัก มีสถานะเท่าเทียมกัน ไม่ใช่ 11 สายหลักกับ 5 งานเสริม: งานประจำ 11 repository เดิม และห้าสายเฉพาะ (SCM, ผลิตน้ำจากอากาศ, ผลิตปุ๋ยจากอากาศ, เชื้อเพลิงจากฟาง/หญ้าแพงโกล่าแห้ง, แป้งอาหารจากแพงโกล่าสด/แห้ง) ต้องได้รับการดำเนินงานและรายงานแยกในทุกวงรอบ

รายการ 11 สายเดิม: Love-Money-AI-GPTs, LiMeiHua-Money-Infrastructure-Research, Pangola-Grass, Lokathibodi-Scriptural-Research, UQPU-GPU-Replacement-Research, Kitviset-AI-App, Agro-Atmospheric-Water-Research, Quantum-Gravity-Research, Contactless-Propulsion-Research, AI-Social-Universe, Ketskaew-Chulamani-Research.

สำหรับ repo นี้ PG-CORE คือเกษตรศาสตร์ ผลผลิตอาหารสัตว์ เศรษฐศาสตร์ผู้ผลิต และธุรกิจเดิม ส่วน PG-AIR-N, PG-BIOMASS-FUEL, PG-FOOD เป็นอีกสามสายหลักที่รับผิดชอบโดย repo เดียวกัน แต่มี task IDs, คำถาม, หลักฐาน, ผลและ next step แยกต่างหาก. งานร่วม AWG/SCM ใช้การอ้างอิงข้ามสาย ไม่อ้างผลซ้ำ. [นโยบายเกษตรและบันทึกแต่ละรอบ](FIVE_PRIORITY_LANES_AGRICULTURE_2026-12-31.md).

## วิธีดำเนินงาน
* แตกงานแต่ละสายออกเป็น sublanes และมอบหมาย human/AI agents เพิ่มเมื่อมีสมมติฐานหรือภารกิจอิสระที่ตรวจสอบได้จริง; ทำพร้อมกันเท่าที่ทรัพยากรและการตรวจทานรองรับ ไม่อ้างว่ามี agent ทำงานถ้าไม่มีหลักฐาน; หากทรัพยากรจำกัดจัดคิวและบันทึก hold/เหตุผล ไม่ลดสถานะสายหลัก.
* บันทึกทุกผลด้วย parent stream ID, task/subtask ID, ผู้รับผิดชอบ, baseline commit, แหล่งอ้างอิงต้นทางและลิงก์/DOI, รุ่น, สิทธิ์เข้าถึงและใช้ซ้ำ, ขอบเขต/หน่วย/วิธีคำนวณ, evidence artifact, negative controls, qualified endpoints (unknown เป็น null), ข้อจำกัด, commit/blob pins, CI/test actual status และงานถัดไป. ถ้าข้อมูลไม่เปิดเผยหรือใช้ไม่ได้ ให้บันทึกข้อจำกัด ไม่คัดลอกข้อมูลโดยพลการ.
* บูรณาการสมมติฐาน แหล่งข้อมูล วิธีคำนวณ หรือผลที่เข้ากันได้ พร้อมอ้าง parent artifact และแยก contribution IDs; ผลร่วมหนึ่งชิ้นนับความคืบหน้าได้เพียงหนึ่งครั้ง เว้นแต่แต่ละสายมีการวิเคราะห์ใหม่และผลทดสอบอิสระจริง. Cross-reference ไม่เท่ากับ increment.
* ก่อน commit อ่าน canon ล่าสุด ใช้การเปลี่ยนแบบ nonforce พร้อม owner attribution `Research-owner: Kanutsanan Pongpanna`; ตรวจ remote readback และ CI ของ commit จริง. รายงานต่อคน/agent รุ่นถัดไปว่าแต่ละสายมีอะไรใหม่หรือ hold เพราะอะไร. การจัดทำนโยบายนี้เป็นงานกำกับดูแล ไม่ใช่ผลวิจัยใหม่ของสี่สาย PG.

ข้อจำกัดเดิมคงอยู่: งานเขียน/คำนวณจากหลักฐานไม่ใช่ผลอุปกรณ์หรือผลิตภัณฑ์จริง; ไม่อ้างความปลอดภัย/การบริโภค ความสำเร็จในการผลิต ค่าใช้จ่ายจริง หรือการตรวจจับสิ่งที่ยังไม่ได้พิสูจน์. ใช้การวิจัยแบบเปิดที่อ้างอิงได้และเคารพสิทธิ์; ประเมินสมมติฐานแยกจากข้อเท็จจริง.
