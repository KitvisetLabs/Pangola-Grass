import unittest
def linked(label,assay,receipt):
    if assay is None or receipt is None:return False
    return label["lot"]==assay["lot"]==receipt["lot"] and receipt["accepted"] is True and receipt["paid"] is True
class PangolaTraceabilityProposalTests(unittest.TestCase):
    def test_same_brand_not_same_lot(self):
        label=dict(brand="synthetic-region",lot="A")
        assay=dict(brand="synthetic-region",lot="B")
        receipt=dict(lot="A",accepted=True,paid=True)
        self.assertFalse(linked(label,assay,receipt))
        self.assertTrue(linked(label,dict(assay,lot="A"),receipt))
    def test_label_or_assay_not_payment(self):
        label=dict(lot="A");assay=dict(lot="A")
        self.assertFalse(linked(label,assay,None))
        self.assertFalse(linked(label,assay,dict(lot="A",accepted=True,paid=False)))
if __name__=="__main__":unittest.main()
