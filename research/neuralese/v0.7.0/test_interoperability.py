import unittest
from interoperability import *

class InteroperabilityTests(unittest.TestCase):
    def setUp(self):
        self.a = learn_mapping([(c,100+i) for i,c in enumerate(CODES)])
        self.b = learn_mapping([(c,300-i) for i,c in enumerate(CODES)])
        self.e = ['EQ',['ADD',['INT',2],['INT',3]],['INT',5]]
        self.x = ['VAR','x']; self.one = ['INT',1]
        self.l = ['MUL',['ADD',self.x,self.one],['ADD',self.x,self.one]]
        self.r = ['ADD',['ADD',['MUL',self.x,self.x],['MUL',['INT',2],self.x]],self.one]
    def test_081(self): self.assertEqual(opcodes(self.e),[20,10,1,1,1])
    def test_082(self): self.assertEqual(transitions([self.e])[(1,1)],2)
    def test_083(self): self.assertEqual(set(self.a),set(CODES))
    def test_083_conflict(self):
        with self.assertRaises(ValueError): learn_mapping(list(self.a.items())+[(1,999)])
    def test_083_incomplete(self):
        with self.assertRaises(ValueError): learn_mapping([(1,2)])
    def test_084(self): self.assertEqual(mapped_encode(self.e,self.a)[0],self.a[20])
    def test_085(self): self.assertEqual(mapped_decode(mapped_encode(self.e,self.a),self.a),self.e)
    def test_085_truncated(self):
        with self.assertRaises(ValueError): mapped_decode([self.a[1]],self.a)
    def test_086(self): self.assertEqual(poly_mul({1:1,0:1},{1:1,0:1}),{0:1,1:2,2:1})
    def test_087(self): self.assertEqual(polynomial(self.l),{0:1,1:2,2:1})
    def test_088(self): self.assertTrue(identity(self.l,self.r)['equal'])
    def test_088_false(self): self.assertFalse(identity(self.l,self.x)['equal'])
    def test_089(self): self.assertEqual(exact_value(self.l,10),121)
    def test_090(self): self.assertTrue(check_polynomial(self.r,list(range(-20,21))))
    def test_091(self): self.assertNotEqual(mapping_digest(self.a),mapping_digest(self.b))
    def test_092(self):
        with self.assertRaises(ValueError): pinned_decode(mapped_encode(self.e,self.a),self.a,mapping_digest(self.b))
    def test_093(self): self.assertEqual(transcode(mapped_encode(self.e,self.a),self.a,self.b),mapped_encode(self.e,self.b))
    def test_094(self): self.assertEqual(interoperability([self.e],self.a,self.b)['passed'],1)
    def test_095(self): self.assertEqual(accuracy(3,4),Fraction(3,4))
    def test_096(self): self.assertEqual(envelope(self.e,self.a)['version'],'JNP7')
    def test_097(self): self.assertEqual(receive(envelope(self.e,self.a),self.a,mapping_digest(self.a)),self.e)
    def test_097_bad(self):
        p=envelope(self.e,self.a); p['version']='bad'
        with self.assertRaises(ValueError): receive(p,self.a,mapping_digest(self.a))
    def test_098(self): self.assertIs(verify_exchange(envelope(self.e,self.a),self.a,mapping_digest(self.a))['result'],True)
    def test_099(self): self.assertEqual(research_gate({},self.a,mapping_digest(self.a))['status'],'REJECTED')
    def test_099_good(self): self.assertFalse(research_gate(envelope(self.e,self.a),self.a,mapping_digest(self.a))['executionAuthorized'])
    def test_100(self): self.assertEqual(research_report([self.e],self.a,self.b)['accuracy'],'1')
