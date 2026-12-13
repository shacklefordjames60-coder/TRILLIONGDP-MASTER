import unittest
from fractions import Fraction
from omega_guard.jmie01 import (
    Interval, weighted_risk, residual_upper, robust_pd, spectral_power,
    evidence_digest, verify_chain, GENESIS, Gate, GATES, disposition
)

class JMIE01Tests(unittest.TestCase):
    def setUp(self):
        self.gates = {g: Gate.PASS for g in GATES}
        self.opts = dict(human_authorized=True, source_verified=True, simulation=False)

    def test_exact_weighted_interval(self):
        result = weighted_risk([Interval("1/10","2/10"), Interval("3/10","5/10")],
                               ["3/4","1/4"])
        self.assertEqual(result, Interval("3/20","11/40"))

    def test_reversed_interval(self):
        with self.assertRaises(ValueError):
            Interval(1,0)

    def test_float_rejected(self):
        with self.assertRaises(TypeError):
            Interval(0.1,1)

    def test_negative_weights(self):
        with self.assertRaises(ValueError):
            weighted_risk([Interval(0,1),Interval(0,1)],[-1,2])

    def test_invalid_risk(self):
        with self.assertRaises(ValueError):
            weighted_risk([Interval(0,2)],[1])

    def test_missing_tail(self):
        self.assertIsNone(residual_upper(Interval(0,"1/5"),None))

    def test_bounded_tail(self):
        self.assertEqual(residual_upper(Interval(0,"1/5"),"1/10"), Fraction(3,10))

    def test_robust_pd(self):
        a,b = Interval(1,1),Interval("-1/4","1/4")
        self.assertTrue(robust_pd([[a,b],[b,a]]))

    def test_singular_inconclusive(self):
        a = Interval(1,1)
        self.assertFalse(robust_pd([[a,a],[a,a]]))

    def test_spectral_peak(self):
        power = spectral_power([1,-1]*8)
        self.assertEqual(max(range(len(power)), key=power.__getitem__),8)

    def test_nonfinite_spectral_input(self):
        with self.assertRaises(ValueError):
            spectral_power([0,float("nan")])

    def test_canonical_hash(self):
        self.assertEqual(evidence_digest(GENESIS,{"a":1,"b":2}),
                         evidence_digest(GENESIS,{"b":2,"a":1}))

    def test_chain_tampering(self):
        records = [{"id":1},{"id":2}]
        head = evidence_digest(evidence_digest(GENESIS,records[0]),records[1])
        self.assertTrue(verify_chain(records,head))
        self.assertFalse(verify_chain([{"id":9},records[1]],head))

    def test_missing_gate(self):
        del self.gates["G7"]
        self.assertEqual(disposition(self.gates,0,1,**self.opts),"HELD_GATES")

    def test_unknown_gate(self):
        self.gates["G3"] = Gate.UNKNOWN
        self.assertEqual(disposition(self.gates,0,1,**self.opts),"HELD_GATES")

    def test_untrusted_source(self):
        self.opts["source_verified"] = False
        self.assertEqual(disposition(self.gates,0,1,**self.opts),"HALTED_SOURCE_UNVERIFIED")

    def test_unknown_residual(self):
        self.assertEqual(disposition(self.gates,None,1,**self.opts),"HELD_UNBOUNDED_RISK")

    def test_threshold_equality(self):
        self.assertEqual(disposition(self.gates,"1/2","1/2",**self.opts),"BLOCKED_RISK")

    def test_no_authorization(self):
        self.opts["human_authorized"] = False
        self.assertEqual(disposition(self.gates,0,1,**self.opts),"HELD_AUTHORIZATION")

    def test_simulation_lock(self):
        self.assertEqual(disposition(self.gates,0,1),"SIMULATION_ONLY")

    def test_eligibility_not_execution(self):
        self.assertEqual(disposition(self.gates,"1/10","1/2",**self.opts),
                         "ELIGIBLE_NOT_EXECUTED")

if __name__ == "__main__":
    unittest.main()
