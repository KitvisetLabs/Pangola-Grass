"""Historical aggregate cost/net source consistency; no current market."""
import json
from pathlib import Path
from decimal import Decimal as D
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld-2010-net-income-source-v1.json"
def audit(d):
    out={}
    for group in ("a","b"):
        cost=d[f"group_{group}_cost"];gross=d[f"group_{group}_gross"];net=d[f"group_{group}_printed_net"]
        if any(len(x)!=2 for x in (cost,gross,net)) or any(type(v) not in (float,int) or v<0 for v in cost+gross+net):
            raise ValueError("invalid historical aggregate")
        computed=[D(str(g))-D(str(c)) for c,g in zip(cost,gross)]
        out[group]={"computed_net":[float(v) for v in computed],"printed_minus_computed":[float(D(str(n))-v) for n,v in zip(net,computed)],"computed_change":float(computed[1]-computed[0]),"printed_change":float(D(str(net[1]))-D(str(net[0])))}
    return out
if __name__=="__main__": print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
