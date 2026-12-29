"""Historical model-vs-observation audit; no commercial or feed advice."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tikam2015-gas-fit-v1.json"
def audit(d):
    rows={r["id"]:D(r["observed96"])-D(r["B"]) for r in d["rows"]}
    return {"observed_minus_fit":rows,"negative_lags":[r["id"] for r in d["rows"] if D(r["lag"])<0],"actual_market_known":False}
