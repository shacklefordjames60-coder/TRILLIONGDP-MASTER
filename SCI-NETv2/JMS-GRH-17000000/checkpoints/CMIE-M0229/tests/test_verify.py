import unittest
from verify import eta,theta,artin,local,audit
class TestCorrespondence(unittest.TestCase):
    def test_eta_initial(self): self.assertEqual(eta(5),[0,1,-1,-1,0,0])
    def test_unit(self): self.assertEqual([f(1) for f in (eta,theta,artin)],[[0,1]]*3)
    def test_empty(self): self.assertEqual([f(0) for f in (eta,theta,artin)],[[0]]*3)
    def test_inert(self): self.assertEqual(local(5),(0,-1))
    def test_split(self): self.assertEqual(local(59),(2,1))
    def test_three_cycle(self): self.assertEqual(local(2),(-1,1))
    def test_ramified(self): self.assertEqual(local(23),(1,0))
    def test_ramified_power(self): self.assertEqual(artin(529)[529],1)
    def test_multiplicativity(self):
        a=artin(200); self.assertEqual(a[6],a[2]*a[3]); self.assertEqual(a[46],a[2]*a[23])
    def test_prime_powers(self):
        a=artin(100); self.assertEqual(a[4],0); self.assertEqual(a[8],1); self.assertEqual(a[25],1)
    def test_full(self): self.assertEqual(audit()['mismatches'],[])
if __name__=='__main__': unittest.main()
