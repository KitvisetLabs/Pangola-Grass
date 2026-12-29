"""Historical hay dry-matter basis and source-unit guard; no animal advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-wittayakun-2010-season-hay-v1.json"
def audit(d,wet_mass):
    if d["design"]!="observational" or type(wet_mass) not in (int,float) or wet_mass<=0:
        raise ValueError("invalid historical illustrative scope")
    vals=d["hay_dm_pct"]
    if len(vals)!=3 or any(type(v) not in (int,float) or not 0<v<=100 for v in vals):
        raise ValueError("invalid dm")
    return {"illustrative_dry_mass":[round(wet_mass*v/100,2) for v in vals],
            "dm_cool_minus_rain_pp":round(vals[0]-vals[2],2),
            "dm_significant":d["hay_dm_p"]<0.05,"cp_significant":d["hay_cp_p"]<0.05,
            "cf_significant":d["hay_cf_p"]<0.05,"p_significant":d["hay_phosphorus_p"]<0.05,
            "energy_unit_unresolved":d["energy_label"]=="Mcal/kg" and max(d["energy_printed"])>1000,
            "boundary":"historical samples only; no lot safety, feeding, price or current market"}
if __name__=="__main__": print(json.dumps(audit(json.loads(DATA.read_text()),100),indent=2))
