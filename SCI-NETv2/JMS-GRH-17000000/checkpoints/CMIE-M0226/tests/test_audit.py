import json, tempfile, shutil, unittest
from pathlib import Path
from audit import audit, classify_log, graph_check, load_json, REQUIRED
FIXTURE=Path(__file__).resolve().parents[1]/'evidence'
class AuditTests(unittest.TestCase):
 def test_baseline(self):
  r=audit(FIXTURE); self.assertFalse(r['errors']); self.assertEqual(r['requirements'],40); self.assertEqual(r['open_obligations'],16)
 def test_never_authorizes(self):
  r=audit(FIXTURE); self.assertIs(r['authorization'],False); self.assertEqual(r['certified_artifacts'],0)
 def test_log_memory(self): self.assertIn('MEMORY_FAILURE',classify_log('memory allocation of 5 bytes failed')['observed_indicators'])
 def test_log_thread(self): self.assertIn('THREAD_FAILURE',classify_log('failed to create thread')['observed_indicators'])
 def test_log_timeout(self): self.assertIn('TIME_LIMIT',classify_log('stopped at time limit')['observed_indicators'])
 def test_log_checkpoint(self): self.assertEqual(classify_log('check 130000/202142 theorem x')['last_checkpoint'],[130000,202142])
 def test_fake_success(self): self.assertEqual(classify_log('PASS\nexit=0')['classification'],'NO_VERIFIED_LOCAL_VERDICT')
 def test_invalid_progress(self):
  with self.assertRaises(ValueError): classify_log('check 3/2 theorem x')
 def test_cycle(self):
  with self.assertRaises(ValueError): graph_check({'a':['b'],'b':['a']})
 def test_unknown_dependency(self):
  with self.assertRaises(ValueError): graph_check({'a':['b']})
 def test_valid_dependency(self): graph_check({'a':[],'b':['a']})
 def test_duplicate_json(self):
  with self.assertRaises(ValueError): load_json(b'{"a":0,"a":1}')
 def test_nonfinite_json(self):
  with self.assertRaises(ValueError): load_json(b'{"a":NaN}')
 def test_mutation(self):
  with tempfile.TemporaryDirectory() as td:
   shutil.copytree(FIXTURE,Path(td)/'p'); p=Path(td)/'p'; (p/'gate-contracts.json').write_bytes(b'{}'); self.assertTrue(audit(p)['errors'])
 def test_missing(self):
  with tempfile.TemporaryDirectory() as td: self.assertTrue(audit(td)['errors'])
 def test_forged_structural_audit(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'p'; shutil.copytree(FIXTURE,p); f=p/'project-structural-audit.json'; a=json.loads(f.read_text()); a['approved_gates']=True; f.write_text(json.dumps(a)); self.assertTrue(audit(p)['errors'])
 def test_export_metadata_mismatch(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/'p'; shutil.copytree(FIXTURE,p); (p/'compact-solution.check.log').write_text('forged'); self.assertTrue(audit(p)['errors'])
if __name__=='__main__': unittest.main()
