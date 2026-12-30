"""Historical selected sample energy conversion; normalized cost index not a price."""
from decimal import Decimal as D
def compare():
    dm=D(".901");de=D("10.28");me=D("7.99")
    return {"conditional_as_is_de":de*dm,"conditional_as_is_me":me*dm,
            "unit_cost_per_as_is_me":D(1)/(me*dm),"wrong_dm_cost_index":D(1)/me,
            "relative_cost_index_difference":D(1)/dm-D(1),
            "actual_paid_price":False,"actual_accepted_energy_verified":False,"feeding_recommendation":False}
