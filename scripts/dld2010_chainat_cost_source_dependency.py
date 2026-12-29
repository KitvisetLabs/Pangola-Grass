from decimal import Decimal as D
def establishment_total(items):
    if items is None or any(x is None for x in items):return None
    return sum(D(str(x)) for x in items)
def unique_evidence_groups(records):
    """Deduplicate explicitly assigned source group; never infer independent sample."""
    if any(not g for g in records):return None
    return len(set(records))
def produced_cash_per_kg(cost,produced):
    if cost is None or produced is None or produced<=0:return None
    return D(str(cost))/D(str(produced))
