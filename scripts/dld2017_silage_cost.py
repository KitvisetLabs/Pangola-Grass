"""Historical DLD silage cost denominator; no current economics or safety."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2017-silage-cost-v1.json"
def audit(d):
    fresh=d["listed_input_cost"]/d["annual_fresh_kg"]
    process=sum(d["process_display"])
    chop=(d["chop_labor"]+d["chop_fuel_liters"]*d["chop_fuel_unit"])/d["chop_kg"]
    container=d["container_cost"]/(d["container_years"]*d["uses_per_year"]*d["nominal_kg_use"])
    return {"fresh_unit_exact":fresh,"display_silage_reconstructed":d["display_fresh_unit"]+process,
          "chop_exact":chop,"container_exact":container,
          "mixed_precision_unit":fresh+process-d["process_display"][1]+chop,
          "actual_saleable_unit_known":False,"full_cost_known":False}
def container_condition(d,*,uses,kg):
    if type(uses) is not int or uses<=0 or type(kg) not in (int,float) or not 0<kg<=d["nominal_kg_use"]:raise ValueError("unsupported assumption")
    return d["container_cost"]/(d["container_years"]*uses*kg)
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
