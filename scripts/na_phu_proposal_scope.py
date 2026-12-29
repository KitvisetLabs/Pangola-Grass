"""Public proposal is not farm supply; synthetic decision scope only."""
from fractions import Fraction as F
def audit(stage,*,rights=None,quality=None,paid_cost=None,qualified_volume=None,hypothetical_demand=100):
    # None means unknown, not free or zero capacity.
    if stage!="hypothetical-commissioned" or rights is not True or quality is not True or paid_cost is None or qualified_volume is None:
        return {"eligible_hypothetical_supply":None,"residual_hypothetical_demand":None,"actual_water_known":False,"actual_farm_access_known":False}
    if type(paid_cost) not in (str,int) or type(qualified_volume) not in (str,int) or type(hypothetical_demand) not in (str,int):raise ValueError("bad fixture")
    cost,vol,demand=map(F,(paid_cost,qualified_volume,hypothetical_demand))
    if min(cost,vol,demand)<0:raise ValueError("negative fixture")
    return {"eligible_hypothetical_supply":float(min(vol,demand)),"residual_hypothetical_demand":float(max(0,demand-vol)),"actual_water_known":False,"actual_farm_access_known":False}
