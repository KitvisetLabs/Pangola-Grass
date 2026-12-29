"""Cached historical official product-purpose scope; no paid accepted lot."""
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-moac2025-chainat-purpose-v1.json"
def audit(d):
    rows={r["id"]:r for r in d["rows"]}
    forage=rows["fresh_sale"]["reported_tonnes"]+rows["hay_sale"]["reported_tonnes"]
    all_sales=forage+rows["planting_material"]["reported_tonnes"]
    return {"forage_sale_category_label_tonnes":forage,"including_planting_material":all_sales,"headline_closes":all_sales==d["headline_sale_tonnes"],"own_feed_label_tonnes":rows["own_feed"]["reported_tonnes"],"actual_market_known":False}
