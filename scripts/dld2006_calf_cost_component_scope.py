from decimal import Decimal as D
def sum_components(values):
    if values is None or any(v is None for v in values):return None
    return sum(D(str(v)) for v in values)
def implied_unit(cost,mass):
    if cost is None or mass is None or mass<=0:return None
    return D(str(cost))/D(str(mass))
def residual(reported,values):
    total=sum_components(values)
    return None if reported is None or total is None else D(str(reported))-total
