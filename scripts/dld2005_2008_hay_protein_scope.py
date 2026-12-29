from decimal import Decimal as D
def mean_gap(mean,threshold):
    return D(str(threshold))-D(str(mean))
def nonnegative_mean_upper_share(mean,threshold):
    """Mathematical conditional upper bound for exact nonnegative mean, no real pass fraction."""
    m,t=D(str(mean)),D(str(threshold))
    if not m.is_finite() or not t.is_finite() or m<0 or t<=0:raise ValueError("invalid basis")
    return min(D(1),m/t)
def observed_pass_share(values,threshold):
    if values is None or not values:return None
    t=D(str(threshold));v=[D(str(x)) for x in values]
    if any(not x.is_finite() or x<0 for x in v):raise ValueError("invalid values")
    return D(sum(x>=t for x in v))/D(len(v))
