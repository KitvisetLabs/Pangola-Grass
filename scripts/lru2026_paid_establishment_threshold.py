from decimal import Decimal as D
def conditional_input_headroom(yield_a,yield_b,input_a,input_b,accepted_fraction,net_per_kg):
    vals=(yield_a,yield_b,input_a,input_b,accepted_fraction,net_per_kg)
    if any(x is None for x in vals):return None
    a,b,i,j,q,v=map(lambda x:D(str(x)),vals)
    if any(not x.is_finite() for x in (a,b,i,j,q,v)) or i<=j or not 0<=q<=1:return None
    return (a-b)*q*v/(i-j)
def accepted_mass(produced,fraction):
    if produced is None or fraction is None:return None
    p,q=D(str(produced)),D(str(fraction))
    if not 0<=q<=1:return None
    return p*q
