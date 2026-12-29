"""Historical survey denominator reconstruction; never a current quote."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-swp-2025-wtp-source-v1.json"
def audit(d):
    out={};total=0;ny=0
    for region in ("north","northeast"):
        n=d[region+"_respondents"];y=d[region+"_yes"];counts=d[region+"_counts"];share=d[region+"_share_yes"]
        if not 0<y<=n or not 0<=share<=y or len(counts)!=4 or sum(counts)!=y or any(type(v) is not int or v<0 for v in counts):
            raise ValueError("survey denominator mismatch")
        amount=sum(c*v for c,v in zip(counts,d["bin_values_usd"]))
        out[region]={"yes_pct":round(y/n*100,2),"conditional_mean_usd":round(amount/y,2),
        "sharing_pct_of_yes":round(share/y*100,2),"sharing_pct_all_respondents":round(share/n*100,2)}
        total+=amount;ny+=y
    out["overall_conditional_mean_usd"]=round(total/ny,2)
    out["boundary"]="hypothetical stated preference only, no actual quote, payment or tariff"
    return out
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
