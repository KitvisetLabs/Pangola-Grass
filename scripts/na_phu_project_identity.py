"""Do not transfer procurement stage across distinct public projects."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-na-phu-water-project-identity-v1.json"
def audit(d,target):
    if type(target) is not tuple or len(target)!=2:return {"stage":None,"actual_farm_supply":None}
    exact=[r for r in d["notices"] if (r["place"],r["purpose"])==target]
    return {"stage":exact[0]["stage"] if len(exact)==1 else None,"actual_farm_supply":None,"actual_paid_cost":None}
