def retention(initial,final,matched_population):
    if matched_population is not True or initial is None or final is None or initial<=0 or not 0<=final<=initial:return None
    return final/initial
def all_criteria_met(values):
    if values is None or len(values)!=9 or any(type(v) is not bool for v in values):return None
    return all(values)
