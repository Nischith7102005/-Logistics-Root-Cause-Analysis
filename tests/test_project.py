import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from real_analysis import load, analyse
class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,q=load(); cls.d=d; cls.r,cls.t,cls.tree,cls.w=analyse(d,q)
    def test_counts(self):
        self.assertEqual(len(self.d),96470); self.assertTrue(self.d.order_id.is_unique)
        self.assertEqual(self.r['quality']['excluded'],2971)
    def test_bridge(self): self.assertAlmostEqual(self.tree.total_pp.sum(),self.r['decline_pp'],places=9)
    def test_metric(self): self.assertAlmostEqual(self.r['base_otd_pct'],96.62709783053623)
    def test_warning_not_training(self): self.assertFalse(self.w.signal.iloc[:8].any())
if __name__=='__main__': unittest.main()
