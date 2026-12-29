"""Historical conditional paid-headroom threshold, not actual price or advice."""
from fractions import Fraction as F
def headroom(fresh_price="0.8",fresh_dm="0.2149",hay_price="2.5",hay_dm="0.8852",fresh_accept="1",hay_accept="1",other_hay_paid="0"):
    f,fd,h,hd,fa,ha,other=map(F,(fresh_price,fresh_dm,hay_price,hay_dm,fresh_accept,hay_accept,other_hay_paid))
    if not 0<fd<=1 or not 0<hd<=1 or not 0<fa<=1 or not 0<ha<=1 or min(f,h,other)<0:raise ValueError("invalid input")
    threshold=f/(fd*fa)*hd*ha-h
    rem=threshold-other
    return {"headroom":threshold,"remaining":rem,"ranking":"hay" if rem>0 else "fresh" if rem<0 else "tie","actual_market_known":False}
