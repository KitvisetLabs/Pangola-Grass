"""Other-species historical primary survey; accounting method only."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-oae2014-napier-chain-v1.json"
def audit(d):
    rows={}
    for r in d["rows"]:
        p,c,m,mc,net=(D(r[k]) for k in ("price","production","printed_margin","marketing","return"))
        rows[r["id"]]={"computed_margin":p-c,"printed_minus_computed":m-(p-c),"marketing_plus_return":mc+net,"net_after_both":p-c-mc}
    route=sum(map(D,d["route_percent"]))
    return {"rows":rows,"route_sum":route,"route_equals_sale_share":route==D(d["sale_percent"]),"use_sale_sum":D(d["self_percent"])+D(d["sale_percent"]),"actual_market_known":False}
