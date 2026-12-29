from decimal import Decimal as D
def conditional_full_stock_gap(capital,bales,paid_unit):
    if any(x is None for x in (capital,bales,paid_unit)) or bales<=0:return None
    c,n,u=map(lambda x:D(str(x)),(capital,bales,paid_unit))
    if any(not x.is_finite() or x<0 for x in (c,n,u)):raise ValueError("invalid amount")
    return max(D(0),n*u-c)
def affordable_bales(capital,paid_unit):
    if capital is None or paid_unit is None or paid_unit<=0:return None
    return D(str(capital))//D(str(paid_unit))
