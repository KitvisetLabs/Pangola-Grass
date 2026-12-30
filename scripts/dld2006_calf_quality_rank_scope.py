"""Historical selected source facts, no feed or market recommendation."""
from decimal import Decimal
def compare():
    cp_p,cp_s=Decimal("11.16"),Decimal("12.34")
    intake_p,intake_s=67,11
    return {"protein_delta_pp_setaria_minus_pangola":cp_s-cp_p,
            "intake_delta_g_pangola_minus_setaria":intake_p-intake_s,
            "protein_rank_reversed":cp_s>cp_p and intake_s<intake_p,
            "paid_grade":False,"nutrient_causal_effect_verified":False,"market_demand_verified":False}
