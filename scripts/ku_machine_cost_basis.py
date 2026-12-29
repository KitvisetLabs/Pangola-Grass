"""Historical machine-process cost basis, not full hay cost or current price."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-ku2005-machine-cost-basis-v1.json"
def audit(d):
    lo=d["low_machine_process_cost_per_bale"];hi=d["high_machine_process_cost_per_bale"];dm=d["nominal_bale_kg"]*(1-d["moisture_fraction"])
    return {"dry_mass_kg":round(dm,2),"range_per_nominal_dm_kg":[round(lo/dm,4),round(hi/dm,4)],
      "high_low_ratio":round(hi/lo,4),"incomplete_case_count":d["total_cases"]-d["complete_cases"],"mower_only_not_complete":True,"full_cost_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
