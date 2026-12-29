"""Historical stage capacity upper bound, not actual throughput or procurement."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-ku2005-machine-bottleneck-v1.json"
def cap(c):
    m={k:c[k] for k in ("mow","rake","bale")}
    if any(x<=0 for x in m.values()):raise ValueError("invalid capacities")
    stage=min(m,key=m.get)
    return {"bottleneck":stage,"ideal_cap":m[stage],"bale_doubled_cap":min(m["mow"],m["rake"],2*m["bale"])}
def audit(d):
    return {"cases":{c["id"]:cap(c) for c in d["cases"]},
      "abstract_nominal_DM":round(d["nominal_mass"]*(1-d["abstract_moisture"]),4),
      "body_nominal_DM":round(d["nominal_mass"]*(1-d["body_moisture"]),4),"actual_throughput_known":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
