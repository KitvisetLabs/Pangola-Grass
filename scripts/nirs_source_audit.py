"""Historical NIRS table consistency; no instrument or lot claim."""
import json
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"datasets/derived/pg-dld-2010-nirs-source-v1.json"
def audit(d):
    if d["adf_eq6_sec"]<=0 or d["criteria_sepc_multiplier"]<=0:
        raise ValueError("invalid denominator")
    delta=round(d["adf_eq3_lab_mean"]-d["adf_eq3_nirs_mean"],3)
    ratio=round(d["adf_eq6_sepc"]/d["adf_eq6_sec"],4)
    return {"adf_eq3_lab_minus_nirs":delta,"adf_eq3_bias_conflict":abs(delta-d["adf_eq3_bias_printed"])>0.1,
            "adf_eq6_sepc_sec":ratio,"adf_eq6_passes_document_criterion":ratio<=d["criteria_sepc_multiplier"],
            "ndf_eq6_not_minimum_selected_comparison":d["ndf_eq6_secv"]>d["ndf_eq5_secv"],
            "adl_treatment_index_conflict":d["adl_abstract_treatment_index"]!=d["adl_discussion_treatment_index"],
            "boundary":"historical calibration statistics only; no actual or current quality release"}
if __name__=="__main__": print(json.dumps(audit(json.loads(DATA.read_text())),indent=2))
