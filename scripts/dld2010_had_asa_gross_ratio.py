"""Historical gross per reported yield; not observed paid accepted lot."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-had-asa-price-range-v1.json"
MARGIN=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-had-asa-margin-v1.json"
def audit(d,m):
    rows={}
    for r in m["rows"]:
        lo,hi=map(D,d["price_ranges"][r["id"].split("_")[0]])
        gross,y=D(r["gross"]),D(r["yield"])
        ratio=gross/y
        rows[r["id"]]={"gross_per_reported_yield":ratio,"inside_reported_price_range":lo<=ratio<=hi,"conditional_min_mass_fraction_at_max_price":gross/(y*hi)}
    return {"rows":rows,"actual_market_known":False}
