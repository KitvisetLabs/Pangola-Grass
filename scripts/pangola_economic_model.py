"""Research-only owner-source arithmetic and illustrative Pangola decisions.

No prices or field observations fetched. All scenario runs require explicit synthetic labels.
"""
import argparse
import json
import re
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from pathlib import Path

D=Decimal
def as_num(v,name,minimum=D("0"),maximum=None,strict=False):
    if not isinstance(v,str) or len(v)>18 or re.fullmatch(r"(0|[1-9][0-9]*)(\.[0-9]{1,6})?",v) is None:
        raise ValueError(f"{name}: bounded canonical decimal string required")
    try:
        n=D(v)
    except InvalidOperation as ex:
        raise ValueError(f"{name}: invalid decimal") from ex
    if not n.is_finite() or n>D("1000000000") or n<minimum or (strict and n==minimum) or (maximum is not None and n>maximum):
        raise ValueError(f"{name}: invalid bound")
    return n

def fmt(n):
    return str(n.quantize(D("0.01"),rounding=ROUND_HALF_UP))

def source_arithmetic(record):
    if record.get("evidence_class")!="source_manual_claim":
        raise ValueError("source evidence class required")
    def positive(key): return as_num(record[key],key,strict=True)
    fresh=positive("pangola_annual_fresh_kg_rai")
    price=positive("assumed_grass_price_thb_kg")
    gross=fresh*price
    paddy=positive("paddy_annual_kg_rai")
    cassava=positive("cassava_annual_kg_rai")
    cane=positive("cane_annual_kg_rai")
    revenue=positive("cattle_value_less_stated_other_cost_thb_year")
    intake=positive("assumed_cattle_fresh_intake_kg_year")
    prior=positive("paddy_threshold_page3_thb_kg")
    return {"gross_thb_rai_year":fmt(gross),"paddy_gross_equivalence_thb_kg":fmt(gross/paddy),
            "cassava_gross_equivalence_thb_kg":fmt(gross/cassava),"cane_gross_equivalence_thb_t":fmt(gross/cane*1000),
            "cattle_feed_cost_equivalence_thb_kg":fmt(revenue/intake),
            "paddy_57_reverse_implied_gross_thb_rai":fmt(prior*paddy),
            "paddy_57_reverse_implied_grass_price_thb_kg":fmt(prior*paddy/fresh)}

def evaluate(route):
    if route.get("evidence_class")!="synthetic_scenario":
        raise ValueError("calculator accepts explicit synthetic scenario inputs only")
    def value(key,*args,**kw): return as_num(route[key],key,*args,**kw)
    annual=value("fresh_kg_rai_year",strict=True)
    initial=value("initial_moisture_wb_fraction",maximum=D("1"))
    if initial>=1:
        raise ValueError("fresh moisture must be below 1")
    saleable=value("saleable_fraction",maximum=D("1"),strict=True)
    price=value("sale_price_thb_per_kg_product")
    fixed=value("annual_fixed_cost_thb_rai")
    harvest=value("variable_cost_thb_per_kg_harvested_fresh")
    delivery=value("delivery_cost_thb_per_kg_sold")
    process=value("processing_cost_thb_rai_year")
    dm=annual*(1-initial)
    if route["route"]=="fresh":
        dm_sold=dm*saleable
        sold=annual*saleable
    elif route["route"]=="dry":
        retention=value("dm_retention_fraction",maximum=D("1"),strict=True)
        final=value("final_moisture_wb_fraction",maximum=D("1"))
        if final>=initial:
            raise ValueError("drying target moisture must be lower than initial")
        dm_sold=dm*retention*saleable
        sold=dm_sold/(1-final)
    else:
        raise ValueError("unknown route")
    cost=fixed+annual*harvest+sold*delivery+process
    gross=sold*price
    return {"product_sold_kg_rai_year":fmt(sold),"dm_sold_kg_rai_year":fmt(dm_sold),
            "gross_thb_rai_year":fmt(gross),"modeled_cost_thb_rai_year":fmt(cost),
            "modeled_margin_before_unlisted_finance_tax_thb_rai_year":fmt(gross-cost),
            "cost_thb_per_kg_dm_sold":fmt(cost/dm_sold),"product_break_even_thb_kg":fmt(cost/sold)}

def comparative_net_threshold(route,alternative):
    if alternative.get("evidence_class")!="synthetic_scenario":
        raise ValueError("alternative must be a synthetic scenario")
    result=evaluate(route)
    # The margin is displayed to cents by evaluate; the example intentionally compares that rounded figure.
    yield_=as_num(alternative["saleable_kg_rai_year"],"alternative yield",strict=True)
    cost=as_num(alternative["annual_cost_thb_rai"],"alternative cost")
    target=D(result["modeled_margin_before_unlisted_finance_tax_thb_rai_year"])
    return fmt((target+cost)/yield_)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",default=str(Path(__file__).parent.parent/"datasets"/"derived"/"pg-task-016-economic-scenarios-v1.json"))
    args=parser.parse_args()
    data=json.loads(Path(args.input).read_text(encoding="utf-8"))
    assert data["schema_version"]==1
    print(json.dumps({"historical_arithmetic":source_arithmetic(data["historical_inputs"]), "illustrations":[{"scenario_id":r["scenario_id"],**evaluate(r),"paddy_net_equivalence_price_thb_kg":comparative_net_threshold(r,data["illustrative_alternative"])} for r in data["illustrative_routes"]]},indent=2))
if __name__=="__main__":
    main()
