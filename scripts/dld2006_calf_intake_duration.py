from decimal import Decimal as D
def per_day(total,days):
    if total is None or days is None or days<=0:return None
    return D(str(total))/D(str(days))
def duration_total(rate,days):
    if rate is None or days is None:return None
    return D(str(rate))*D(str(days))
def component_ratio(total,gain):
    if total is None or gain is None or gain<=0:return None
    return D(str(total))/D(str(gain))
