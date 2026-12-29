import unittest,json
from ku_machine_bottleneck import audit,cap,DATA
class BottleneckTests(unittest.TestCase):
    def setUp(self):self.r=audit(json.loads(DATA.read_text()))
    def test_a(self):self.assertEqual(self.r["cases"]["A"]["bottleneck"],"rake");self.assertEqual(self.r["cases"]["A"]["ideal_cap"],266.6)
    def test_b(self):self.assertEqual(self.r["cases"]["B"]["bottleneck"],"mow");self.assertEqual(self.r["cases"]["B"]["ideal_cap"],56.76)
    def test_extra_bale_no_gain(self):self.assertEqual(self.r["cases"]["B"]["bale_doubled_cap"],56.76)
    def test_moisture(self):self.assertEqual(self.r["abstract_nominal_DM"],15.6);self.assertEqual(self.r["body_nominal_DM"],15.6975)
    def test_invalid(self):self.assertRaises(ValueError,cap,{"mow":0,"rake":10,"bale":5})
    def test_no_actual(self):self.assertFalse(self.r["actual_throughput_known"])
if __name__=="__main__":unittest.main(verbosity=2)
