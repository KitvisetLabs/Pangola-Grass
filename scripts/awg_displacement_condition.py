"""Synthetic conditions for paid-displacement claim; no actual metering or cost."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-awg-displacement-condition-v1.json"
def assess(s,fee,budget):
    fields=("demand","baseline_paid","actual_paid","accepted_applied","machine_cost")
    if not all(type(s.get(k)) in (int,float) and 0<=s[k]<float("inf") for k in fields) or s["demand"]<=0:raise ValueError("invalid scenario")
    if not all(s.get(k) is True for k in ("matched","paid_evidence","accepted_evidence")):
        return {"claim":"blocked","avoided_fee_cap":None,"budget_headroom":None}
    demand,base,actual,accepted,machine=(s[k] for k in fields)
    cap=min(demand,accepted,max(0,base-actual))
    avoided=cap*fee
    return {"claim":"synthetic-cap-only","displacement_cap":cap,"avoided_fee_cap":avoided,
            "net_saving_cap":avoided-machine,"budget_headroom":budget-actual*fee-machine,
            "accepted_not_displaced":accepted-cap,"actual_financial_evidence":False}
def audit(d):return {s["name"]:assess(s,d["historical_fee"],d["hypothetical_budget"]) for s in d["scenarios"]}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
