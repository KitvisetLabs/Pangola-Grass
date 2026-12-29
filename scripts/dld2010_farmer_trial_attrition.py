from decimal import Decimal as D
def retained_share(initial,retained):
    if type(initial) is not int or type(retained) is not int or initial<=0 or not 0<=retained<=initial:return None
    return D(retained)/D(initial)
def binary_bounds(initial,retained,success):
    if retained_share(initial,retained) is None or type(success) is not int or not 0<=success<=retained:return None
    return D(success)/D(initial),D(success+initial-retained)/D(initial)
