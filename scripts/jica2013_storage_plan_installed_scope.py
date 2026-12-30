"""Provisional historical indexed project sheet compared with direct technical paper."""
from decimal import Decimal as D
def compare():
    plan_area=D(121);installed_area=D("8.9")**2;rate=D(2200)
    return {"plan_area":plan_area,"installed_reported_area":installed_area,"difference_area":plan_area-installed_area,
            "plan_rate":D(266200)/plan_area,"conditional_difference_cost":(plan_area-installed_area)*rate,
            "budget_sheet_is_paid_invoice":False,"actual_final_cost_verified":False,"actual_independent_business":False}
