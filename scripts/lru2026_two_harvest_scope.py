"""Original arithmetic on selected factual results; no reproduced source table."""
from decimal import Decimal as D
def two_harvest_total(first,second,scope):
    if first is None or second is None or scope!="separate-harvests":return None
    return D(str(first))+D(str(second))
def gap(a,b):
    return None if a is None or b is None else D(str(a))-D(str(b))
