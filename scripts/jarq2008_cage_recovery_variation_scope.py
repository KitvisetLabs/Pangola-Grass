"""Historical instrument recovery precision, no animal or commercial prescription."""
from decimal import Decimal as D
def compare():
    rate=D("97.0");table_sd=D(".7");prose_sd=D("2.7")
    return {"table_cage2_cv_pct":table_sd/rate*100,"prose_cage_cv_pct":prose_sd/rate*100,
            "sd_difference_pp":prose_sd-table_sd,"reported_recovery_range_pp":D("101.8")-D("95.7"),
            "source_cv_upper_pct":D("2.0"),"corrected_calibration_verified":False,
            "market_or_carbon_claim_verified":False,"feeding_recommendation":False}
