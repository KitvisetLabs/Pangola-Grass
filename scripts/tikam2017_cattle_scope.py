"""Historical source scope, not an animal management or sales recommendation."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2017-cattle-scope-v1.json"
def audit(d):
    grass,m,m_dm=(D(d[key]) for key in ("grass_kg","molasses_kg","molasses_dm"))
    return {"days":sum(d["duration"]),"feeding_days":d["duration"][1],"initial_n":sum(d["initial_groups"]),"reported_n":sum(d["reported_groups"]),"added_dm_kg":m*m_dm,"incoming_mixture_kg":grass+m,"actual_market_known":False}
