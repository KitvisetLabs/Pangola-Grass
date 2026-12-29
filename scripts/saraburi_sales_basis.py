"""Historical report aggregate sales/cost arithmetic, not a current transaction."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-saraburi2007-silage-sales-basis-v1.json"
def audit(d):
    implied=d["mean_bags"]*d["approx_kg_bag"]*d["conclusion_mean_sale_THB_kg"]
    cost=d["table_cost_total_5_THB"]/d["n"]
    return {"implied_revenue_product_of_means":round(implied,2),"reported_minus_implied":round(d["reported_mean_revenue_THB"]-implied,2),
      "mean_listed_cost":round(cost,2),"reported_revenue_minus_listed_cost":round(d["reported_mean_revenue_THB"]-cost,2),
      "abstract_min_gap":round(d["table_cost_min_bag"]-d["abstract_cost_min_bag"],2),
      "abstract_max_gap":round(d["table_cost_max_bag"]-d["abstract_cost_max_bag"],2),"full_profit_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
