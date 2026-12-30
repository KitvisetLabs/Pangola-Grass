"""Historical published percentages; integer count reconstruction is conditional."""
from decimal import Decimal as D,ROUND_HALF_UP
def candidates(pct,n=130):
    return [k for k in range(n+1) if (D(k)*100/D(n)).quantize(D(".1"),rounding=ROUND_HALF_UP)==D(pct)]
def compare():
    return {"own_and_sale":candidates("50.8"),"own_only":candidates("46.1"),
            "sale_only":candidates("3.1"),"candidate_own_only_if_60":(D(60)*100/D(130)).quantize(D(".1"),rounding=ROUND_HALF_UP),
            "raw_counts_verified":False,"paid_lots_verified":False}
