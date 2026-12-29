"""Historical group mean arithmetic, no current prices or recommendation."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-r4919-grower-return-basis-v1.json"
def audit(d):
    out={}
    for k in ("fresh","hay"):
        g=d[k];p=g["yield_kg_rai"]*g["mean_price"]
        out[k]={"product_means":round(p,2),"product_minus_reported_revenue":round(p-g["revenue"],2),
          "remainder":round(g["revenue"]-g["cost"],2),"remainder_gap":round(g["revenue"]-g["cost"]-g["remainder"],2)}
    return {"groups":out,"hay_minus_fresh_remainder":round(out["hay"]["remainder"]-out["fresh"]["remainder"],2),
      "hay_price_source_gap":round(d["hay"]["mean_price"]-d["hay"]["abstract_price"],2),
      "causal_ranking_supported":False}
if __name__=="__main__":print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
