"""Historical selected published means; no paid Pangola price, no business advice."""
from decimal import Decimal as D
def compare():
    vals=tuple(map(D,("32708.33","7493.89","319.07","76.12","234.23","21.39","57.63","113.95","8.33","48.96")))
    component_sum=sum(vals)
    return {"sum_published_component_means":component_sum,"reported_total":D("40963.89"),
            "unreconciled_difference":component_sum-D("40963.89"),
            "roughage_purchase_mean":D("319.07"),"roughage_full_cost_verified":False,
            "matched_components_verified":False,"paid_pangola_lot_verified":False}
