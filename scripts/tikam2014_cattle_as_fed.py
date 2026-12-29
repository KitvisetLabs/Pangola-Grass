"""Historical mass conversion only, not purchased mass or feeding guidance."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2014-cattle-as-fed-v1.json"
RATION=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2014-cattle-ration-v1.json"
def audit(d,ration):
    rows={}
    for r in ration["rows"]:
        f=D(r["forage"])/D(d["forage_dm"][r["id"]])
        c=D(r["concentrate"])/D(d["concentrate_dm"])
        b=D(r["block"])/D(d["block_dm"])
        rows[r["id"]]={"forage_as_fed":f,"supplement_as_fed":c+b,"total_as_fed":f+c+b}
    return {"rows":rows,"actual_market_known":False}
