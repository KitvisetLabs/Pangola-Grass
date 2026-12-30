"""Historical survey reported activity and implementation are separate."""
from decimal import Decimal as D,ROUND_HALF_UP
def possible_totals(mean,n=130):
    return [k for k in range(1000) if (D(k)/D(n)).quantize(D(".01"),rounding=ROUND_HALF_UP)==D(mean)]
def compare():
    return {"training_mean":D("2.68"),"visit_mean":D("3.07"),"difference":D("3.07")-D("2.68"),
            "conditional_training_totals":possible_totals("2.68"),"conditional_visit_totals":possible_totals("3.07"),
            "accounting_application_demonstrated":False,"storage_application_demonstrated":False,"financial_causal_effect_verified":False}
