# PG-CORE-R170 — ผลผลิตบนดินฟื้นฟูและต้นทุนส่วนเพิ่มแยกกัน

Research-owner: Kanutsanan Pongpanna · R170 · evidence-only
Parent: cde3401f5f4c79f57dd8973fcd36542356a6d40b

## Source / สิทธิ์
Abruña F, Lugo-López MA (1987) Journal of Agriculture of University of Puerto Rico 71(1):13 onward, abstract and discussion. [Source](https://revistas.upr.edu/index.php/jaupr/article/download/6920/5570#page=8). Original journal PDF, reuse license not confirmed; facts only, no copied table.

## ขอบเขตหลักฐาน
Historical eroded tropical soil restoration research including Pangola establishment; abstract reports exposed subsoil under study treatment produced 80% of forage of topsoil. Table5 OCR columns ambiguous; no numeric rows assigned without scan.

## คำนวณตรวจซ้ำ
Inputs: `{"topsoil_reference_index":100,"subsoil_reference_index":80,"synthetic_topsoil_gross":100,"synthetic_topsoil_cost":40,"synthetic_subsoil_cost":20}`

Results: `{"relative_output":0.8,"relative_shortfall":0.2,"synthetic_topsoil_margin":60,"synthetic_subsoil_margin":60,"synthetic_equal_margin_cost_delta":20}`

## Negative control / ข้อจำกัด
Equal assumed product quality/price, no actual local cost. Same example with subsoil cost45 gives margin35 vs60; agronomic yield ratio cannot determine grower profit. No agricultural prescription.

## Next / handoff
Obtain visual table, actual site costs and matched saleable yield, separate historical study from Thai business.

Accepted endpoints: `{"actual_grower_margin":null,"actual_sale_price":null}`; comparison only. Abhidhamma methodology: distinguish observed conditions and inference; no empirical doctrine claim. Independent stream; no double count.
