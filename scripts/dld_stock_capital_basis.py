"""Historical capacity/capital mismatch in hypothetical same-grade inventory."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-stock-capital-basis-v1.json"
def audit(d):
    area,stock,capital=d["area_rai"],d["storage_bales"],d["purchase_capital_THB"]
    if min(area,stock,capital)<=0:raise ValueError("positive inputs required")
    lo,hi=d["historical_grade_A_bale_cost_range"]
    if not 0<lo<=hi:raise ValueError("invalid cost bounds")
    return {"storage_bales_per_rai":stock/area,"capital_per_rai":capital/area,"capital_per_storage_bale":capital/stock,
      "hypothetical_stock_purchase_cost":[stock*lo,stock*hi],"hypothetical_shortfall":[stock*lo-capital,stock*hi-capital],
      "hypothetical_max_bales":[int(capital//hi),int(capital//lo)],"actual_financing_need_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
