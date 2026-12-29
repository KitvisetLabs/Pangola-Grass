"""Historical sheep buyer-side denominator, not actual Pangola market."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2013-sheep-fcr-scope-v1.json"
def audit(d):
    return {"rows":{r["id"]:{"mean_ratio":r["dmi"]/r["adg"],"reported_fcr":r["fcr"],"gain_per_70d":r["weight_gain"]*1000/d["measured_days"],"gain_per_84d":r["weight_gain"]*1000/d["total_days"]} for r in d["rows"]},"raw_paired_known":False,"actual_market_known":False}
