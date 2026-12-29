"""Historical other-species commercial comparator, not current Pangola prices."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-yasothon2008-comparator-basis-v1.json"
def audit(d):
    out={}
    for k in ("establishment","later"):
        g=d[k];net=g["gross"]-g["cost"]
        out[k]={"net":net,"net_gap":net-g["net"],"gross_cost_ratio":round(g["gross"]/g["cost"],4),
        "survey_hh_net_product":round(net*d["survey_mean_area_ha"],2),
        "other_area_hypothetical_net_product":round(net*d["all_2006_mean_area_ha"],2)}
    return {"groups":out,"area_ratio":round(d["survey_mean_area_ha"]/d["all_2006_mean_area_ha"],4),"rice_net_known":False,"pangola_result":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
