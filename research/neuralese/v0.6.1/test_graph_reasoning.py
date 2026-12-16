import copy
import unittest
from graph_reasoning import *

class GraphTests(unittest.TestCase):
    def setUp(self):
        self.a=['ADD',['INT',2],['INT',3]]
        self.expr=['EQ',self.a,self.a]
        self.g=build_graph(self.expr)
    def test_071_dedup(self): self.assertEqual(len(self.g['nodes']),4)
    def test_072_roundtrip(self): self.assertEqual(expand_graph(self.g),self.expr)
    def test_072_digest_tamper(self):
        g=copy.deepcopy(self.g); g['nodes'][g['root']][0]='LT'
        with self.assertRaises(ValueError): expand_graph(g)
    def test_072_unknown_root(self):
        with self.assertRaises(ValueError): expand_graph({'root':'x','nodes':self.g['nodes']})
    def test_072_unreachable(self):
        g=copy.deepcopy(self.g); g['nodes'].update(build_graph(['INT',8])['nodes'])
        with self.assertRaises(ValueError): expand_graph(g)
    def test_073_topological(self):
        order=graph_order(self.g); self.assertEqual(order[-1],self.g['root']); self.assertEqual(len(order),4)
    def test_074_eval(self): self.assertIs(evaluate_graph(self.g),True)
    def test_075_target(self):
        with self.assertRaises(ValueError): graph_certificate(['BOOL',1],self.g)
    def test_075_certificate(self): self.assertFalse(graph_certificate(self.expr,self.g)['executionAuthorized'])
    def test_076_substitution(self): self.assertEqual(substitute(['ADD',['VAR','x'],['INT',1]],{'x':4}),['ADD',['INT',4],['INT',1]])
    def test_076_unknown(self):
        with self.assertRaises(ValueError): substitute(['VAR','y'],{'x':4})
    def test_077_true(self): self.assertEqual(finite_claim(['EQ',['ADD',['VAR','x'],['INT',0]],['VAR','x']],'x',-20,20)['cases'],41)
    def test_077_false(self): self.assertEqual(finite_claim(['LT',['VAR','x'],['INT',2]],'x',0,5)['counterexample'],2)
    def test_078_rank(self): self.assertEqual(rank_candidates([['BOOL',0],['BOOL',1]],[9000,8000]),[0,1])
    def test_079_verify_over_score(self): self.assertEqual(verified_selection([['BOOL',0],['BOOL',1]],[9000,8000])['index'],1)
    def test_079_abstain(self): self.assertIsNone(verified_selection([['BOOL',0]],[10000])['index'])
    def test_080_report(self): self.assertEqual(hybrid_report(self.expr)['status'],'VERIFIED_LOCAL_GRAPH')
    def test_080_overflow(self):
        with self.assertRaises(ValueError): hybrid_report(['MUL',['INT',10**9],['INT',2]])
