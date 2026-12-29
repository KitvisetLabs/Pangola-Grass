"""Historical trial ratio of means versus reported means: no feeding advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-chainat2009-dairy-cost-basis-v1.json"
def audit(d):
    out={}
    for g in d["groups"]:
        ratio=g["cost_day"]/g["milk_kg_day"]
        out[g["id"]]={"ratio_of_means":round(ratio,4),"reported_minus_ratio":round(g["reported_cost_milk"]-ratio,4),
          "implied_milk_value":round(g["reported_cost_milk"]+g["reported_income_after_feed"],2)}
    return {"groups":out,"ratio_order":sorted(out,key=lambda k:out[k]["ratio_of_means"]),
      "reported_order":[g["id"] for g in sorted(d["groups"],key=lambda x:x["reported_cost_milk"])],
      "unit_cost_significant":d["unit_cost_significant"]}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
