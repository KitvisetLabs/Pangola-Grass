"""Independent arithmetic on historical DLD 2007 selected facts, no feeding advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5017-energy-basis-v1.json"
def audit(d):
    e=d["energy_daily_Mcal"]
    remainder=e["intake"]-e["feces"]-e["urine"]-e["methane"]
    implied= remainder/d["ME_hood_Mcal_kg_DM"]
    voluntary=d["voluntary_DMI_kg_day"]
    target=voluntary*d["collection_fraction_voluntary"]
    return {"adf_difference_pp":round(d["ADF_digestibility_table_percent"]-d["ADF_digestibility_body_percent"],2),
            "remainder":round(remainder,2),"energy_closure":round(remainder-e["remainder_reported"],2),
            "formula_me":round(d["DE_Mcal_kg_DM"]*.82,4),"implied_intake":round(implied,4),
            "voluntary_ratio":round(remainder/voluntary,4),"target_ratio":round(remainder/target,4),
            "collection_target":round(target,4),"unresolved_individual_denominator":True}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
