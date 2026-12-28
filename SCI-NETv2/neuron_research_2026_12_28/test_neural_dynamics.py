import unittest
from neural_dynamics import *

class Regression(unittest.TestCase):
    def test_singularities(self):
        self.assertAlmostEqual(rates(-40)[0][0],1.)
        self.assertAlmostEqual(rates(-55)[2][0],.1)
    def test_rest(self):
        r=simulate_hh(0,duration=100,discard=20)
        self.assertEqual(r['spikes'],0)
        self.assertLess(abs(r['voltage_max']+65),.1)
    def test_reference_and_convergence(self):
        a,b,c=[simulate_hh(13.1945,dt=d) for d in (.02,.01,.005)]
        self.assertGreater(c['spikes'],10)
        self.assertLess(abs(b['rate_hz']-c['rate_hz']),.1)
        self.assertLess(abs(a['rate_hz']-c['rate_hz']),.3)
        self.assertLess(c['step_balance_residual_mv'],1e-12)
    def test_adaptation(self):
        self.assertLess(adaptive_lif()['spikes'],adaptive_lif(adapt=False)['spikes'])
    def test_stdp(self):
        self.assertGreater(stdp(.5,10),.5)
        self.assertLess(stdp(.5,-10),.5)
        self.assertEqual(stdp(.5,0),.5)
        self.assertEqual(stdp(1,1),1)
        self.assertEqual(stdp(0,-1),0)
    def test_invalid(self):
        for dt in (0,.1,float('nan')):
            with self.assertRaises(ValueError): simulate_hh(10,dt=dt)
        with self.assertRaises(ValueError): stdp(1.1,1)

if __name__=='__main__': unittest.main()
