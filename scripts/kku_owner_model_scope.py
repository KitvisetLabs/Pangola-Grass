"""Historical interview proportions and separate owner model; not current price."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2007-owner-model-scope-v1.json"
def audit(d):
    h,m=d["sources"]
    pct=[h["pct_both_sales_and_feed"],h["pct_feed_only"],h["pct_sales_only"]]
    n=h["n"];counts=[round(n*p/100) for p in pct]
    hay=m["assumed_bales"]*(m["assumed_hay_sale_bale"]-m["assumed_hay_cost_bale"])
    return {"survey":{"approx_counts":counts,"approx_any_sales":counts[0]+counts[2],"approx_any_feed":counts[0]+counts[1],
       "cash_difference_if_periods_match":round(h["cash_revenue_THB_rai_year"]-h["cash_cost_THB_rai"],2),"full_profit_known":False},
       "owner_model":{"hay_listed_margin":hay,"fresh_receipts":m["assumed_fresh_receipts_rai"],"fresh_cost_max_to_equal_hay":m["assumed_fresh_receipts_rai"]-hay,
       "gross_receipts_all_area":m["area_rai"]*m["assumed_fresh_receipts_rai"],"actual_performance":False}}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
