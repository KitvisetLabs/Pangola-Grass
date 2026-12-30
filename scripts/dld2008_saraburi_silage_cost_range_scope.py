"""Historical selected grower cost facts, no current prices or process advice."""
from decimal import Decimal as D
def compare():
    abstract=(D("17.16"),D("20.80"))
    table=(D("20.33"),D("20.92"))
    return {"abstract_bag_cost_range":abstract,"table_bag_cost_range":table,
            "min_difference":table[0]-abstract[0],"max_difference":table[1]-abstract[1],
            "conditional_table_kg_cost_range":tuple(x/20 for x in table),
            "corrected_source_verified":False,"actual_paid_accepted_lot":False,"current_cost_verified":False}
