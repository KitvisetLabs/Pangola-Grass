"""Historical selected energy table facts, no feeding or price claim."""
from decimal import Decimal as D
def compare():
    ge=D("19.16");de=D("10.28");me=D("7.99")
    return {"ratio_de_ge_sample":de/ge,"ratio_me_ge_sample":me/ge,
            "reported_animal_de_ge":D(".556"),"reported_animal_me_ge":D(".432"),
            "ratio_me_de_sample":me/de,"reported_animal_me_de":D(".777"),
            "same_aggregate_denominator_verified":False,"actual_accepted_energy_verified":False,"feeding_recommendation":False}
