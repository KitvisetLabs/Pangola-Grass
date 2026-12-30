"""Selected historical survey facts; conditional cash comparison, no rate claim."""
from decimal import Decimal as D
def compare():
    income,cost=D("6914.55"),D("4237.11")
    both,own,only=D("50.8"),D("46.1"),D("3.1")
    return {"conditional_cash_difference":income-cost,"conditional_cash_income_cost":income/cost,
            "reported_categories_sum":both+own+only,"reported_any_sales_use_pct":both+only,
            "cost_period_explicit":False,"actual_paid_lot":False,"full_economic_profit":False}
