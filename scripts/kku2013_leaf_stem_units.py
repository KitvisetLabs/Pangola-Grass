"""Historical leaf/stem table label conflict, not measured shares."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2013-leaf-stem-units-v1.json"
def audit(d):
    out={}
    for age,leaf,stem,ratio in d["rows"]:
        out[str(age)]={"sum":leaf+stem,"leaf_over_100":leaf>100,"ratio_reconstructed":float(D(leaf)/D(stem)),"reported_ratio":ratio}
    return {"rows":out,"actual_units_known":False,"actual_quality_known":False}
