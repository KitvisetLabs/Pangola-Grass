import unittest
def unmet(demand,arrivals,opening):
    stock=opening;missing=[]
    for d,a in zip(demand,arrivals):
        stock+=a
        fill=min(stock,d);stock-=fill;missing.append(d-fill)
    return missing,stock
class PangolaSeasonalServiceTests(unittest.TestCase):
    def test_same_total_different_timing(self):
        d=[50,50]
        self.assertEqual(unmet(d,[50,50],0),([0,0],0))
        self.assertEqual(unmet(d,[0,100],0),([50,0],50))
        self.assertEqual(sum([50,50]),sum([0,100]))
    def test_hypothetical_opening_stock_not_source_observation(self):
        self.assertEqual(unmet([50,50],[0,100],50),([0,0],50))
        self.assertIsNone(None) # actual accepted reserve and paid orders unavailable
if __name__=="__main__":unittest.main()
