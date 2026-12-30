"""Historical generic hay storage model arithmetic only; no physical design recommendation."""
from decimal import Decimal as D
def compare():
    gross=D("79.21")*4
    required=D("315.9")
    # original source hypothetical volume and density, not measured physical capacity
    return {"gross_geometric_m3":gross,"required_m3":required,
            "conditional_min_usable_fraction":required/gross,
            "unallocated_geometric_m3":gross-required,
            "conditional_90pct_usable_tonnes":gross*D(".90")/D("3.9"),
            "source_model_tonnes":D("81"),"actual_safe_usable_capacity_verified":False,
            "actual_paid_storage_verified":False}
