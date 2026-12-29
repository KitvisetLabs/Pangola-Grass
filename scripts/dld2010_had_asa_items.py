"""Historical itemized production cost versus printed total, not actual invoice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2010-had-asa-items-v1.json"
def audit(d):
    return {"rows":{r["id"]:D(r["cost"])-sum(D(v) for v in r["items"]) for r in d["rows"]},"actual_market_known":False}
