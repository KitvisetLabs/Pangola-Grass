"""Historical price basis arithmetic; no current quote or actual margin."""
from decimal import Decimal as D
def differential(sell,buy):
    if sell is None or buy is None:return None
    return D(str(sell))-D(str(buy))
def implied_bale_mass(bale_price,kg_price):
    if bale_price is None or kg_price is None or D(str(kg_price))<=0:return None
    return D(str(bale_price))/D(str(kg_price))
def paid_net(accepted_paid_mass,received,bought_paid,other_paid):
    if any(x is None for x in (accepted_paid_mass,received,bought_paid,other_paid)) or accepted_paid_mass<=0:return None
    return (D(str(received))-D(str(bought_paid))-D(str(other_paid)))/D(str(accepted_paid_mass))
