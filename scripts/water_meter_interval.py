"""Water-meter metadata and unit reconciliation; not field demand or verified volume."""
from datetime import date
from decimal import Decimal,InvalidOperation
def number(value):
    if isinstance(value,bool):raise ValueError("numeric input")
    try:d=Decimal(str(value))
    except InvalidOperation:raise ValueError("numeric input") from None
    if not d.is_finite() or d<0:raise ValueError("nonnegative finite input")
    return d
def meter_interval(record):
    empty={"volume_l":None,"equivalent_depth_mm":None,"actual_measurement_verified":False,
           "water_usable_verified":False,"market_value":None}
    if record.get("meter_start") is None or record.get("meter_end") is None:
        return empty|{"state":"missing-meter-reading"}
    if record.get("boundary")!="field_inlet" or record.get("evidence_class") not in ("synthetic","field_observation"):
        return empty|{"state":"boundary-or-class"}
    if not all(isinstance(record.get(k),str) and record[k] for k in ("observation_id","plot_code","water_source","instrument_id","calibration_date","interval_start","interval_end")):
        return empty|{"state":"missing-metadata"}
    if record["evidence_class"]=="field_observation" and record.get("public_release_permission")!="permitted":
        return empty|{"state":"permission-unconfirmed"}
    try:
        start=date.fromisoformat(record["interval_start"]);end=date.fromisoformat(record["interval_end"])
        calibration=date.fromisoformat(record["calibration_date"])
        if not calibration<=start<=end:return empty|{"state":"invalid-time"}
        a=number(record["meter_start"]);b=number(record["meter_end"]);area=number(record["plot_area_m2"])
        if area<=0 or b<a:return empty|{"state":"meter-reset-or-area"}
        if record["meter_unit"]=="L":factor=Decimal(1)
        elif record["meter_unit"]=="m3":factor=Decimal(1000)
        else:return empty|{"state":"unsupported-unit"}
    except (ValueError,KeyError,TypeError):return empty|{"state":"invalid-input"}
    volume=(b-a)*factor
    return empty|{"state":"arithmetic-only","volume_l":str(volume),"equivalent_depth_mm":str(volume/area)}
