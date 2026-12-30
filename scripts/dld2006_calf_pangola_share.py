"""Historical selected Table2 facts; no commercial or feeding recommendation."""
from fractions import Fraction
def compare():
    first=Fraction(67,151)
    late=Fraction(643,2889)
    return {"early_share":first,"late_share":late,"share_change":late-first,
            "pangola_quantity_change":643-67,"all_hay_quantity_change":2889-151,
            "first_row_stage_start_ambiguous":True,"paid_accepted_lot":False,
            "species_cost_attributable":False}
