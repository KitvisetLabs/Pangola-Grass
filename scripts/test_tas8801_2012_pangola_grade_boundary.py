import unittest
from decimal import Decimal as D
def table_cell(cp,adf,moisture):
    cp,adf,moisture=map(D,(cp,adf,moisture))
    if moisture>15:return None
    letter="A" if cp>13 else "B" if 10<=cp<=13 else "C" if 7<=cp<=D("9.9") else "D" if cp<7 else None
    if letter is None:return None
    return letter+("1" if adf<35 else "2" if adf<=40 else "3")
class TAS8801GradeBoundary(unittest.TestCase):
    def test_table_cells_not_certification(self):
        self.assertEqual(table_cell("13.0","35.0","15"),"B2")
        self.assertEqual(table_cell("13.1","40.0","15"),"A2")
        self.assertEqual(table_cell("9.9","40.1","15"),"C3")
        self.assertIsNone(table_cell("9.95","35","15"))
        self.assertIsNone(table_cell("13.1","35","15.01"))
if __name__=="__main__":unittest.main()
