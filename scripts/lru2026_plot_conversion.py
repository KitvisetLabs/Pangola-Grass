from decimal import Decimal as D
def plot_equivalent(value,area_m2):
    if value is None or area_m2 is None or area_m2<=0:return None
    return D(str(value))*D(1600)/D(str(area_m2))
def conversion_residual(value,area_m2,reported):
    x=plot_equivalent(value,area_m2)
    return None if x is None or reported is None else D(str(reported))-x
