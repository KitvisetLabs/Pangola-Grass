"""Historical establishment audit and scenario-only quantity arithmetic; no price forecast."""
from decimal import Decimal
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "datasets/derived/pg-task-001-015-planting-rate-source-audit-v1.json"

def positive_decimal(x):
    if isinstance(x, bool):
        raise ValueError("Booleans are not quantities")
    d = Decimal(str(x))
    if not d.is_finite() or d <= 0:
        raise ValueError("Quantity must be finite and positive")
    return d

def plant_mass_kg(area_m2, rate_kg_rai):
    return positive_decimal(area_m2) * positive_decimal(rate_kg_rai) / Decimal(1600)

def audit(data):
    rows = {r["rate_kg_rai"]: r for r in data["selected_facts"]}
    if len(rows) != len(data["selected_facts"]):
        raise ValueError("Duplicate source rate")
    if data["market_observations"] or data["local_field_observations"]:
        raise ValueError("Historical source audit must not contain observations")
    observed = {f: min(r[f] for r in rows.values()) for f in
                ("y2_dm_kg_rai", "annual_mean_dm_kg_rai")}
    differences = {f: data["abstract_reported_minimums"][f] - value
                   for f, value in observed.items()}
    c = data["historical_cost"]
    for row in (rows[150], rows[500]):
        expected = c["non_stem_thb_rai"] + c["stem_thb_kg"] * row["rate_kg_rai"]
        if row["initial_cost_thb_rai"] != expected:
            raise ValueError("Historical initial cost decomposition mismatch")
    return {
        "selected_rows_minimums": observed,
        "abstract_minus_selected_rows_kg_rai": differences,
        "historical_cost_delta_150_to_500_thb_rai":
            rows[500]["initial_cost_thb_rai"] - rows[150]["initial_cost_thb_rai"],
        "plant_material_delta_150_to_500_kg_rai": 350,
        "one_quarter_rai_cuttings_kg": {str(r): str(plant_mass_kg(400, r))
                                       for r in (150, 400, 500)},
        "current_price_or_revenue": None,
        "evidence_class": "calculated"
    }

if __name__ == "__main__":
    print(json.dumps(audit(json.loads(DATA_PATH.read_text())), indent=2))
