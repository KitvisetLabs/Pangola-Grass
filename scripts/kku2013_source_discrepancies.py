"""Historical Nakhon Sawan source scope: preserve prose/table contradictions."""
import json
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-kku2013-nakhon-sawan-v1.json"
def audit(d):
    t,p,y=map(D,(d["cp45_table"],d["cp45_prose"],d["yield45"]))
    return {"dm_table_increasing":all(a<b for a,b in zip(d["dm_pct"],d["dm_pct"][1:])),"cp45_gap_pp":t-p,"conditional_cp_yield_gap":y*(t-p)/100,"adf_significance_conflict":d["adf_table_significance"]!=d["adf_abstract_significance"],"ndf_citing_gap":D(d["ndf60_table"])-D(d["ndf60_dld2017_citing"]),"actual_lot_known":False}
