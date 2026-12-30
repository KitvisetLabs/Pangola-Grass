import unittest
def distinct_paid_kg(accepted,events,lot,delivery):
    if type(accepted) is not int or accepted<=0 or type(events) is not list or not events:return None
    seen={}
    for e in events:
        if type(e) is not dict or set(e)!={"event","lot","delivery","kg"} or type(e["event"]) is not str or not e["event"] or e["lot"]!=lot or e["delivery"]!=delivery or type(e["kg"]) is not int or e["kg"]<=0:return None
        if e["event"] in seen and seen[e["event"]]!=e:return None
        seen[e["event"]]=e
    total=sum(e["kg"] for e in seen.values())
    return total if total<=accepted else None
class PangolaPaidEventDedupScope(unittest.TestCase):
    def test_repeat_not_independent_payment(self):
        a=dict(event="fixture-payment-1",lot="fixture-lot",delivery="fixture-delivery",kg=40)
        b=dict(a,event="fixture-payment-2")
        get=lambda events:distinct_paid_kg(90,events,"fixture-lot","fixture-delivery")
        self.assertEqual(get([a,a]),40)
        self.assertEqual(get([a,b]),80)
        self.assertIsNone(get([a,dict(a,kg=41)]))
        self.assertIsNone(get([a,dict(b,delivery="other")]))
        self.assertIsNone(get([a,b,dict(a,event="fixture-payment-3")]))
if __name__=="__main__":unittest.main()
