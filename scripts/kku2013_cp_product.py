"""Historical KKU alternate product-of-means, not measured CP yield."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2013-cp-product-v1.json"
def audit(d):
    p={r["age"]:D(r["dm"])*D(r["cp"])/100 for r in d["rows"]}
    alt=p.copy();alt[45]=D(d["rows"][2]["dm"])*D(d["cp45_alternate"])/100
    return {"table_products":p,"alternate_products":alt,"table_highest":max(p,key=p.get),"alternate_highest":max(alt,key=alt.get),"relative_acceptance_thresholds":(p[35]/p[45],alt[35]/alt[45]),"actual_cpy_measured":False,"actual_acceptance_known":False}
