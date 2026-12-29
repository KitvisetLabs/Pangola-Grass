"""Historical composition/reporting scope and regression arithmetic; no animal guidance."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r5014-composition-model-v1.json"
def audit(d):
    rows={}
    for x in d["rows"]:
        y=x["a"]+100*x["b"];tol=.0005*101+.005
        rows[x["id"]]={"display_equation_at_100":y,"reported":x["reported"],"rounding_compatible":abs(y-x["reported"])<=tol}
    return {"soy_cp_source_conflict":d["soy_abstract_cp"]!=d["soy_table_cp"],"hay_cp_as_is":d["hay_cp"]*d["hay_dm"]/100,"model_target_outside_observed":100>max(d["observed_hay_percent"]),"rows":rows,"actual_quality_or_feed_use_verified":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
