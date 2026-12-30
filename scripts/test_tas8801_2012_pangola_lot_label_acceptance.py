import unittest
def linked_paid_mass(label,delivery,acceptance,payment):
    rows=(label,delivery,acceptance,payment)
    if any(type(r) is not dict for r in rows):return None
    if [r.get("kind") for r in rows]!=["label","delivery","acceptance","payment"]:return None
    key=(label.get("lot"),label.get("delivery"))
    if not all(type(x) is str and x for x in key) or any((r.get("lot"),r.get("delivery"))!=key for r in rows):return None
    quantities=[r.get("kg") for r in rows]
    if any(type(x) is not int or x<=0 for x in quantities):return None
    if not quantities[0]>=quantities[1]>=quantities[2]>=quantities[3]:return None
    return quantities[3]
class PangolaLotLabelAcceptance(unittest.TestCase):
    def test_synthetic_link_requires_paid_quantity(self):
        rows=[dict(kind=k,lot="fixture-lot",delivery="fixture-delivery",kg=v) for k,v in zip(("label","delivery","acceptance","payment"),(100,95,90,80))]
        self.assertEqual(linked_paid_mass(*rows),80)
        self.assertIsNone(linked_paid_mass(*rows[:3],None))
        self.assertIsNone(linked_paid_mass(*rows[:3],dict(rows[3],lot="other")))
        self.assertIsNone(linked_paid_mass(*rows[:3],dict(rows[3],kg=95)))
        self.assertIsNone(linked_paid_mass(*rows[:3],dict(rows[3],kg=None)))
if __name__=="__main__":unittest.main()
