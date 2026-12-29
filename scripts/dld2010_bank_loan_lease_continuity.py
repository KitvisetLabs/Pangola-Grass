"""Synthetic cash categories, not lending or accounting advice."""
from decimal import Decimal as D
def cash_by_source(earned,borrowed,grant,obligated):
    if any(x is None for x in (earned,borrowed,grant,obligated)):return None
    e,b,g,o=map(lambda x:D(str(x)),(earned,borrowed,grant,obligated))
    if any(not x.is_finite() or x<0 for x in (e,b,g,o)):raise ValueError("invalid amount")
    return {"available":e+b+g-o,"earned":e,"borrowed":b,"grant":g}
def equipment_available(owned,lease_active,service_confirmed):
    if any(type(x) is not bool for x in (owned,lease_active,service_confirmed)):return None
    return owned or lease_active or service_confirmed
