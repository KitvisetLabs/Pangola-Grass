"""Historical Saraburi cut-age source discrepancy and paid cut denominator."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2017-cut-age-scope-v1.json"
def audit(d):
    ratio=d["dm60_year1"]/d["fresh60_year1"]*100
    mean=d["mean_fresh"];dm=d["mean_dm"];cuts=d["cut_count_two_year"]
    groups=d["year2_dm_groups"]
    return {"prose_table_dm_gap":d["dm60_table"]-d["dm60_prose"],"annual_mass_ratio_pct":ratio,"fresh_30_minus_45":mean["day30"]-mean["day45"],"dm_45_minus_30":dm["day45"]-dm["day30"],"dm_per_cut":{k:2*dm[k]/cuts[k] for k in dm},"year2_30_60_share_group":bool(set(groups["day30"])&set(groups["day60"])),"actual_paid_cost_known":False}
