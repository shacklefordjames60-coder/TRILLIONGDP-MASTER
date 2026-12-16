import unittest
from symbolic import *

class SymbolicTests(unittest.TestCase):
    def setUp(self):
        self.n=['x','y']; self.x=['VAR','x']; self.y=['VAR','y']; self.z=['ADD',self.x,self.y]
        self.square=['MUL',self.z,self.z]
        self.expanded=['ADD',['ADD',['MUL',self.x,self.x],['MUL',['INT',2],['MUL',self.x,self.y]]],['MUL',self.y,self.y]]
        self.bounds={'x':[-2,2],'y':[-2,2]}; self.claim=[['EQ',self.z,['INT',0]]]
    def test_101(self): self.assertEqual(variables(self.n),('x','y'))
    def test_101_duplicate(self):
        with self.assertRaises(ValueError): variables(['x','x'])
    def test_102(self): self.assertEqual(canonical({(0,0):0},2),{})
    def test_102_degree(self):
        with self.assertRaises(ValueError): canonical({(17,0):1},2)
    def test_103(self): self.assertEqual(add({(1,0):1},{(1,0):1},2,-1),{})
    def test_104(self): self.assertEqual(multiply({(1,0):1},{(0,1):1},2),{(1,1):1})
    def test_105(self): self.assertEqual(polynomial(self.z,self.n),{(1,0):1,(0,1):1})
    def test_105_bad(self):
        with self.assertRaises(ValueError): polynomial(['VAR','z'],self.n)
    def test_106(self): self.assertTrue(identity(self.square,self.expanded,self.n)['equal'])
    def test_106_false(self): self.assertFalse(identity(self.x,self.y,self.n)['equal'])
    def test_107(self): self.assertEqual(derivative(polynomial(self.square,self.n),2,0),{(1,0):2,(0,1):2})
    def test_108(self): self.assertEqual(value(polynomial(self.square,self.n),(2,3)),25)
    def test_109(self): self.assertEqual(direct(self.square,self.n,(2,3)),25)
    def test_110(self): self.assertEqual(compare(self.expanded,self.n,(-3,2)),1)
    def test_111(self): self.assertTrue(relation('NE',1,2))
    def test_112(self): self.assertEqual(len(compile_constraints(self.claim,self.n)),1)
    def test_113(self): self.assertTrue(satisfies(compile_constraints(self.claim,self.n),(1,-1)))
    def test_114(self): self.assertEqual(list(domain(self.n,self.bounds)[0]),[-2,-1,0,1,2])
    def test_115(self): self.assertEqual(search_size(self.n,self.bounds),25)
    def test_115_budget(self):
        with self.assertRaises(ValueError): search_size(self.n,{'x':[0,100],'y':[0,100]})
    def test_116(self): self.assertTrue(checked_truth(self.claim,compile_constraints(self.claim,self.n),self.n,(1,-1)))
    def test_117(self): self.assertEqual(solve(self.claim,self.n,self.bounds)['witness'],{'x':-2,'y':2})
    def test_117_unsat(self): self.assertEqual(solve([['EQ',self.z,['INT',99]]],self.n,self.bounds)['status'],'UNSAT_FINITE')
    def test_118(self): self.assertEqual(universal(self.claim,self.n,self.bounds)['status'],'COUNTEREXAMPLE')
    def test_118_holds(self): self.assertEqual(universal([['EQ',self.square,self.expanded]],self.n,self.bounds)['status'],'HOLDS_FINITE')
    def test_119(self): self.assertTrue(verify_witness(self.claim,self.n,self.bounds,{'x':1,'y':-1},True))
    def test_119_bad(self): self.assertFalse(verify_witness(self.claim,self.n,self.bounds,{'x':True,'y':-1},True))
    def test_120(self): self.assertFalse(report(self.claim,self.n,self.bounds)['executionAuthorized'])
