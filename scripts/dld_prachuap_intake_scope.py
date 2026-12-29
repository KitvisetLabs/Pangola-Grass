"""Independent historical buyer abstract, not actual market or feeding advice."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld-prachuap-intake-v1.json"
def audit(d):
    total,hay,con,adg,fcr=map(D,(d["total_dm"],d["hay"],d["concentrate"],d["gain_kg"],d["fcr"]))
    return {"animals":d["farms"]*d["animals_per_farm"],"component_sum":str(hay+con),"difference":str(hay+con-total),"ratio_total":str(total/adg),"ratio_components":str((hay+con)/adg),"reported_fcr":str(fcr),"actual_current_market_known":False}
