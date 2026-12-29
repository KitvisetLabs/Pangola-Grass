"""Selected source arithmetic; no fertilizer recommendation, dose or current cost."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-isuwan-chobtang-nitrogen-source-v1.json"
def audit(data):
    if data["current_market_observations"] or data["local_field_observations"]:raise ValueError("historical facts only")
    rows={r["rate"]:r for r in data["selected"]}
    if set(rows)!={0,16,32,64} or len(data["selected"])!=4 or data["regrowth_cuts"]!=4:raise ValueError("source scope mismatch")
    residual={str(rate):r["total"]-(r["first"]+4*r["regrowth"]) for rate,r in rows.items()}
    return {"total_minus_reconstructed_kg_rai":residual,
      "selected_total_difference_32_minus_16_kg_rai":rows[32]["total"]-rows[16]["total"],
      "selected_total_difference_64_minus_32_kg_rai":rows[64]["total"]-rows[32]["total"],
      "selected_total_difference_64_minus_control_kg_rai":rows[64]["total"]-rows[0]["total"],
      "current_price":None,"current_profit":None,"recommended_rate":None,"evidence_class":"calculated"}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
