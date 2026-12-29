"""Conditional historical product-mass coefficients only, no application advice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-product-mass-v1.json"
def audit(d):
    scenarios={}
    for k in ("compound","urea"):
        r,e=D(d["regular"][k]),D(d["establishment"][k])
        scenarios[k]={"four_regular":4*r,"establishment_plus_four":e+4*r,"establishment_plus_three":e+3*r}
    return {"product_mass":scenarios,"st_four_regular_urea":4*D(d["st_regular_urea"]),"stm_six_month_manure":D(d["stm_six_month_manure"]),"actual_market_known":False}
