# AI Agent Handoff Protocol — Pangola-Grass

> **หลักสำคัญด้านบารมีและการไม่เบียดเบียน** ผู้ปลูกตรวจน้ำหนัก ความชื้น ค่าใช้จ่าย และทักท้วงเงื่อนไขรับซื้อก่อนตกลงได้อย่างไร [ดูแนวปฏิบัติและบันทึกประกอบงานวิจัย](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/53f7a63ba3a7b065cfa9017e0c57cc48a56bb433/research/integration/PARAMI_ALL16_RESEARCH_PRACTICE_2027-01-02.md)

> [!IMPORTANT]
> **เป้าหมายหลักร่วม • เศรษฐกิจชุมชน เมืองใหม่ และอุตสาหกรรมแห่งอนาคต**  
> ส่งต่องานพร้อมหลักฐานระดับล็อต ผู้รับประโยชน์ ต้นทุนส่วนเพิ่ม ผลลบ และสิ่งที่ยังขาดก่อนลงทุนรอบถัดไป  
> [แผนร่วมจากไร่สู่เมืองและเศรษฐกิจอวกาศ](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/241027f01f703c40ff0cd341f8999d628ac5aa91/docs/LOCAL_CARBON_NEW_CITY_GOLD_AND_SPACE_2027-01-02.md) · [หลักฐานและข้อจำกัด](https://github.com/KitvisetLabs/Ketskaew-Chulamani-Research/blob/63e6f4612fe098f6b22dde5296b7b7591c6e979c/research/external-sources/2027-01-02-gold-fusion-photonics-and-propulsion.md)

> [!IMPORTANT]
> **ยุทธศาสตร์วัสดุแห่งอนาคตจากเกษตรท้องถิ่น • ต้นทางและโรงแปรรูป**  
> [ฟางข้าว • หญ้าแพงโกล่าแห้ง • ใบอ้อย](https://github.com/KitvisetLabs/Pangola-Grass/blob/9e80af256b4cfe7d605c5f304e8c6d80222d26c7/research/operations/PG_BIOMASS_FUEL_LOCAL_CARBON_SUPPLY_CHAIN_2027-01-02.md) → ศึกษาถ่านร่วมผลิตและทางเลือกแยกสารตั้งต้นสำหรับคาร์บอนไฟเบอร์ กราฟีน เพชรสังเคราะห์ และแบตเตอรี่ความจุสูง  
> ส่งต่อรหัสล็อต สมดุลคาร์บอน สัดส่วนสารเติม คู่เทียบ พร้อมหลักฐานที่ตรวจได้และผลลบ เลือกช่องว่างเก่าสุดจากสามพืชสี่ผลิตภัณฑ์ก่อนเพิ่มการทดลอง  
> **สถานะ** ข้อเสนอวิจัย ยังไม่มีการรับรองผลิตภัณฑ์จากวัตถุดิบท้องถิ่นในแผนนี้


Version 1.0.0 | Created 2026-12-28 | Applies to humans and agents from any provider.

## 1. Durable source of truth

The public Git repository is the durable project record. Chat transcripts are not authoritative. Before acting, read README.md, AGENTS.md, research/README.md, Research Direction 10, the dataset data dictionary, this protocol and relevant task/gap records.

## 2. Required handoff packet

Every substantial work session must record:
- Handoff ID and ISO date (UTC preferred).
- Agent/tool and model/version if known; otherwise unknown.
- Task IDs, gap IDs, branch and commit SHA.
- Objective and exact completed scope.
- Files changed and links.
- Sources, publication dates, access dates and evidence classes.
- Methods, calculations, assumptions and reproducibility steps.
- Checks actually run and outcomes.
- What was not done, limitations and disagreements.
- Safety, permissions, ethics and privacy approvals required.
- Next three actions with acceptance criteria.

## 3. Workflow

1. Discover existing work in the repository, registry and handoffs.
2. Claim a task by recording in_progress in a branch or issue; do not imply exclusive ownership without maintainer agreement.
3. Plan the question, method, inputs, acceptance criteria and stop conditions.
4. Research primary sources and preserve conflicting findings.
5. Separate raw data, cleaned data, derived outputs and interpretation.
6. Validate calculations, units, schema, links and provenance.
7. Update specialist files, datasets, indexes and changelog as appropriate.
8. Write a handoff packet and leave task status truthful.

## 4. Status vocabulary

- proposed: idea recorded, not screened.
- ready: scoped and available to contributors.
- in_progress: actively worked on by an identified contributor.
- blocked: requires approval, data, equipment, access or dependency.
- review: awaiting independent review.
- done: acceptance criteria met and evidence linked.
- parked: deferred with reason.

Drafting a document does not make a task done. Proposal documents remain M0 until validated.

## 5. Multi-agent coordination

- Split work by task IDs and non-overlapping files.
- Fetch current file versions before edits.
- Never run concurrent writes to the same path.
- Use branches and pull requests for substantial or high-risk changes.
- Each agent reports its own sources and checks.
- One agent's claim is not independent verification.
- Preserve disagreement as a review item.
- Integrate only after provenance, schema and consistency checks.

## 6. Data, privacy and rights

Do not publish private phone numbers, customer details, precise private farm coordinates or identifiable records without explicit informed permission. Use generalized locations and pseudonymous IDs. Do not upload confidential or third-party data without authorization. Check LICENSE, NOTICE, THIRD_PARTY_NOTICES.md and provenance records before copying material. Public visibility does not make third-party assets open-licensed.

## 7. Safety and research ethics

Animal trials require qualified oversight, welfare/ethics approval and veterinary planning. Chemical processing, combustion, gasification, biogas, pressure systems and machinery require competent engineering, hazard analysis, suitable facilities and regulatory review. Concept sketches are not certified build instructions.

## 8. Handoff file template

Create research/operations/handoffs/YYYY-MM-DD-HANDOFF-ID.md:

~~~markdown
# Research Handoff — [ID]
- Date (UTC):
- Agent / model:
- Task IDs:
- Gap IDs:
- Branch / commit:

## Objective
## Completed work
## Files and datasets changed
## Sources and evidence classes
## Methods, assumptions and reproducibility
## Checks actually run
## Limitations / unresolved questions
## Safety, ethics, privacy and licensing
## Next actions and acceptance criteria
1.
2.
3.
~~~

Never invent an agent identity, experiment, source or test result. Mark unknown fields explicitly.