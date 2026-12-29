"""Selected historical yield and composition evidence; no current decisions."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-tudsri-1998-cut-height-v1.json"
def audit(d):
    dm=d["total_dm_kg_rai"]; protein=d["protein_yield_kg_rai"]; days=d["interval_days"]
    if days!=[30,60] or d["period_days"]!=180 or len(dm)!=2 or len(protein)!=2 or any(type(x) is not int or x<=0 for x in dm+protein):
        raise ValueError("incompatible source scope")
    if d["chemistry_pooled"] is not True or d["chemistry_inferential"] is not False:
        raise ValueError("source pooled chemistry not inferential")
    calculated=round(sum(d["leaf_cp_60_cells"])/4,2)
    return {"dm_change_60_minus_30":dm[1]-dm[0],"protein_change_60_minus_30":protein[1]-protein[0],
            "same_rank":(dm[1]>dm[0])==(protein[1]>protein[0]),
            "leaf_cp_cell_mean":calculated,"leaf_cp_print_conflict":abs(calculated-d["leaf_cp_60_printed_mean"])>0.05,
            "height_protein_significance":d["table6_height_protein_significance"],
            "boundary":"historical only; no actual feeding, pricing or harvest prescription"}
if __name__=="__main__":
    print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
