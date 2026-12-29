from decimal import Decimal as D
def matched_cash_margin(mode,settled_cash,paid_member,other_paid,matched):
    """Illustrative cash flow for a matched event, not accounting/legal advice."""
    if mode not in ("purchase","consignment") or matched is not True or any(x is None for x in (settled_cash,paid_member,other_paid)):return None
    s,m,o=map(lambda x:D(str(x)),(settled_cash,paid_member,other_paid))
    if any(not x.is_finite() or x<0 for x in (s,m,o)):raise ValueError("invalid cash component")
    return s-m-o
def group_owned_qty(purchased,consigned):
    if purchased is None or consigned is None:return None
    if min(purchased,consigned)<0:raise ValueError("invalid quantities")
    return purchased
