"""Synthetic cash availability accounting, no current prices or finance advice."""
from decimal import Decimal as D
def available_cash(opening_paid,realized_paid,member_due,repair_due,other_due):
    values=(opening_paid,realized_paid,member_due,repair_due,other_due)
    if any(x is None for x in values):return None
    a,b,c,d,e=map(lambda v:D(str(v)),values)
    if any(not v.is_finite() or v<0 for v in (a,b,c,d,e)):raise ValueError("invalid cash component")
    return a+b-c-d-e
def realized_from_matched_lot(accepted_mass,settled_cash,matched):
    if matched is not True or accepted_mass is None or settled_cash is None:return None
    m,c=D(str(accepted_mass)),D(str(settled_cash))
    if not m.is_finite() or not c.is_finite() or m<=0 or c<0:return None
    return c
