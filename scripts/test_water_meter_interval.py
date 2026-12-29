import unittest
from water_meter_interval import meter_interval
class WaterMeterTest(unittest.TestCase):
    def setUp(self):
        self.r=dict(observation_id="synthetic-1",plot_code="fixture-plot",water_source="fixture-source",instrument_id="fixture-meter",
           interval_start="2026-12-29",interval_end="2026-12-29",calibration_date="2026-12-28",boundary="field_inlet",
           evidence_class="synthetic",meter_start="1.0",meter_end="1.4",meter_unit="m3",plot_area_m2=400)
    def apply(self,**kw):return meter_interval(self.r|kw)
    def test_conversion(self):
        r=self.apply()
        self.assertEqual(r["volume_l"],"400.0");self.assertEqual(r["equivalent_depth_mm"],"1.0")
    def test_missing_not_zero(self):
        self.assertIsNone(self.apply(meter_end=None)["volume_l"])
        self.assertEqual(self.apply(meter_end="1.0")["volume_l"],"0.0")
    def test_rainfall_not_meter(self):
        self.assertIsNone(self.apply(meter_end=None,rainfall_mm=1509.1)["volume_l"])
    def test_reset_and_unit(self):
        self.assertEqual(self.apply(meter_end="0.9")["state"],"meter-reset-or-area")
        self.assertEqual(self.apply(meter_unit="gallons")["state"],"unsupported-unit")
    def test_boundary_and_permission(self):
        self.assertEqual(self.apply(boundary="generator_outlet")["state"],"boundary-or-class")
        self.assertEqual(self.apply(evidence_class="field_observation")["state"],"permission-unconfirmed")
    def test_future_calibration(self):
        self.assertEqual(self.apply(calibration_date="2026-12-30")["state"],"invalid-time")
    def test_no_measurement_claim(self):
        r=self.apply()
        self.assertFalse(r["actual_measurement_verified"]);self.assertFalse(r["water_usable_verified"]);self.assertIsNone(r["market_value"])
if __name__=="__main__":unittest.main()
