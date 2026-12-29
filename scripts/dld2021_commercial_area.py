"""Historical official administrative area scope, not traded output."""
from decimal import Decimal as D
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld2021-commercial-area-v1.json"
def audit(d):
    rea=tuple(a-b for a,b in zip(d["regional_total"],d["byproduct_total"]))
    item=tuple(sum(row[i] for row in d["crop_rows"]) for i in range(2))
    return {"regional_minus_byproduct":rea,"crop_item_totals":item,"crop_item_difference":tuple(a-b for a,b in zip(d["crop_total"],item)),"pangola_area_share":D(d["pangola"][0])/D(d["crop_total"][0]),"actual_market_known":False}
