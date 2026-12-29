"""Historical contribution pool, not independently financed capex."""
from decimal import Decimal as D
def aggregate_pool(n,amount):
    if type(n) is not int or n<=0 or amount is None:return None
    a=D(str(amount))
    if not a.is_finite() or a<0:raise ValueError("invalid amount")
    return n*a
def autonomy_gap(machine_cost,working_capital,paid_capital):
    if any(x is None for x in (machine_cost,working_capital,paid_capital)):return None
    a,b,c=map(lambda x:D(str(x)),(machine_cost,working_capital,paid_capital))
    if any(not x.is_finite() or x<0 for x in (a,b,c)):raise ValueError("invalid amount")
    return max(D(0),a+b-c)
