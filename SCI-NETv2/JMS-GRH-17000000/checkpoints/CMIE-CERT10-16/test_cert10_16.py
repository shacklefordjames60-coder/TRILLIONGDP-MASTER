import json,sqlite3,unittest,copy,hashlib
from fractions import Fraction as Q
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
import receipt_validation as V
from contour_exact import bernstein_edge,split,certify,winding,eval_poly,load_coeffs,error_bound
R=Path(__file__).resolve().parent
class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.k=Ed25519PrivateKey.generate();self.policy={'mode':'SIMULATION','reviewers':{'test-reviewer':self.k.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw)},'revoked':set()};self.db=sqlite3.connect(':memory:');V.init_db(self.db,7)
        self.p={'project':'JMS-GRH-17000000','gate':'G4','scope':'test-only','epoch':7,'producer_id':'test-producer','reviewer_id':'test-reviewer','decision_id':'test-1','issued_at':100,'expires_at':200,'verdict':'ACCEPT'}
        self.p.update({x:'a'*64 for x in V.FIELDS if x.endswith('_sha256')});self.exp={k:v for k,v in self.p.items() if k not in {'reviewer_id','decision_id','issued_at','expires_at','verdict'}}
    def tearDown(self):self.db.close()
    def wire(self,p=None):
        p=self.p if p is None else p;return json.dumps({'payload':p,'signature':self.k.sign(V.DOMAIN+V.canonical(p)).hex()}).encode()
    def runv(self,raw=None):return V.verify_and_record(self.wire() if raw is None else raw,policy=self.policy,expected=self.exp,db=self.db,now=150)
    def reject(self,raw=None):
        with self.assertRaises(V.Rejected):self.runv(raw)
    def test_accept_simulation_only(self):self.assertFalse(self.runv()['gate_opened'])
    def test_replay(self):self.runv();self.reject()
    def test_same_scope_new_decision(self):self.runv();self.p['decision_id']='test-2';self.reject()
    def test_wrong_artifact(self):self.p['artifact_sha256']='b'*64;self.reject()
    def test_wrong_scope(self):self.p['scope']='other';self.reject()
    def test_wrong_policy(self):self.p['policy_sha256']='b'*64;self.reject()
    def test_tamper_signature(self):
        a=json.loads(self.wire());a['signature']='00'*64;self.reject(json.dumps(a).encode())
    def test_self_approval(self):self.p['reviewer_id']=self.p['producer_id'];self.reject()
    def test_unknown_reviewer(self):self.p['reviewer_id']='unknown';self.reject()
    def test_revoked(self):self.policy['revoked'].add('test-reviewer');self.reject()
    def test_expired(self):self.p['expires_at']=150;self.reject()
    def test_future_issued(self):self.p['issued_at']=151;self.reject()
    def test_stale_epoch(self):self.db.execute('UPDATE control SET epoch=8');self.db.commit();self.reject()
    def test_production_disabled(self):self.policy['mode']='PRODUCTION';self.reject()
    def test_duplicate_field(self):self.reject(b'{"payload":{},"payload":{},"signature":""}')
    def test_bool_epoch(self):
        a=json.loads(self.wire());a['payload']['epoch']=True;self.reject(json.dumps(a).encode())
    def test_missing_field(self):
        a=json.loads(self.wire());del a['payload']['gate'];self.reject(json.dumps(a).encode())
    def test_nonfinite(self):self.reject(b'{"payload":NaN,"signature":""}')
    def test_failed_transaction_no_insert(self):self.p['scope']='other';self.reject();self.assertEqual(self.db.execute('SELECT count(*) FROM receipts').fetchone(),(0,))
class ContourTests(unittest.TestCase):
    def test_exact_composition(self):
        v,D=bernstein_edge([Q(1),Q(2),Q(3)],(0,0),(2,0));self.assertEqual([Q(x,D) for x,y in v],[1,2,6])
    def test_split(self):
        a,b,d=split([(0,0),(4,0),(8,0)],1);self.assertEqual([Q(x,d) for x,y in a],[0,2,4]);self.assertEqual([Q(x,d) for x,y in b],[4,6,8])
    def test_strict_boundary(self):
        with self.assertRaises(ValueError):certify([(1,0)],1,Q(1),depth=18)
    def test_winding_orientation(self):
        p=[(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)];e=list(zip(p,p[1:]));self.assertEqual(winding(e),1);self.assertEqual(winding([(b,a) for a,b in e]),-1)
    def test_saved_region_counts(self):
        a=json.loads((R/'contour-results.json').read_text());self.assertEqual([x['winding'] for x in a],[1,2,3,5]);self.assertTrue(all(x['regional_completeness_conditional'] for x in a))
    def test_fresh_overlap(self):self.assertEqual(len(load_coeffs()[1]),97)
    def test_positive_remainder(self):self.assertGreater(error_bound(load_coeffs()[1],12),0)
if __name__=='__main__':unittest.main()
