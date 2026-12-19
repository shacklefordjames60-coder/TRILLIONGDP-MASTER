import copy
import unittest
from adaptive_language import *
from learned_language import emit

class AdaptiveTests(unittest.TestCase):
    def setUp(self):
        self.m=list(hypotheses())[-1]; self.oracle=lambda w: prediction(w,self.m)
        self.c=discover(self.oracle); self.k=b'k'*32; self.ctx=('a','b','challenge-1')
    def gate(self): return Gate(self.k,*self.ctx,pin(self.m))
    def test_131(self): self.assertEqual(len(PROBES),20)
    def test_132(self): self.assertEqual(sum(partition(PROBES[0],list(hypotheses())).values()),12)
    def test_133(self): self.assertLess(max(partition(choose(list(hypotheses())),list(hypotheses())).values()),12)
    def test_134(self): self.assertEqual(self.c['mapping'],self.m)
    def test_134_all(self):
        for m in hypotheses(): self.assertEqual(discover(lambda w:prediction(w,m))['mapping'],m)
    def test_135_budget(self): self.assertEqual(discover(self.oracle,0)['status'],'AMBIGUOUS')
    def test_135_wrong(self): self.assertEqual(discover(lambda w:999)['status'],'INCONSISTENT')
    def test_136(self):
        for m in hypotheses():
            for w in PROBES: self.assertEqual(typed(direct_probe(w,m)),typed(prediction(w,m)))
    def test_137(self): self.assertTrue(verify_certificate(self.c))
    def test_137_tamper(self):
        c=copy.deepcopy(self.c); c['observations'][0][1]=999; self.assertFalse(verify_certificate(c))
    def test_137_incomplete(self):
        c=copy.deepcopy(self.c); c['observations']=c['observations'][:1]; self.assertFalse(verify_certificate(c))
    def test_138(self): self.assertEqual(len(seal(self.c,self.k,*self.ctx)['mac']),64)
    def test_138_key(self):
        with self.assertRaises(ValueError): seal(self.c,b'bad',*self.ctx)
    def test_139(self): self.assertEqual(self.gate().accept(seal(self.c,self.k,*self.ctx))['mapping'],self.m)
    def test_139_replay(self):
        g=self.gate(); p=seal(self.c,self.k,*self.ctx); g.accept(p)
        with self.assertRaises(ValueError): g.accept(p)
    def test_139_mac(self):
        p=seal(self.c,b'x'*32,*self.ctx)
        with self.assertRaises(ValueError): self.gate().accept(p)
    def test_139_context(self):
        with self.assertRaises(ValueError): self.gate().accept(seal(self.c,self.k,'a','b','wrong'))
    def test_139_pin(self):
        with self.assertRaises(ValueError): Gate(self.k,*self.ctx,'0'*64).accept(seal(self.c,self.k,*self.ctx))
    def test_140(self):
        e=['EQ',['INT',2],['INT',2]]; r=exchange(emit(e,self.m),seal(self.c,self.k,*self.ctx),self.gate()); self.assertIs(r['value'],True); self.assertFalse(r['executionAuthorized'])
