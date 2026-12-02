"""Synthetic exact projection and dual obstruction regressions."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from projection_m0210 import projection_chain as chain, zero_dual_lower as dual
from gram_m0209 import minimize_gram

class ProjectionTests(unittest.TestCase):
    def test_identity(self):
        r=chain([[1,0],[0,1]],[Q(1,2),Q(1,2)],1)
        self.assertEqual(r['errors'],[1,Q(3,4),Q(1,2)])

    def test_correlated(self):
        r=chain([[2,1],[1,2]],[1,1],1)
        self.assertEqual(r['errors'],[1,Q(1,2),Q(1,3)])
        self.assertEqual(r['steps'][1],dict(schur=Q(3,2),correlation=Q(1,2),improvement=Q(1,6)))

    def test_crosscheck(self):
        a=[[4,1,2],[1,3,1],[2,1,4]]; b=[1,2,1]
        r=chain(a,b,3)
        for k in range(1,4):
            self.assertEqual(r['errors'][k],minimize_gram([row[:k] for row in a[:k]],b[:k],3)['minimum'])

    def test_no_new_correlation(self):
        r=chain([[1,1],[1,2]],[1,1],1)
        self.assertEqual(r['errors'],[1,0,0])
        self.assertEqual(r['steps'][1]['improvement'],0)

    def test_dual_exact(self):
        r=dual(Q(3,4),1)
        self.assertEqual(r['lower'],Q(136,625))
        self.assertFalse(r['zero_premise_verified'])

    def test_dual_identity(self):
        for s in (Q(3,5),Q(3,4),Q(9,10)):
            for t in (1,10,100):
                self.assertEqual(dual(s,t)['lower'],1/((s*s+t*t)*(1/(2*s-1)+1/((1-s)**2+t*t))))

    def test_no_promotion(self):
        for r in (chain([[1]],[1],1),dual(Q(3,4),1)):
            for k in ('actual_xi_evaluated','convergence_proved','project_certified'):
                self.assertFalse(r[k])
            self.assertEqual(r['authorization'],'DISABLED')

    def test_invalid(self):
        for a,b,n in [([[1,1],[1,1]],[1,1],2),([[1]],[2],1),([[1,0],[1,1]],[1,1],2)]:
            with self.assertRaises(ValueError): chain(a,b,n)
        with self.assertRaises(TypeError): chain([[True]],[1],1)
        with self.assertRaises(ValueError): dual(Q(1,2),1)

if __name__=='__main__': unittest.main()
