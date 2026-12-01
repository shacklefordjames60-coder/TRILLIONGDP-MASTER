"""M0.167 adversarial mathematical fixtures; no L-function zero claims."""
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from JMS_GRH_17000000_MASTER_M0158 import (
    Interval as I, ExactComplex as C, ComplexBox as B, ContourSegment as S,
    RectangleWitness as W, _ReferenceMath as M, _reconcile_zero_regions as reconcile,
    _adaptive_rectangle_count as adaptive, AdaptivePolicy, ContourImageProvider,
    SegmentReply,
)
F, E, OTHER = 'a'*64, 'b'*64, 'c'*64

def box(x0,x1,y0,y1):
    return B(I(Q(x0),Q(x1)),I(Q(y0),Q(y1)))

def identity_witness(d, f=F):
    x,y=d.re,d.im
    p=[C(x.lo,y.lo),C(x.hi,y.lo),C(x.hi,y.hi),C(x.lo,y.hi)]
    return W(d,tuple(S(a,b,box(min(a.re,b.re),max(a.re,b.re),
        min(a.im,b.im),max(a.im,b.im)),E) for a,b in zip(p,p[1:]+p[:1])),f)

class Provider(ContourImageProvider):
    def __init__(self, mode): self.mode=mode
    def enclose_segment(self,r):
        if self.mode=='error': raise RuntimeError('synthetic failure')
        return SegmentReply(OTHER if self.mode=='swapped' else r.identity(),
                            box(-1,1,-1,1), E)

class AdversarialMath(unittest.TestCase):
    def setUp(self):
        self.outer=identity_witness(box(-2,2,-2,2))
        self.inner=identity_witness(box(-1,1,-1,1))

    def test_identity_count_and_nonpromotion(self):
        r=self.outer.count()
        self.assertEqual(r['conditional_zero_count'],1)
        for key in ('input_evidence_verified','holomorphy_verified','project_certified','universal_grh_verified'):
            self.assertFalse(r[key])

    def test_boundary_zero_unresolved(self):
        self.assertEqual(identity_witness(box(0,2,-1,1)).count()['reason'],'IMAGE_BOX_MAY_CONTAIN_ZERO')

    def test_reversed_boundary_rejected(self):
        with self.assertRaises(ValueError): W(self.outer.domain,self.outer.segments[::-1],F).count()

    def test_truncated_boundary_rejected(self):
        with self.assertRaises(ValueError): W(self.outer.domain,self.outer.segments[:-1],F).count()

    def test_function_mismatch(self):
        self.assertEqual(reconcile(self.outer,(identity_witness(self.inner.domain,OTHER),))['reason'],'FUNCTION_MISMATCH')

    def test_overlap_rejected(self):
        self.assertEqual(reconcile(self.outer,(self.inner,self.inner))['reason'],'INNER_CLOSED_REGIONS_OVERLAP')

    def test_outside_rejected(self):
        self.assertEqual(reconcile(self.outer,(self.outer,))['reason'],'INNER_NOT_STRICTLY_CONTAINED')

    def test_missing_region(self):
        self.assertEqual(reconcile(self.outer,())['reason'],'REGION_INCOMPLETE')

    def test_symmetry_digest_not_proof(self):
        r=reconcile(self.outer,(self.inner,),E)
        self.assertEqual(r['predicate'],'CONDITIONAL_REGIONAL_COMPLETENESS')
        self.assertTrue(r['conditional_all_real_simple'])
        self.assertFalse(r['symmetry_verified'])
        self.assertFalse(r['universal_grh_verified'])

    def test_backend_failures(self):
        for mode,reason in [('error','PROVIDER_FAILURE'),('swapped','INVALID_REPLY_BINDING'),('wide','SUBDIVISION_DEPTH_EXHAUSTED')]:
            r=adaptive(self.outer.domain,F,E,Provider(mode),AdaptivePolicy((64,),0,4))
            self.assertEqual(r['reason'],reason)
            self.assertIsNone(r['conditional_zero_count'])

    def test_budget(self):
        r=adaptive(self.outer.domain,F,E,Provider('wide'),AdaptivePolicy((64,),12,4))
        self.assertEqual(r['reason'],'CALL_BUDGET_EXHAUSTED')
        self.assertEqual(r['calls'],4)
        self.assertIsNone(r['conditional_zero_count'])

    def test_finite_positivity_not_global(self):
        # A positive weighted measure with a negative-support node.
        p=[I.point(1+2**k+Q(1,1000)*(-4)**k) for k in range(12)]
        self.assertEqual(M.positive_ldl(M.hankel(p,2)).predicate,'FINITE_POSITIVE_DEFINITE')
        self.assertLess(p[11].hi,0)
        self.assertEqual(M.negative_witness(M.hankel(p,1,11),[Q(1)]).predicate,'NEGATIVE_HANKEL_WITNESS')

    @unittest.expectedFailure
    def test_known_gap_boolean_count(self):
        # Strict integer schema should reject bool; inherited helper does not.
        with self.assertRaises((ValueError,TypeError)): M.zero_count_complete(True,[1])

    @unittest.expectedFailure
    def test_known_gap_float_count(self):
        with self.assertRaises((ValueError,TypeError)): M.zero_count_complete(1.0,[1])

if __name__=='__main__': unittest.main()
