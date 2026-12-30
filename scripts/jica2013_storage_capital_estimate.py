"""Historical project estimate arithmetic, not installed capacity or construction advice."""
from decimal import Decimal as D
def compare():
    printed_area=D("79.21");derived_area=D("315.9")/D(4)
    site_area=D("8.9")**2;rate=D("2200")
    return {"derived_geometric_area":derived_area,"reported_floor_area":printed_area,"reported_installed_site_area":site_area,
            "difference":printed_area-derived_area,"site_cost_estimate":site_area*rate,"geometric_cost_estimate":derived_area*rate,
            "cost_difference":(site_area-derived_area)*rate,"actual_paid_cost":False,"actual_stock_capacity":False}
