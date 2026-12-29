"""Historical aggregate physical output and cash receipt denominators are different."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2007-cash-fresh-scope-v1.json"
def audit(d):
    mass=D(d["mean_fresh_per_cut"])*D(d["mean_cuts_year"]);receipt=D(d["cash_receipts_year"])
    lo,hi=map(D,d["fresh_price_historical"])
    return {"conditional_product_of_means":str(mass),"conditional_all_fresh_sale_range":[str(mass*lo),str(mass*hi)],"conditional_cash_over_all_fresh_range":[str(receipt/(mass*hi)),str(receipt/(mass*lo))],"actual_marketed_fraction_known":False,"actual_current_price_known":False}
