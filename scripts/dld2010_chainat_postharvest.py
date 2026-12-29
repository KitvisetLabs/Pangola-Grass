from decimal import Decimal as D
def postharvest_share(harvest,transport,total):
    if total is None or total<=0 or harvest is None or transport is None:return None
    if min(harvest,transport)<0 or harvest+transport>total:raise ValueError("inconsistent costs")
    return D(harvest+transport)/D(total)
def allocated_cost(cost,accepted_mass):
    if cost is None or accepted_mass is None or accepted_mass<=0:return None
    return D(cost)/D(accepted_mass)
