from decimal import Decimal as D
def conditional_freight(base,share,basis):
    if base is None or share is None or basis not in ("warehouse","delivered"):return None
    b,s=D(str(base)),D(str(share))
    if not b.is_finite() or not s.is_finite() or b<0 or s<0 or s>=1:raise ValueError("invalid fraction")
    return b*s if basis=="warehouse" else b*s/(1-s)
def actual_delivery_per_accepted_kg(paid_freight,accepted_kg):
    if paid_freight is None or accepted_kg is None or accepted_kg<=0:return None
    return D(str(paid_freight))/D(str(accepted_kg))
