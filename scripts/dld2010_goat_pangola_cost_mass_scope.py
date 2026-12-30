"""Selected historical DLD table figures; source price basis unknown, no feed advice."""
from decimal import Decimal as D
def compare():
    reported_daily=(D("132.50"),D("131.80"),D("124.00"))
    mass_dm=tuple(v*90/1000 for v in reported_daily)
    accounting_mass=tuple(v/D("2.50") for v in (D("28.80"),D("29.68"),D("23.40")))
    return {"conditional_dm_mass":mass_dm,"conditional_accounting_mass":accounting_mass,
            "difference_accounting_minus_dm":tuple(a-b for a,b in zip(accounting_mass,mass_dm)),
            "price_basis_verified":False,"actual_paid_supplier_lot":False,"corrected_intake_verified":False}
