"""Historical quality basis comparison: not a lot assay, price estimate or ration guide."""
from decimal import Decimal,InvalidOperation
def number(x):
    if isinstance(x,bool):raise ValueError("numeric input")
    try:d=Decimal(str(x))
    except InvalidOperation:raise ValueError("numeric input") from None
    if not d.is_finite():raise ValueError("finite input")
    return d
def cp_mass_from_dm(dm_mass,cp_pct_dm):
    mass=number(dm_mass);pct=number(cp_pct_dm)
    if mass<=0 or pct<0 or pct>100:raise ValueError("invalid mass or percentage")
    return mass*pct/Decimal(100)
def historical_comparison():
    # Selected DLD R4907 Table 6 p100 CP observations: 150 and 500 kg/rai.
    cp_low=Decimal("6.45");cp_high=Decimal("6.48")
    return {"cp_pct_dm_difference":str(cp_high-cp_low),
            "illustrative_cp_kg_per_100_kg_dm_at_150":str(cp_mass_from_dm(100,cp_low)),
            "illustrative_cp_kg_per_100_kg_dm_at_500":str(cp_mass_from_dm(100,cp_high)),
            "current_lot_cp":None,"current_market_price":None,
            "current_cost_per_protein_kg":None}
