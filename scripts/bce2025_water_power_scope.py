"""Conditional dimensions on indexed historical report; no equipment advice."""
from decimal import Decimal as D
def conditional_specific_energy(kilowatts,flow_m3_h,same_scope):
    if same_scope is not True or kilowatts is None or flow_m3_h is None or flow_m3_h<=0:return None
    return D(str(kilowatts))/D(str(flow_m3_h))
def ideal_head_bound(power_w,flow_m3_h,matched):
    if matched is not True or power_w is None or flow_m3_h is None or flow_m3_h<=0:return None
    # pure water approximation rho 1000 kg/m3, g 9.80665 m/s2; 100% conversion upper bound
    return D(str(power_w))*3600/(D(1000)*D("9.80665")*D(str(flow_m3_h)))
