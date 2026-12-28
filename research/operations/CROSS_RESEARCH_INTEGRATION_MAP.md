# Cross-Research Integration Map — Pangola-Grass

Version 1.0.0 | Created 2026-12-28 | Conceptual integration architecture

## 1. Purpose

Study Pangola as a connected biological and economic system, not as isolated documents. This map links agronomy, feed, conservation, machinery, energy, materials, environment, markets and digital systems. No whole-chain performance is validated by this map.

## 2. System boundary

Potential chain: land and inputs → crop establishment → growth and harvest → fresh forage lots → fresh sale / hay / silage / feed products → livestock use → manure and residues → energy or materials conversion → digestate/ash/residues → soil return or regulated disposal.

At each node track mass, moisture, dry matter, nutrients, energy, emissions, costs, quality, generalized location and consent/ownership.

## 3. Integration workstreams

| ID | Streams | Key question | Shared variables | First evidence gate |
|---|---|---|---|---|
| INT-01 | Agronomy + forage quality + animal nutrition | Which harvest strategy maximizes useful feed value rather than fresh tonnes? | DM yield, CP, NDF, ADF, digestibility, maturity | PG-TASK-002/003 |
| INT-02 | Harvest + drying + machinery + economics | What process minimizes delivered cost per kg DM? | mass, moisture, DM loss, energy, labor, throughput, CAPEX/OPEX | PG-TASK-005/008/016 |
| INT-03 | Silage + feed safety + logistics | When can ensiling outperform hay in wet periods? | DM recovery, pH, acids, spoilage, storage and cost | PG-TASK-006/015/016 |
| INT-04 | Residues + biogas + soil fertility | Can residues create energy while nutrients are safely recycled? | VS/TS, methane, digestate nutrients, soil response | PG-TASK-009/017 |
| INT-05 | Fibre chemistry + materials + process safety | Which fractions justify further development? | cellulose, hemicellulose, lignin, yield, inputs, effluent, properties | PG-TASK-011/012 |
| INT-06 | Digital twin + field operations + supply network | Can traceability improve forecasting and reduce waste? | plot/lot IDs, timestamps, weights, quality and uncertainty | PG-TASK-013/014 |
| INT-07 | Market + logistics + distributed hubs + finance | What hub configuration is robust to seasonal supply and uncertain demand? | catchment, utilization, route cost, buyer specs and working capital | PG-TASK-015/016/018 |
| INT-08 | Whole-chain balance + LCA + economics | Which pathway creates net value after losses, energy and environmental burdens? | mass, energy, nutrients, emissions, costs and functional unit | PG-TASK-022 |

## 4. Rules against double counting

- A tonne of fresh grass is not a tonne of DM.
- Material allocated to feed cannot also be counted as available for energy or materials.
- Count collection, drying and storage losses once at the correct process node.
- Distinguish gross energy from net useful energy after parasitic loads.
- Separate co-product revenue from avoided-cost assumptions.
- Define environmental allocation before comparing pathways.
- State functional unit, system boundary, geography and time horizon.

## 5. Integration sequence

1. Build common plot, harvest-lot, batch and product IDs (PG-TASK-013).
2. Establish measured DM and quality baselines (PG-TASK-002/003).
3. Add conservation and machinery process data (PG-TASK-005/008).
4. Add market and delivered-cost evidence (PG-TASK-015/016).
5. Add residue conversion only after feed allocation and safety gates (PG-TASK-009/011).
6. Build an integrated mass/energy/economic model with uncertainty (PG-TASK-022).
7. Obtain external review before investment, environmental or scale-up claims.

## 6. Required outputs

Publish a versioned process flow and boundary; machine-readable data dictionary and examples; mass/DM/nutrient/energy balance with uncertainty; reproducible cost model and sensitivity; comparative environmental assessment; and decision log for advanced, deferred or rejected pathways.

All links are proposed integration tasks. There is no completed whole-chain dataset, validated digital twin, verified hub economics, Pangola-specific BMP dataset or industrial-scale material process claimed here.