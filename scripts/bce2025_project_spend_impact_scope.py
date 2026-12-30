"""Independent arithmetic on provisional historical public project report."""
from decimal import Decimal as D
def projection_gross(area,per_rai,rounds,price):
    if any(x is None for x in (area,per_rai,rounds,price)):return None
    a,b,c,d=map(lambda x:D(str(x)),(area,per_rai,rounds,price))
    if any(not x.is_finite() or x<0 for x in (a,b,c,d)):raise ValueError("invalid inputs")
    return a*b*c*d
def ratio(gross,spend):
    if gross is None or spend is None or spend<=0:return None
    return D(str(gross))/D(str(spend))
def matched_paid_margin(settled_cash,paid_cost,same_scope):
    if same_scope is not True or settled_cash is None or paid_cost is None:return None
    return D(str(settled_cash))-D(str(paid_cost))
