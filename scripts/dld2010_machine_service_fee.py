from decimal import Decimal as D
def spread(fee,cost):
    if fee is None or cost is None:return None
    return D(str(fee))-D(str(cost))
def fee_multiple(fee,cost):
    if fee is None or cost is None or D(str(cost))<=0:return None
    return D(str(fee))/D(str(cost))
def simple_payback(capex,annual_net):
    if capex is None or annual_net is None or D(str(annual_net))<=0:return None
    return D(str(capex))/D(str(annual_net))
