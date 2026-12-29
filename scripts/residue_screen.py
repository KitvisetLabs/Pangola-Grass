"""Historical soil source audit and synthetic non-diversion screening only."""
from decimal import Decimal,InvalidOperation
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld-2018-soil-residue-source-v1.json"
def audit(data):
    if data["current_field_observations"] or data["current_market_observations"]:raise ValueError("historical only")
    v={k:Decimal(x) for k,x in data["hay_soil_soc_MgC_rai"].items()}
    total=sum(v[k] for k in ("0-10","10-20","20-30"))
    return {"sum_layers_MgC_rai":str(total),"printed_total_MgC_rai":str(v["printed_total_0_30"]),
      "sum_minus_printed_MgC_rai":str(total-v["printed_total_0_30"]),
      "surface_decline":v["0-10"]<0,"carbon_credit_verified":False}
def residue_screen(record):
    result={"candidate_dry_kg":None,"actual_material_proven":False,"actual_water_yield":None,
      "current_cost":None,"diversion_authorized":False}
    if record.get("evidence_class")!="synthetic":return result|{"state":"not-synthetic"}
    if record.get("feed_and_soil_priorities_reviewed") is not True:return result|{"state":"priorities-unreviewed"}
    keys=("total_dry_kg","feed_reserved_kg","soil_return_reserved_kg","other_reserved_kg")
    if any(record.get(k) is None for k in keys):return result|{"state":"missing-mass"}
    try:
        if any(isinstance(record[k],bool) for k in keys):raise ValueError()
        v=[Decimal(str(record[k])) for k in keys]
        if any(not x.is_finite() or x<0 for x in v):raise ValueError()
    except (InvalidOperation,ValueError):return result|{"state":"invalid-mass"}
    residual=v[0]-sum(v[1:])
    if residual<0:return result|{"state":"overallocated"}
    return result|{"state":"synthetic-arithmetic-only","candidate_dry_kg":str(residual)}
