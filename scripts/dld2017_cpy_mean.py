"""Historical protein yield: mean-product not necessarily mean of paired products."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2017-cpy-mean-v1.json"
def audit(d):
    result={}
    for r in d["rows"]:
        dm,cp,reported=map(D,(r["dm"],r["cp"],r["cpy"]))
        product=dm*cp/100
        lo=(dm-D(".005"))*(cp-D(".005"))/100
        hi=(dm+D(".005"))*(cp+D(".005"))/100
        result[r["id"]]={"product":str(product),"difference":str(product-reported),"rounding_overlap":lo<=reported+D(".005") and hi>=reported-D(".005")}
    return {"rows":result,"narrative_table_gap":str(D(d["rows"][3]["cpy"])-D(d["year2_30_narrative"])),"paired_raw_known":False,"actual_cost_known":False}
