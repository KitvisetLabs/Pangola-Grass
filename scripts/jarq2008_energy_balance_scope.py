"""Historical selected trial values; no ration or market guidance."""
from decimal import Decimal as D
def compare():
    gross=D("1090.7")
    retention=gross-sum(map(D,("483.7","28.7","106.0","508.1")))
    return {"calculated_retention":retention,"table_printed_retention":D("35.7"),
            "magnitude_difference":abs(retention)-D("35.7"),
            "sign_disagreement":retention<0<D("35.7"),
            "corrected_source_verified":False,"market_value_verified":False,"feeding_recommendation":False}
