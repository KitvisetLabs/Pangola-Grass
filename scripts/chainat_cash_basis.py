"""Historical cash-only cost, hypothetical DM and loss, not current price."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-chainat2010-cash-basis-v1.json"
def unit_cash(cost,hay,dm,loss=0):
    if not(cost>=0 and hay>0 and 0<dm<=1 and 0<=loss<1):raise ValueError("invalid denominator")
    return round(cost/(hay*dm*(1-loss)),4)
def audit(d):
    return {k:{"cash_per_hay_kg":unit_cash(d[k]["annual_cash_THB_rai"],d[k]["annual_hay_kg_rai"],1),
       "hypothetical_DM_cash_per_kg":unit_cash(d[k]["annual_cash_THB_rai"],d[k]["annual_hay_kg_rai"],d["illustrative_DM_fraction"]),
       "hypothetical_10pct_loss_DM_cash_per_kg":unit_cash(d[k]["annual_cash_THB_rai"],d[k]["annual_hay_kg_rai"],d["illustrative_DM_fraction"],.1),
       "full_cost_known":False} for k in ("first","later")}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
