"""Hypothetical two-user public resource cap; allocation not recommendation."""
def audit(x,y,*,stage="hypothetical-commissioned",rights=True,quality=True,paid_cost_known=True):
    if stage!="hypothetical-commissioned" or rights is not True or quality is not True or paid_cost_known is not True:return {"unmet":None,"actual_allocation":None}
    if type(x) is not int or type(y) is not int or min(x,y)<0 or x+y>60:raise ValueError("shared fixture cap violated")
    return {"unmet":max(35-x,0)+max(35-y,0),"actual_allocation":None}
