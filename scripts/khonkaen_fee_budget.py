"""Cross-study artificial affordability sensitivity; not pricing or advice."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-khonkaen-fee-budget-v1.json"
def stress(cap,lo,hi,fee):
    if not(0<lo<=hi and cap>=0 and fee>=0):raise ValueError("invalid bounds")
    return {"fee_spend":[round(lo*fee,2),round(hi*fee,2)],"headroom":[round(cap-hi*fee,2),round(cap-lo*fee,2)],
        "full_paid_unit_ceiling":[round(cap/hi,4),round(cap/lo,4)],"additional_unit_margin":[round(cap/hi-fee,4),round(cap/lo-fee,4)],
        "actual_cost_known":False}
def audit(d):
    fee=d["sources"][0]["historical_member_fee_THB_m3"]
    return {k:stress(d["sources"][1][k]["cap_THB"],d["sources"][1][k]["volume_low_m3"],d["sources"][1][k]["volume_high_m3"],fee) for k in ("first","later")}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
