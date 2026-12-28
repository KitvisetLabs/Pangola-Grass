# Research Direction 12 — Open-Design Machinery Library for Pangola and Forage Value Chains
# ทิศทางวิจัย 12 — คลังแบบเครื่องจักรเปิดสำหรับหญ้าแพงโกล่าและห่วงโซ่การผลิตอาหารสัตว์/ชีวมวล

**สถานะ:** Research architecture and design briefs; not certified construction drawings.  
**เป้าหมาย:** สร้างคลังแบบเครื่องจักรที่เกษตรกร ช่าง วิศวกร นักศึกษา ผู้ผลิตเครื่องจักร และ AI research agents สามารถศึกษา ดาวน์โหลด สร้างต้นแบบ ทดสอบ แก้ไข และส่งแบบรุ่นต่อไปได้  
**ขอบเขต:** ตั้งแต่เครื่องมือใช้แรงคน/อุปกรณ์ต้นทุนต่ำ → เครื่องจักรฟาร์มรายย่อย → เครื่องจักรกลุ่มเกษตรกร/ชุมชน → เครื่องจักรศูนย์บริการ/กึ่งอุตสาหกรรม → สายการผลิตอุตสาหกรรม

> Important: This document defines what the open-design research program must produce. It does not claim that every machine design is already completed, tested, safe, or ready to manufacture. Each design must carry a maturity label and evidence.

## 1. Open machine-design principle

This library is intended to distribute engineering knowledge, not merely describe machines. Every machine project should publish, as applicable:

1. Problem statement, target users, material properties and operating environment.
2. Functional requirements and measurable performance targets.
3. Concept alternatives and decision matrix, including manual, electric, engine, tractor PTO and hydraulic options where relevant.
4. Dimensioned general arrangement, part drawings, assembly drawings and exploded views.
5. 2D CAD (DXF/PDF) and editable 3D CAD (STEP plus native source where possible); neutral formats preferred.
6. Bill of Materials (BOM): part number, description, material/grade, dimensions, quantity, local sourcing alternatives, estimated price/date/currency and criticality.
7. Manufacturing instructions: cutting, drilling, bending, welding, machining, tolerances, surface treatment and assembly sequence.
8. Electrical, mechanical, hydraulic, pneumatic and control diagrams as applicable; wiring lists and control logic.
9. Operating manual, maintenance schedule, wear-part list, troubleshooting and spare-parts drawings.
10. Hazard analysis, guarding, emergency stop, lockout/tagout, dust/noise/heat/fire controls and operator training.
11. Test protocol, raw data, calibration records, calculations, photos/videos and independent review.
12. Version history, known defects, design limitations, change log and contributor credits.

A drawing must state units, scale, projection method, revision, author/reviewer, date, material and tolerances. Never infer dimensions from an illustrative image.

## 2. Scale ladder: publish multiple versions of the same function

| Scale | Intended deployment | Design priorities |
|---|---|---|
| M0 — Hand tools | Individual grower, very low capital | Safe ergonomics, repair with common tools, low throughput |
| M1 — Small farm | Single farm or household enterprise | Single-phase electricity or small engine, mobile frame, replaceable wear parts |
| M2 — Community | Cooperative or village service group | Shared use, modular capacity, serviceability, common motor/tractor power |
| M3 — Service centre | Regional drying/processing centre | Continuous or batch workflow, material handling, instrumentation, uptime |
| M4 — Industrial | Factory / integrated plant | Automation, process control, sanitation, dust/fire systems, reliability, energy and lifecycle cost |

Do not scale a machine by simply enlarging every dimension. Recalculate loads, shaft power, torque, critical speed, belt/chain selection, fatigue, frame stiffness, heat transfer, airflow, residence time, throughput and safety for each scale.

## 3. Process map and machinery research portfolio

For each process stage, research at least one appropriate M0/M1 concept and one scalable M2/M3/M4 concept. A stage may have multiple competing designs; publish alternatives rather than assuming one universal machine.

### A. Farm production and harvesting
- A01. Nursery and planting-material preparation: cutting/stolon sorting, root/plug preparation, tray/bed filling, planting-material grading and weighing.
- A02. Field establishment: row/bed marking, planting aids, small-scale stolon placement, optional mechanized planter.
- A03. Irrigation and water management: pump skids, filtration, fertigation dosing, low-cost flow/pressure monitoring; protect water sources and prevent unsafe chemical handling.
- A04. Mowing/cutting: hand-guided cutter, walk-behind mower, tractor-mounted mower, sickle-bar/disc mower and self-propelled harvester.
- A05. Collection and transport: manual carts, forage wagon, pickup conveyor, elevator, field-side collection and load weighing.
- A06. Chopping/conditioning: hand chaff cutter, small rotary/reciprocating chopper, roller conditioner, industrial precision chopper; adjustable cut length and anti-blockage feed.
- A07. Field turning/raking/windrowing: tedder, inverter, rake, windrower and moisture sampling aids.

### B. Dry forage and hay
- B01. Sheltered drying: low-cost raised rack, modular mesh trays, rotating/agitating drum, vibrating bed, forced-air floor/tunnel, solar-assisted dryer, heat-pump/dehumidification and industrial belt/rotary dryer.
- B02. Air systems: fan selection, duct/plenum, perforated floor, pressure drop, airflow uniformity, recirculation and energy metering.
- B03. Moisture measurement and control: portable moisture meter, gravimetric reference sampling, inline sensor and automated dryer control.
- B04. Sorting/cleaning: screens, aspiration, stone/metal removal, leaf/stem separation where economically justified.
- B05. Baling/compaction: hand press, small square baler, round baler, stationary baler, hydraulic press and bale tying/wrapping.
- B06. Storage/handling: pallet, bale stacker, conveyor, forklift attachment, warehouse ventilation and fire/dust monitoring.

### C. Silage and fermented forage
- C01. Chopping and feed metering for silage.
- C02. Bag filling, compacting and sealing: manual bag press, small batch bagger, continuous bagging system.
- C03. Tube/bunker/trench/stack packing: distributed compaction, wheel/roller systems, covers and drainage.
- C04. Baleage: baler interface, wrapper, film tension control and bale handling.
- C05. Additive dosing: calibrated liquid sprayer or metering pump; design for cleanability and accurate low-rate dosing.
- C06. Fermentation monitoring: sampling tools, temperature probes, pH/DM measurement workflow, gas and safe storage monitoring.
- C07. Feed-out: safe unloader, cutter, face management and mixing equipment.

### D. Forage meal and feed pellets
- D01. Dry-material size reduction: hammer mill, knife mill, screen selection, dust collection and magnetic separator.
- D02. Mixing/formulation: batch mixer, ribbon/paddle mixer, scales, micro-dosing and traceability.
- D03. Conditioning: steam/water addition, retention chamber, temperature/moisture measurement and cleanout.
- D04. Pelletizing: small flat-die press, ring-die pellet mill, roller/die research, die-hole geometry, feed-rate control and overload protection.
- D05. Cooling/drying: counterflow cooler, tray cooler, air classification and moisture equalization.
- D06. Screening/recycle: fines screen, return conveyor, dust extraction and product grading.
- D07. Packaging: weighing, bag filling, sealing, date/lot coding, palletizing and warehouse storage.
- D08. Feed QC: pellet durability, fines, dimensions, bulk density, moisture, water stability where relevant, and feed laboratory tests.

### E. Biomass and non-feed products
- E01. Residue shredding and size classification.
- E02. Fuel pellet/briquette line, kept physically and procedurally distinct from animal-feed lines.
- E03. Biochar/pyrolysis/gasification pilot equipment only under specialist engineering, emissions control, fire/explosion protection and permitting; not a DIY household build guide.
- E04. Ash/char handling and safe storage.
- E05. Fibre/material preparation and laboratory-scale biomass fractionation; publish only validated safe procedures.

### F. Plant utilities, logistics and factory integration
- F01. Conveyors, hoppers, metering feeders, elevators and anti-bridging systems.
- F02. Weighing, sampling, barcode/QR lot traceability and inventory.
- F03. Electrical distribution, motor control, variable-frequency drives, power monitoring and earthing.
- F04. Water, compressed air, steam/thermal systems and condensate management.
- F05. Dust collection, ventilation, noise reduction, fire detection/suppression and emergency isolation.
- F06. Cleaning, sanitation, pest prevention and separation of feed-grade and non-feed-grade production.
- F07. Plant layout, material flow, maintenance access, worker ergonomics and expansion modules.
- F08. Automation/SCADA/IoT: sensors, PLC, data logging, alarms, dashboards and offline-first operation.

## 4. Standard machine design dossier

Create one folder per machine, using a stable ID such as `MACH-DRY-001`. The dossier should contain:

- `README.md`: purpose, maturity, intended scale, process location, operating limits and quick links.
- `requirements.md`: user needs, functional requirements and acceptance criteria.
- `design-calculations.md`: transparent equations, assumptions, load cases, power/torque, sizing, energy and uncertainty.
- `drawings/`: dimensioned PDF and DXF drawings, assembly/exploded views.
- `cad/`: STEP and editable source CAD files.
- `bom.csv`: item, part, material, specification, dimensions, quantity, supplier class, price date and alternatives.
- `controls/`: wiring, hydraulic/pneumatic diagrams, I/O list and control logic.
- `fabrication.md`: workshop sequence, tools, tolerances, weld details and inspection.
- `operation-maintenance.md`: safe operation, cleaning, lubrication, inspection and spare parts.
- `risk-assessment.md`: hazards, safeguards, residual risks and required PPE/training.
- `test-plan.md` and `data/:` repeatable protocol, raw results, calibration and analysis.
- `media/:` prototype photos/videos with captions, dates and permission.
- `CHANGELOG.md`: revisions, issues, contributors and reasons for changes.

If a file is not yet available, include a clearly labelled TODO/placeholder. Never fabricate CAD, measurements, test results, supplier quotations or certifications.

## 5. Performance and acceptance metrics

Choose metrics appropriate to the machine; publish test conditions and uncertainty:
- Capacity: kg/h or t/h, continuous and peak; define input moisture and material condition.
- Output quality: particle-size distribution, cut-length distribution, moisture uniformity, bale density, pellet durability/fines or fermentation packing density.
- Recovery/loss: mass balance, leaf loss, fines, rejected material and dry-matter recovery.
- Energy: kWh/t and fuel per tonne; state whether measured at motor, machine or whole process.
- Labour: operator-hours/t, number of operators, ergonomic burden and training time.
- Economics: capital cost, cost/t, maintenance, wear parts, downtime, payback scenario and sensitivity analysis.
- Reliability: operating hours, jam frequency, mean time between failures, repair time and component life.
- Safety/environment: noise, dust exposure, guarding performance, temperature, emissions and waste.

Compare alternatives on the same feedstock, moisture basis, throughput definition and test protocol. Separate measured values from calculated estimates and vendor claims.

## 6. Open collaboration workflow

1. Publish a design brief and unresolved questions.
2. Invite concept proposals from farmers, fabricators, universities and independent researchers.
3. Record alternatives and select a prototype hypothesis with transparent criteria.
4. Release Version 0.x drawings/BOM as **experimental — build at own risk**, with hazards clearly stated.
5. Build and test using a published protocol; keep raw data and failures.
6. Have another contributor reproduce the test or inspect critical calculations.
7. Release Version 1.x only after defined acceptance tests; use a separate certification status for legally required compliance.
8. Accept pull requests with drawings, source files, BOM, test data, license/provenance and safety updates.
9. Keep superseded versions and explain why a revision changed.
10. Update the root README, research index, dataset catalogue and changelog for each substantial release.

Suggested contribution lanes:
- L1 farmer requirements and workflow observation
- L2 mechanical design and CAD
- L3 electrical/control/automation
- L4 materials, welding and fabrication
- L5 drying/thermal/airflow engineering
- L6 fermentation and feed process engineering
- L7 pellet/feed milling engineering
- L8 safety, standards and compliance
- L9 testing, metrology and data science
- L10 lifecycle cost, repairability and local manufacturing

## 7. Dataset and experiment records

Create a machine-design dataset with one record per design revision and a linked test dataset with one record per test run. Minimum fields:

`machine_id, revision, process_stage, machine_type, scale_level, design_status, designer, reviewer, date, feedstock, moisture_wb_pct, target_capacity_kg_h, measured_capacity_kg_h, power_source, rated_power_kw, measured_energy_kwh_t, output_quality_metric, recovery_pct, labour_h_t, noise_db_a, dust_measurement, safety_review_status, bom_total_cost, currency, price_date, test_protocol_id, replicate, raw_data_uri, cad_uri, drawing_uri, license, provenance, limitations`.

Use blank/null for unknown values. Keep separate columns for target vs measured performance. Do not mix animal-feed equipment with fuel/chemical processing equipment in hygiene, material flow or product records.

## 8. Safety, legal and quality gates

- No machine is safe merely because it has been drawn or built once.
- Rotating blades, flywheels, belts, chains, augers, rollers, presses, hydraulic accumulators, steam, hot surfaces, dust and electricity require engineered safeguards.
- Feed hoppers must prevent hand access to cutting/feeding mechanisms; use appropriate guards, interlocks and safe clearing procedures.
- Provide emergency stop, isolation/lockout points, stable foundations, guarding and maintenance access.
- Grain/grass dust can create respiratory, fire and explosion hazards; assess dust collection and ignition sources.
- Drying and biomass thermal systems need fire prevention, temperature monitoring and safe exhaust design.
- Fermentation structures may accumulate hazardous gases; never enter a silo, pit or confined space without a formal confined-space program and trained rescue capability.
- Feed-contact materials, corrosion, lubricants and cleaning chemicals must be evaluated for the intended feed application.
- Check applicable Thai machinery, electrical, occupational safety, factory, environmental and animal-feed requirements before deployment or sale. This document is not legal advice or certification.

## 9. Research priorities for Pangola

Prioritize material-property measurements before finalizing machine geometry:
- Fresh and wilted Pangola: moisture, stem/leaf ratio, stem diameter, tensile/shear behaviour, bulk density, flowability and seasonal variation.
- Dry hay: moisture gradients, leaf shatter, friction, compressibility, dust generation and storage behaviour.
- Silage: chop-length distribution, packing density, oxygen exclusion, temperature/pH trends and dry-matter recovery.
- Pellets: grind-size distribution, moisture, formulation, conditioning response, die/roller wear, durability, fines and energy consumption.

First prototype candidates:
1. Low-cost adjustable forage chopper with safe feed rollers.
2. Modular sheltered forced-air dryer with interchangeable tray/floor modules.
3. Grass agitation/turning mechanism for sheltered drying.
4. Small manual/hydraulic bale press and a scalable stationary baler concept.
5. Modular bag silage filler/compactor/sealer.
6. Small hammer/knife mill with dust-control module.
7. Flat-die forage pellet press with measured motor load and die temperature.
8. Modular feed mixing, cooling, screening and bagging modules.
9. Conveyor/hopper/anti-bridging test rigs.
10. Instrumentation and data-logging kit that can be shared across prototypes.

These are research candidates, not a claim that the designs are complete or proven. Select prototypes by farmer need, local repairability, total cost, safety and ability to validate performance.

## 10. Starter references and design precedents

These sources demonstrate existing design methods or machine concepts. They are not ready-made Pangola plans and their dimensions/results must not be copied without checking material properties, scale and safety.

- Dai et al. (2025), *Design, Testing, and Optimization of a Filling-Type Silage Crushing, Shredding, and Baling Integrated Machine*, Machines 13(3), 228. https://doi.org/10.3390/machines13030228
- *Design, fabrication and performance evaluation of animal feed chopping machine*, African Journal of Agricultural Research. https://academicjournals.org/journal/AJAR/article-full-text/7B27FB667597
- Kuteesa (2022), *Design, construction and testing of a motorised forage chopper*, Makerere University repository. https://dissertations.mak.ac.ug/handle/20.500.12281/12498
- UC Davis / IDIN, *Forage Chopper* design project (2015). https://www.idin.org/sites/default/files/resources/UC%20Davis%20Forage%20Chopper.pdf
- FAO, *Unit 3 – Managing equipment in small-scale agro-industries*. https://www.fao.org/4/i0499e/i0499e00.pdf
- *Design and experiment of a new type of forage baling drying equipment based on harvesting and processing technology* (2023). https://www.aeeisp.com/zgnjhxb/en/article/doi/10.13733/j.jcam.issn.2095-5553.2023.07.016
- Review of forage harvest and post-harvest machinery, Forage Research (2020). https://forageresearch.in/wp-content/uploads/2020/07/1-9.pdf

## 11. Evidence and maturity labels

Use these labels consistently:
- **D0 — Concept:** idea or sketch; no calculations.
- **D1 — Preliminary design:** requirements and initial calculations; not build-ready.
- **D2 — Detailed prototype design:** drawings/BOM and hazard review drafted; requires independent review.
- **P0 — Prototype built:** physical machine exists; no validated performance claim.
- **P1 — Bench tested:** repeatable controlled tests documented.
- **P2 — Field tested:** realistic operating conditions and multiple runs documented.
- **R1 — Reproduced:** another team has independently reproduced key results.
- **C — Certified/compliant:** only when actual applicable third-party or legal certification evidence exists.

A design's open availability does not imply product certification, warranty, or fitness for a particular purpose. Each contributor remains responsible for safe engineering and lawful use.

## 12. Immediate work packages

- **WP-MECH-01:** collect and classify existing open/public research drawings and patents; record license and freedom-to-use status.
- **WP-MECH-02:** create CAD/BOM templates, naming convention and contribution checklist.
- **WP-MECH-03:** measure Pangola physical/mechanical properties across fresh, wilted and dried states.
- **WP-MECH-04:** develop M0/M1 chopper design brief and safety requirements.
- **WP-MECH-05:** design sheltered dryer airflow test rig and modular prototype brief.
- **WP-MECH-06:** compare bag silage filling/compaction concepts.
- **WP-MECH-07:** create pellet press test rig requirements and instrumentation plan.
- **WP-MECH-08:** develop shared test protocol, calibration and machine dataset.
- **WP-MECH-09:** develop community workshop/service-centre machinery modules.
- **WP-MECH-10:** industrial process integration, capacity balancing, automation and lifecycle analysis.

**Handoff instruction for future human and AI contributors:** Start by reading this document, Research Directions 06 and 11, the consolidated evidence map (Direction 10), `AGENTS.md`, and the dataset data dictionary. Choose one machine ID, retrieve primary sources, publish the design brief before drawing, record unknowns, and never describe an untested design as proven.
