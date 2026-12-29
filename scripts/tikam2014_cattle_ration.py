"""Historical ration denominator, not animal management advice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2014-cattle-ration-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        total,forage,concentrate,block=(D(r[k]) for k in ("total","forage","concentrate","block"))
        rows[r["id"]]={"closure":forage+concentrate+block-total,"supplement_dm":concentrate+block,"supplement_share":(concentrate+block)/total,"whole_dmi_per_reported_adg":total/D(r["adg"]),"forage_dmi_per_reported_adg":forage/D(r["adg"])}
    return {"rows":rows,"actual_market_known":False}
