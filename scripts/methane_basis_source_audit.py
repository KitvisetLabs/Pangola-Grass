"""Historical enteric methane denominator sensitivity; no animal or carbon advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-chobtang-2012-methane-basis-v1.json"
def audit(d):
    if d["n"]!=4 or d["crossover_periods"]!=2 or d["dmi_stat"]!="ns":
        raise ValueError("incompatible original scope")
    if any(v<=0 for v in d["dmi_kg_day"]) or any(not 0<v<=100 for v in d["dm_digestibility_pct"]):
        raise ValueError("invalid denominator")
    total=[round(m/i,2) for m,i in zip(d["methane_l_day"],d["dmi_kg_day"])]
    digestible=[round(m/(i*q/100),2) for m,i,q in zip(d["methane_l_day"],d["dmi_kg_day"],d["dm_digestibility_pct"])]
    return {"ratio_of_means_total_dmi":total,"ratio_of_means_digestible_dmi":digestible,
            "digestible_closeness":[round(abs(a-b),2) for a,b in zip(digestible,d["printed_l_kg_dmdi"])],
            "daily_descriptive_delta":d["methane_l_day"][0]-d["methane_l_day"][1],
            "boundary":"ratio of means not mean of individual ratios; no carbon credit, current feeding, price or animal claim"}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
