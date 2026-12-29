"""Conditional interpretations of ambiguous historical report, no quote."""
from decimal import Decimal as D
def annual_rent(amount,period):
    if amount is None or period not in ("annual","monthly"):return None
    x=D(str(amount))
    if not x.is_finite() or x<0:raise ValueError("invalid amount")
    return x*(12 if period=="monthly" else 1)
def annual_unit_cost(amount,period,accepted_kg):
    rent=annual_rent(amount,period)
    if rent is None or accepted_kg is None:return None
    m=D(str(accepted_kg))
    if not m.is_finite() or m<=0:return None
    return rent/m
