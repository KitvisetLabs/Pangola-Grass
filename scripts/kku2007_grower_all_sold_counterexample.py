"""Selected historical survey product-of-means thought experiment only."""
from decimal import Decimal as D
def compare():
    fresh=D("2106.12")*D("9.61")
    gross_low=fresh*D("1.93")
    gross_high=fresh*D("2.52")
    reported=D("6914.55")
    return {"conditional_fresh_mass":fresh,"hypothetical_all_fresh_sold_gross_low":gross_low,
            "hypothetical_all_fresh_sold_gross_high":gross_high,
            "cash_income_below_both":reported<gross_low<gross_high,
            "actual_sold_mass_verified":False,"actual_paid_lot":False,"mean_product_is_mean_total":False}
