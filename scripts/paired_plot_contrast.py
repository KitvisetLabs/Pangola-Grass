"""Paired plot metadata check and descriptive dry-matter/water contrast only."""
from decimal import Decimal,InvalidOperation
KEYS=("block_id","period_id","management_protocol_id","cultivar","soil_group","water_boundary")
def num(x):
    if isinstance(x,bool):raise ValueError("numeric input")
    try:d=Decimal(str(x))
    except InvalidOperation:raise ValueError("numeric input") from None
    if not d.is_finite() or d<0:raise ValueError("nonnegative finite input")
    return d
def dm_kg_rai(row):
    area=num(row["area_m2"]);mass=num(row["fresh_kg"]);moist=num(row["moisture_pct"])
    if area<=0 or moist>100:raise ValueError("invalid area/moisture")
    return mass*(1-moist/100)*1600/area
def compare(control,supplement):
    result={"state":"unmatched","dm_difference_kg_rai":None,"inlet_difference_l_rai":None,
            "marginal_water_productivity_kg_l":None,"current_market_price":None,
            "causal_effect_verified":False,"field_measurement_verified":False}
    for r in (control,supplement):
        if r.get("evidence_class") not in ("synthetic","field_observation") or (r.get("evidence_class")=="field_observation" and r.get("public_release_permission")!="permitted"):
            return result|{"state":"permission-or-class"}
    if control.get("evidence_class")!=supplement.get("evidence_class"):return result|{"state":"mixed-evidence"}
    if any(not control.get(k) or control[k]!=supplement.get(k) for k in KEYS) or control["water_boundary"]!="field_inlet":return result
    if control.get("treatment")!="control" or supplement.get("treatment")!="supplement":return result
    if not control.get("plot_id") or not supplement.get("plot_id") or control["plot_id"]==supplement["plot_id"]:return result
    try:
        if num(control["area_m2"])!=num(supplement["area_m2"]):return result
        delta=dm_kg_rai(supplement)-dm_kg_rai(control)
    except (ValueError,KeyError):return result|{"state":"invalid-dm-input"}
    result=result|{"state":"descriptive-dm-only","dm_difference_kg_rai":str(delta)}
    if any(r.get("inlet_l") is None for r in (control,supplement)):return result
    try:
        diff=(num(supplement["inlet_l"])-num(control["inlet_l"]))*1600/num(control["area_m2"])
    except (ValueError,KeyError):return result|{"state":"invalid-water-input"}
    return result|{"state":"descriptive-water-and-dm","inlet_difference_l_rai":str(diff)}
