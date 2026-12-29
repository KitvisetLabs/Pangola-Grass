"""Historical primary evidence, different units, not feeding advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2014-methane-scope-v1.json"
def audit(d):
    def relative(m):return round(100*(m["F4"]/m["F1"]-1),2)
    negatives=[k for k,v in d["energy_retention_table3"].items() if v<0]
    return {"daily_relative_pct":relative(d["methane_L_day"]),"consumed_relative_pct":relative(d["methane_L_kg_consumed"]),
        "digestible_relative_pct":relative(d["methane_L_kg_digestible"]),"table_negative":negatives,
        "abstract_conflict":d["english_abstract_negative_energy"] not in negatives,
        "conclusion_agrees":d["thai_conclusion_negative_energy"] in negatives,
        "methane_significant":any(p<.05 for p in d["methane_p"].values()),
        "digestibility_difference_pp":round(d["digestibility_pct"]["F4"]-d["digestibility_pct"]["F1"],1)}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
