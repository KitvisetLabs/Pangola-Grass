"""Conditional historical CP yield per cut and paid-cost threshold."""
import json
from fractions import Fraction as F
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2017-cpy-cut-threshold-v1.json"
def audit(d,fixed_over_cut_cost=None):
    totals={r["id"]:F(r["cpy1"])+F(r["cpy2"]) for r in d["rows"]}
    cuts={r["id"]:r["cuts"] for r in d["rows"]}
    threshold=(cuts["30"]*totals["45"]-cuts["45"]*totals["30"])/(totals["30"]-totals["45"])
    x=None if fixed_over_cut_cost is None else F(fixed_over_cut_cost)
    if x is not None and x<0:raise ValueError("invalid")
    ranking=None if x is None else "tie" if x==threshold else "30" if x>threshold else "45"
    return {"total":totals,"per_cut":{k:totals[k]/cuts[k] for k in totals},"threshold":threshold,"conditional_30_vs_45":ranking,"actual_cost_known":False}
