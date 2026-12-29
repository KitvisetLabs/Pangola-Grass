"""Historical source period interpretation, not application instructions."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-cmu2009-period-total-v1.json"
def audit(d):
    rows={}
    for k in ("n","p","k"):
        first,later,table=(D(d[x][k]) for x in ("first","later","table"))
        rows[k]={"first_plus_three":first+3*later,"four_regular":4*later,"table":table,"first_delta":first+3*later-table}
    return {"rows":rows,"actual_market_known":False}
