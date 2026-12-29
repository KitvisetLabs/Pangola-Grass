"""Historical displayed means weighted CP audit; no feed guidance."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2014-cattle-cp-v1.json"
RATION=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2014-cattle-ration-v1.json"
def audit(d,ration):
    rows={}
    for r in ration["rows"]:
        grass=D(r["forage"])*D(d["forage_cp"][r["id"]])
        supplement=D(r["concentrate"])*D(d["concentrate_cp"])+D(r["block"])*D(d["block_cp"])
        rows[r["id"]]={"whole_cp_g_per_kg_dm":(grass+supplement)/D(r["total"]),"supplement_cp_fraction":supplement/(grass+supplement)}
    return {"rows":rows,"hay_minus_fresh_cp":D(d["forage_cp"]["hay"])-D(d["forage_cp"]["fresh"]),"actual_market_known":False}
