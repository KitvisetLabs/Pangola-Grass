"""Reconcile published historical energy facts, preserve sign ambiguity."""
from decimal import Decimal
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-jircas-energy-balance-source-v1.json"
def audit(data):
    if data["current_lot_observations"] or data["current_market_observations"]:raise ValueError("historical source only")
    e={k:Decimal(v) for k,v in data["energy_kj_mbs_day"].items()}
    if any(not v.is_finite() or v<0 for v in e.values()):raise ValueError("source inputs invalid")
    residual=e["gross"]-sum(e[k] for k in ("feces","urine","methane","heat"))
    return {"calculated_retention_kj_mbs_day":str(residual),"printed_retention_kj_mbs_day":str(e["retention_printed"]),
        "difference_calculated_minus_printed":str(residual-e["retention_printed"]),
        "sign_mismatch":residual<0<e["retention_printed"],"current_lot_energy":None,
        "current_price":None,"ration_recommendation":None,"biogas_yield":None,"evidence_class":"calculated"}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
