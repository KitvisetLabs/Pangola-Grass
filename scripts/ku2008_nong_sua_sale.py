"""Historical interview-based sale statement, not verified paid/accepted lot."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-ku2008-nong-sua-sale-scope-v1.json"
def audit(d):
    return {"case_fraction_in_interviews":D(d["reported_seller_cases"])/D(d["depth_interviews"]),"case_selection_fraction":D(d["depth_interviews"])/D(d["training_sample"]),"historical_paid_unit_known":d["paid_amount"] is not None and d["accepted_mass"] is not None and D(d["accepted_mass"])>0,"historical_price_per_kg_known":d["bale_mass_kg"] is not None and D(d["bale_mass_kg"])>0,"actual_market_known":False}
