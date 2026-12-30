"""Selected historical DLD Table3 facts, no feeding or current price recommendation."""
from decimal import Decimal as D
def compare():
    returns=(D("220.74"),D("333.26"),D("347.84"))
    computed=(D("2049.60")-D("1828.86"),D("2325.75")-D("1992.49"),D("2358.30")-D("2010.46"))
    return {"reported_partial_returns":returns,"computed_partial_returns":computed,
            "difference_last_two":returns[2]-returns[1],
            "illustrative_incremental_omitted_cost_15":returns[2]-D(15)-returns[1],
            "full_profit_verified":False,"actual_paid_pangola_lot":False,"feeding_recommendation":False}
