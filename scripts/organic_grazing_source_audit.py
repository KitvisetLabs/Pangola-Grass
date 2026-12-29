"""Independent source claims and table scope; no grazing prescription or carbon credit."""
from decimal import Decimal
from pathlib import Path
import json
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld-2018-organic-grazing-source-v1.json"
def audit(data):
    if data["current_field_observations"] or data["current_market_observations"]:raise ValueError("source-only")
    v={k:Decimal(x) for k,x in data["selected"].items()}
    if any(not d.is_finite() or d<0 for d in v.values()):raise ValueError("invalid source")
    return {"t2_table_minus_en_abstract_kg_dm_rai":str(v["t2_dm_table"]-v["t2_dm_abstract_en"]),
      "thai_abstract_matches_table":v["t2_dm_table"]==v["t2_dm_abstract_th"],
      "t3_abstract_matches_average_not_year3":v["t3_density_abstract_en_year3"]==v["t3_density_table_three_year_avg"]!=v["t3_density_table_year3"],
      "printed_year3_p_below_005":v["density_p_year3"]<Decimal("0.05"),
      "printed_average_p_below_005":v["density_p_three_year_avg"]<Decimal("0.05"),
      "table_t1_minus_t3_kg_dm_rai":str(v["t1_dm_table"]-v["t3_dm_table"]),
      "current_grazing_recommendation":None,"current_price":None,"soil_carbon_credit_verified":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
