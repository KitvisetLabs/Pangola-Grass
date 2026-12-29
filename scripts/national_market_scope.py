"""Historical all-forage aggregate and area denominator; not market prices."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-national-market-scope-v1.json"
def audit(d):
    return {"aggregate_value_per_reported_kg":round(d["forage_sales_total_THB"]/d["forage_total_kg"],4),
      "mean_sales":round(d["forage_sales_total_THB"]/d["years"],3),
      "mean_sales_rounded_gap":round(d["forage_sales_total_THB"]/d["years"])-d["printed_mean_sales_THB"],
      "area_change_2007_09_pct":round(100*(d["year2009_area_rai"]/d["year2007_area_rai"]-1),2),
      "pangola_share_pct":round(100*d["year2010_pangola_area_rai"]/d["year2010_total_area_rai"],2),
      "top_six_share_of_pangola_pct":round(100*d["top_six_pangola_area_sum"]/d["year2010_pangola_area_rai"],2),
      "pangola_price_known":False,"current_market_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
