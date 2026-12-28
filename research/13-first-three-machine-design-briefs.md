# Research Direction 13 — First Three Open Machine Design Briefs
# ทิศทางวิจัย 13 — ข้อกำหนดออกแบบเครื่องจักรต้นแบบ 3 ระบบแรก

**Status:** D1 design briefs / preliminary engineering research. These are not fabrication-ready drawings, certified machines, or validated Pangola performance results.
**Purpose:** Convert Research Direction 12 into concrete, reproducible machine projects. Each project will ultimately publish dimensioned drawings, editable CAD, BOM, fabrication sequence, operating manual, safety file and measured test data.

## Design basis shared by all three projects

### Feedstock characterization required before final sizing
Pangola changes considerably with harvest age, season, moisture, stem/leaf ratio and handling. Before fixing blade geometry, fan pressure, chamber size or compaction force, measure representative batches:
- Fresh and wilted: wet-basis moisture, stem diameter, stem/leaf ratio, bulk density, cut/shear behaviour and foreign material.
- Partially dried hay: moisture distribution, leaf shatter, bulk density, friction, bale recovery and dust.
- Record variety/source, harvest age, field condition, sampling method, instrument and calibration, replicate and uncertainty.

### Scale ladder and how to compare
- **M0:** manual/foot-powered demonstrator or hand tools.
- **M1:** small-farm machine, repairable locally.
- **M2:** community/cooperative machine with shared operator and maintenance.
- **M3:** service-centre continuous/batch equipment.
- **M4:** industrial line with automation and process safety systems.

Capacity values in cited studies are reference results for other forage materials and specific machines, not Pangola targets or promises. Set acceptance targets after user interviews, demand assessment, power availability and baseline trials.

---

# Project MACH-CHOP-001 — Adjustable forage chopper

## 1. Function and user problem
Cut fresh Pangola, wilted forage and selected dry forage into controlled lengths for feeding or silage preparation. The machine must reduce repetitive manual cutting while minimizing uncut material, leaf loss, plugging and unsafe hand access.

## 2. Proposed architecture
A modular chopper with:
1. Long feed chute and guarded infeed throat.
2. Optional feed roller pair with adjustable gap/speed for controlled feed rate.
3. Replaceable cutting rotor or flywheel with balanced blade holders.
4. Fixed counter-knife/anvil with adjustable clearance.
5. Enclosed cutting chamber and replaceable wear liner.
6. Discharge chute directed away from operator.
7. Belt/chain/gear drive with full guarding.
8. Emergency stop, overload protection and lockable energy isolation.
9. Optional screen/deflector only where particle-size testing shows it is needed.

Two cutting architectures should be compared before selecting a production design:
- **Cylindrical/drum cutter:** potentially compact and suitable for a small machine.
- **Flywheel/disc cutter:** can support chopping and material throwing but requires careful rotor balancing and guarding.

Do not choose a rotor speed or blade count by copying another machine. Calculate cutting speed, impact energy, shaft torque, bearing loads, fatigue, rotor critical speed and drive power from measured Pangola properties and prototype tests.

## 3. Scale variants
| Variant | Concept | Research objective |
|---|---|---|
| CHOP-M0 | Hand/foot-operated shear or guarded lever cutter | Establish cut quality and ergonomic baseline; not a high-throughput machine |
| CHOP-M1 | Single-phase motor or small engine, portable frame | Small farm; low-cost maintenance and safe feeding |
| CHOP-M2 | Larger feed rollers, modular rotor, shared motor/tractor PTO option | Cooperative throughput and reduced labour per tonne |
| CHOP-M3 | Powered infeed conveyor, variable-speed feed, load monitoring | Service-centre operation and repeatability |
| CHOP-M4 | Integrated harvester/chopper or industrial feed-preparation line | Continuous flow, automation, uptime and process integration |

## 4. Engineering calculations to publish
- Theoretical throughput from feed cross-section × feed velocity × bulk density; compare with measured throughput.
- Blade tip speed and rotor kinetic energy; include overspeed and containment assessment.
- Cutting force/torque from instrumented tests on representative stems.
- Shaft torsion and bending, key/spline, bearing life, frame and weld fatigue.
- Motor power and starting current; belt/gear ratio and service factor.
- Feed roller nip geometry and anti-entanglement guarding.
- Particle-length distribution, accepted fraction and mass balance.
- Vibration, noise, dust and operator exposure.

No shaft diameter, blade dimensions, rotor rpm or motor rating should be treated as final until the calculations and material tests are complete.

## 5. Prototype test matrix
Test fresh, wilted and partially dried Pangola separately. Suggested independent variables:
- Moisture class (measured, not assumed).
- Feed rate (controlled low/medium/high).
- Feed roller speed and gap.
- Rotor speed within engineered safe limits.
- Blade/counter-knife clearance and blade sharpness.
- Cutting architecture (drum vs flywheel) if both prototypes are available.

Measure:
- kg/h input and accepted output; kg/h rejected/un-cut fraction.
- Cut-length distribution (mean, median, standard deviation and percentage within target bands).
- Mass recovery and leaf loss.
- kWh/t or fuel/t, labour-hours/t, jam count, stoppage time.
- Noise dB(A), vibration, bearing temperature and blade wear.
- Repeat at least three independent runs per condition; randomize treatment order where practical.

## 6. Safety gates
Use a long feed throat or guarded powered feed rollers so hands cannot reach the cutting rotor. Provide fixed/interlocked guards, emergency stop, restart prevention after power loss, safe jam-clearing tool, lockout/tagout, rotor stop-time assessment, blade-retention inspection and safe lifting points. Never open the chamber until the rotor is fully stopped and isolated.

## 7. Research precedent
- Kuteesa (2022), Makerere University: a 2 hp single-phase motorized forage chopper was tested on elephant grass and maize; reported capacity 381.549 kg/h for elephant grass, with 67.4% cutting efficiency. The result is a study-specific reference, not a Pangola prediction. https://dissertations.mak.ac.ug/handle/20.500.12281/12498
- Adong (2020), Busitema University: improved chopper design based on feed and cutting units, rollers, blade shaft and frame; reported design values and 78.4% efficiency for its test context. https://ir.busitema.ac.ug/items/6a1392e9-ff67-42e8-b50c-3643dfbcf255
- Balayo et al. (2017): tested pulley diameter effects on a Napier forage chopper; throughput, recovery and efficiency responded differently, demonstrating why optimization must consider more than throughput. https://ijhss.net/index.php/ijhss/article/view/252
- FAO crop-residue machinery overview describes cylinder and flywheel chopper families and their different scale/use cases. https://www.fao.org/4/y1936e/y1936e0c.htm

---

# Project MACH-DRY-001 — Modular sheltered forced-air hay dryer

## 1. Function and user problem
Complete drying of partially field-wilted or sheltered-wilted forage while reducing rain exposure, drying variability, leaf loss and spoilage risk. The dryer is not intended to accept arbitrarily wet freshly cut grass as though it were already hay. Wet-grass drying requires a separate high-energy drying study.

## 2. Proposed architecture
A modular system:
1. Roofed, rain-protected drying bay with drainage and washable surfaces.
2. Raised perforated floor or interchangeable trays/cassettes.
3. Sealed plenum beneath the drying bed.
4. Fan selected from measured system resistance and required airflow.
5. Main duct and balancing dampers to distribute air uniformly.
6. Inlet filter/screen and weather protection.
7. Optional solar preheating or heat-pump/dehumidification module as separate research variants.
8. Temperature, relative humidity, static pressure and airflow measurement points.
9. Moisture sampling grid and safe unloading/handling equipment.
10. Optional PLC/VFD control for M3/M4 variants.

Prototype options:
- D1A: low-cost raised mesh rack + ambient forced air.
- D1B: modular perforated-floor bin with plenum and fan.
- D1C: multi-tray tunnel with controlled air recirculation.
- D1D: solar-assisted or heat-pump variant; compare energy and drying uniformity.

## 3. Critical design distinction: hay curing vs wet-grass dehydration
Ontario's barn-hay guidance describes forced air through partially dried hay and explicitly cautions that a barn dryer is intended to finish curing tough/damp hay, not to dry wet hay. It provides airflow guidance by hay moisture class: below 25%, 80 L/s per tonne; 25–30%, 160 L/s/t; 30–35%, 260 L/s/t, and notes risk above 30%. These figures are a reference for that system and context, not a universal Pangola specification. Validate bed depth, airflow, pressure drop, fan curve and moisture conditions for each design. https://www.ontario.ca/page/constructing-barn-hay-dryer

## 4. Scale variants
| Variant | Concept | Research objective |
|---|---|---|
| DRY-M0 | Raised mesh racks, manual turning, moisture sampling | Lowest-cost baseline; quantify labour and weather exposure |
| DRY-M1 | One modular bin with fan/plenum | Small farm; uniform drying and simple service |
| DRY-M2 | Multiple bins sharing fan/duct with balancing dampers | Community drying centre; batch scheduling |
| DRY-M3 | Tunnel/multi-tray dryer, sensors and VFD | Service centre; control throughput and energy |
| DRY-M4 | Continuous belt/industrial dryer or engineered heat-pump system | Industrial integration and lifecycle energy efficiency |

## 5. Engineering calculations to publish
- Water-removal mass balance: dry matter conserved as a first approximation, adjusted for measured handling loss.
- Required dry-air mass flow and volumetric airflow at actual temperature/pressure.
- Bed pressure drop as a function of crop depth, moisture, compaction and airflow.
- Fan operating point from fan curve and complete system resistance, not free-air rating alone.
- Duct/plenum sizing and airflow uniformity across bed area.
- Heat balance and specific energy consumption (kWh per kg water removed and kWh/t product).
- Drying kinetics, moisture gradients and equilibrium moisture under local ambient humidity.
- Structural loading of wet crop, trays, floor, roof and handling equipment.

## 6. Test protocol
Compare M0 rack, M1 forced-air bin and any solar/heat-pump variant using matched forage batches:
- Record initial moisture (wet basis), dry matter, mass, bed depth, bulk density and weather.
- Sample at fixed locations and depths on a repeatable schedule.
- Record inlet/outlet temperature and RH, static pressure, airflow, fan power and any thermal input.
- Record mass at intervals, drying time, final moisture distribution, leaf loss, colour/odour, visible mould and storage stability.
- Calculate kg water removed, kWh/kg water removed, kWh/t, labour-hours/t and cost per kg saleable dry matter.
- Use at least three independent batches per treatment; include a no-forced-air control when feasible.

## 7. Safety and quality gates
Provide guards for fans and belts, safe electrical isolation, weatherproof wiring, structural load review, fire prevention, clean air intake, temperature alarms for heated systems and safe access to elevated trays. Do not use direct combustion exhaust as drying air for animal feed. Keep fuel/combustion equipment separated from feed-contact areas. Confirm storage moisture using calibrated instruments and representative samples.

## 8. Research precedent
- Ontario Ministry of Agriculture, Food and Agribusiness, *Constructing a barn hay dryer* (2021): design considerations include floor sealing, airflow, fan, air distribution, system design and operation. https://www.ontario.ca/page/constructing-barn-hay-dryer
- University of Guelph forage extension material includes practical barn-dryer air-distribution design diagrams and duct guidance. https://www.plant.uoguelph.ca/sites/default/files/forages/documents/S9-Barn%20hay%20drying-88-110.pdf
- Agriculture and Agri-Food Canada, *Handling agricultural materials: Storage and conditioning of grain and forage* discusses airflow distribution and static pressure in forage drying systems. https://publications.gc.ca/collections/collection_2014/aac-aafc/agrhist/A15-1855-1990-eng.pdf

---

# Project MACH-Bale-001 — Modular hay press and baler family

## 1. Function and user problem
Densify dry forage into consistent, storable and transportable packages. Design options must match where the forage is located: stationary press at a collection centre, mobile baler brought to growers, or field baler that collects and forms bales.

## 2. Proposed architecture
Three distinct machine families should be researched, not treated as one machine:
- **Stationary press:** crop is delivered to a fixed machine; suited to a shed or aggregation centre.
- **Mobile/stationary-at-field baler:** machine moves to raw material, but may require manual or conveyor feeding.
- **Field pickup baler:** gathers windrowed hay and forms bales in one operation; more complex and requires tractor/power and field mobility.

For the initial smallholder prototype, evaluate a guarded manual/hydraulic chamber press with:
1. Feed hopper and anti-reach guard.
2. Bale chamber with replaceable wear surfaces.
3. Guided platen and mechanically retained frame.
4. Hydraulic cylinder/pump or engineered mechanical toggle.
5. Pressure gauge and relief valve; pressure-limiting system.
6. Bale-size adjustment and positive mechanical restraint.
7. Safe bale ejection and tying/strapping points.
8. Full guarding around pinch/crush zones and an exclusion zone during pressing.

Hydraulic pressure alone must not be treated as proof of bale density. Measure bale dimensions, mass, moisture and spring-back after release.

## 3. Scale variants
| Variant | Concept | Research objective |
|---|---|---|
| BALE-M0 | Manual lever/hand press for small demonstration packs | Ergonomics and low-volume packing |
| BALE-M1 | Manual or hydraulic stationary press | Farm-level hay package and repairability |
| BALE-M2 | Mobile baler or shared PTO stationary press | Cooperative service and transport economics |
| BALE-M3 | Powered feed conveyor + stationary press + automatic tie | Regional collection centre |
| BALE-M4 | Field pickup baler or industrial continuous compaction line | High throughput, density control and automation |

## 4. Engineering calculations to publish
- Required platen force from target pressure × effective bale face area, including friction and losses.
- Hydraulic cylinder bore, working pressure, flow rate, power, duty cycle and relief setting.
- Frame stress, buckling, weld fatigue, platen deflection, guide loads and foundation loads.
- Chamber friction, crop spring-back, bale expansion and tie/strap strength.
- Bale density on wet basis and dry-matter basis; always state moisture basis.
- Cycle time, kg/h, labour-hours/t, energy/t, bale uniformity and damage rate.
- Risk assessment for stored hydraulic energy and uncontrolled platen movement.

Do not publish a working pressure or cylinder size as a build instruction until structural calculations, component ratings and independent engineering review are complete.

## 5. Test protocol
For each forage moisture class and machine configuration:
- Record input mass, moisture, dry matter and particle length.
- Measure chamber dimensions, platen pressure/force, cycle time and energy.
- Weigh each bale and measure dimensions immediately and after defined spring-back intervals.
- Calculate wet-basis and DM-basis density, bale-to-bale coefficient of variation, material loss and tie failures.
- Test handling durability and storage behaviour; do not assume higher density always means better feed quality.
- Compare cost/t saleable DM including labour, power, maintenance, straps/twine, depreciation and transport.

## 6. Research precedent
Sahay and Pathak (2013) compared stationary, movable and field balers for different hay materials. Reported outputs were 0.045, 0.21 and 0.86 t/h respectively in their test context. Their paper illustrates the trade-off between moving material to a stationary press and moving the machine to the material; these rates and costs are not Pangola performance estimates. https://epubs.icar.org.in/index.php/JAE/article/view/26516
A separate study of a continuous compaction large-square baler investigated auger/conical-roller compaction and feedback control of bale density. It is an industrial design precedent, not a direct blueprint for a smallholder press. https://www.sciencedirect.com/science/article/pii/S0168169919311019

## 7. Safety and quality gates
Hydraulic systems require rated hoses/fittings, pressure relief, guarded moving parts, safe load retention and documented inspection. Never place any body part inside the chamber or beneath an unsupported platen. Provide mechanical blocking for maintenance. Establish exclusion zones during pressing and bale ejection. Inspect straps/twine and bale stability before handling.

---

# Cross-machine comparison and integration

## 1. Common data sheet
For every run, capture:
- machine_id, revision, scale, operator code, date, location code;
- feedstock source code, harvest date/age, moisture wet basis, DM, stem/leaf ratio and batch mass;
- machine settings, power source, rated/measured power, operating time and stoppages;
- input/output/reject mass, output quality, energy, labour, noise, vibration and safety observations;
- calibration, replicate, raw-data location, photo/video permissions and reviewer.

## 2. Interface requirements
The three machines should be designed as a connected process:
1. Chopper output cut-length distribution must match the intended feeding/silage/drying route.
2. Dryer output moisture and uniformity must match the downstream baler/storage specification.
3. Bale dimensions, density and package mass must match available handling equipment, vehicle limits and buyer requirements.

Publish interface dimensions and material-flow rates only after prototype measurements. Do not force all processes into one fixed production line; support modular bypasses and alternate routes.

## 3. First build sequence
1. Collect user requirements and measure Pangola properties.
2. Complete risk assessment and design calculations.
3. Produce CAD assembly and dimensioned drawings.
4. Review BOM and local part availability.
5. Fabricate guarded test rigs and verify no-load vibration/temperature.
6. Conduct controlled feedstock tests and publish all results, including failures.
7. Revise drawings and release the next revision with changelog.

## 4. Minimum deliverables for each machine release
- Requirements and design calculations.
- Dimensioned PDF drawings, DXF and STEP files.
- Editable source CAD where licensing permits.
- BOM with dated local price quotations and alternatives.
- Fabrication and inspection instructions.
- Electrical/hydraulic/control schematics.
- Operation, maintenance and troubleshooting manual.
- Risk assessment and safe-work procedure.
- Test protocol, raw data and analysis notebook.
- Version history, open issues and reviewer comments.

## 5. Work packages
- **WP-CHOP-01:** Pangola stem/leaf mechanical-property testing and baseline hand-chop comparison.
- **WP-CHOP-02:** guarded feed-throat and roller concept; rotor/counter-knife concept comparison.
- **WP-DRY-01:** modular bin and perforated-floor airflow test rig.
- **WP-DRY-02:** local ambient data collection, fan curves and bed pressure-drop tests.
- **WP-BALE-01:** low-volume manual/hydraulic press requirements and risk calculations.
- **WP-BALE-02:** stationary vs mobile service model and bale density/handling tests.
- **WP-SYS-01:** common machine data schema and instrument calibration plan.
- **WP-SYS-02:** connect process mass balance, energy, labour and cost models.

## 6. Evidence status
This document is a literature-informed design brief. It contains no completed Pangola-specific machine drawings, no fabricated prototype, no field performance results and no safety certification. All reported study values belong to their original study materials and conditions. The next engineering stage must produce calculations, CAD, drawings and reviewed safety files before fabrication.

## References
1. Kuteesa, B.K. (2022). *Design, construction and testing of a motorised forage chopper*. Makerere University. https://dissertations.mak.ac.ug/handle/20.500.12281/12498
2. Adong, D. (2020). *Design and fabrication of an improved forage chopper*. Busitema University. https://ir.busitema.ac.ug/items/6a1392e9-ff67-42e8-b50c-3643dfbcf255
3. Balayo, S.A. et al. (2017). *Design, Fabrication, and Evaluation of Forage Chopper Machine using three Different Diameter Pulleys*. https://ijhss.net/index.php/ijhss/article/view/252
4. FAO. *Crop residue processing machines*. https://www.fao.org/4/y1936e/y1936e0c.htm
5. Ontario Ministry of Agriculture, Food and Agribusiness (2021). *Constructing a barn hay dryer*. https://www.ontario.ca/page/constructing-barn-hay-dryer
6. University of Guelph. *Barn hay drying*. https://www.plant.uoguelph.ca/sites/default/files/forages/documents/S9-Barn%20hay%20drying-88-110.pdf
7. Sahay, C.S. & Pathak, P.K. (2013). *Comparative Performance of Hay Densification Machines*. Journal of Agricultural Engineering, 49(3). https://epubs.icar.org.in/index.php/JAE/article/view/26516
8. Flick, D.E. et al. (2019). *Control system for a continuous compaction large square baler*. Computers and Electronics in Agriculture. https://doi.org/10.1016/j.compag.2019.104969
