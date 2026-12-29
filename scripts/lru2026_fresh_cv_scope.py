from decimal import Decimal as D
def cv(mean,sd):
    if mean is None or sd is None or D(str(mean))<=0:return None
    return D(str(sd))*100/D(str(mean))
def cv_gap(a,b):
    return None if a is None or b is None else abs(D(str(a))-D(str(b)))
