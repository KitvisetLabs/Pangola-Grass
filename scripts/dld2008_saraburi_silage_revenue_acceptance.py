"""Historical selected survey aggregates, no current price or sale claim."""
from decimal import Decimal as D
def compare():
    conditional=D(121)*20*D("1.65")
    return {"conditional_all_sold_revenue":conditional,"reported_mean_revenue":D(4122),
            "unmatched_difference":D(4122)-conditional,
            "conditional_buyer_subjective_good_count":D(5)*D(".60"),
            "matched_paid_lot_verified":False,"labor_or_full_profit_verified":False,
            "buyer_grade_pass_verified":False}
