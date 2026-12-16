import unittest
from tools.thermal_model import resistance, drop, sweep
from tools.qualification import assess, GATES

class Thermal(unittest.TestCase):
    def test_resistance_units(self): self.assertAlmostEqual(resistance([(0.2,0.5)]),0.0004)
    def test_multilayer(self): self.assertAlmostEqual(resistance([(0.1,0.2),(0.1,1)]),0.0006)
    def test_heat_flux(self): self.assertAlmostEqual(drop([(0.2,0.5)],10000),4)
    def test_interface(self): self.assertAlmostEqual(drop([(0.2,0.5)],10000,0.0005),9)
    def test_zero_flux(self): self.assertEqual(drop([(0.2,0.5)],0),0)
    def test_invalid_layers(self):
        for v in ([],[(0,1)],[(1,0)],[(1,float('nan'))],[(float('inf'),1)]):
            with self.subTest(v=v), self.assertRaises(ValueError): resistance(v)
    def test_bad_interface(self):
        with self.assertRaises(ValueError): resistance([(1,1)],-1)
    def test_bad_flux(self):
        with self.assertRaises(ValueError): drop([(1,1)],-1)
    def test_sweep(self):
        result=sweep(); self.assertEqual(len(result['rows']),36); self.assertFalse(result['physical_validation'])

class Qualification(unittest.TestCase):
    def test_all_open(self): self.assertEqual(assess({g:{'status':'NOT_RUN'} for g in GATES})['open_gates'],list(GATES))
    def test_missing_gate(self):
        with self.assertRaises(ValueError): assess({})
    def test_no_evidence(self): self.assertEqual(assess({g:{'status':'REVIEWED_PASS'} for g in GATES})['status'],'BLOCKED')
    def test_review_never_authorizes(self):
        result=assess({g:{'status':'REVIEWED_PASS','evidence_id':'synthetic','reviewer':'synthetic','approval_reference':'synthetic'} for g in GATES}); self.assertEqual(result['status'],'DOCUMENTATION_READY_FOR_INDEPENDENT_REVIEW'); self.assertFalse(result['deployment_authorized']); self.assertFalse(result['certified'])
    def test_one_failure(self):
        data={g:{'status':'REVIEWED_PASS','evidence_id':'synthetic','reviewer':'synthetic','approval_reference':'synthetic'} for g in GATES}; data['G2']['status']='FAIL'; self.assertEqual(assess(data)['open_gates'],['G2'])
