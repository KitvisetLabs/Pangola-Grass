"""Provisional historical monitoring classification, no equipment advice."""
def compare():
    # reported item categories, not a quantitative acceptance-rate denominator
    events={"mower":"provided","chopper":"provided","hay_baler":"refused-transferred",
            "storage":"reported-complete","future_extension":"planned"}
    return {"reported_events":events,"all_planned_equipment_accepted":False,
            "actual_farmer_paid_purchase":False,"actual_earned_revenue":False,
            "actual_independent_operation":False,"cross_report_duplicate_counted":False}
