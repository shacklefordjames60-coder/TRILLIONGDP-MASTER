"""CERT15 local receipt-validation prototype. NEVER authorizes a real gate.
Trust roots, expectations and time are supplied by an externally controlled caller.
The only implemented policy mode is SIMULATION. No real receipts accepted.
"""
import hashlib,json,re,sqlite3
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature
FIELDS={'project','scope','gate','artifact_sha256','source_sha256','environment_sha256','policy_sha256','evidence_sha256','epoch','producer_id','reviewer_id','decision_id','issued_at','expires_at','verdict'}
HEX=re.compile(r'[a-f0-9]{64}\Z'); ID=re.compile(r'[A-Za-z0-9_.:/-]{1,128}\Z')
DOMAIN=b'CMIE-TEST-RECEIPT-v1\x00'
class Rejected(ValueError):pass

def require(h,why):
    if not h:raise Rejected(why)

def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        require(k not in d,'duplicate JSON field');d[k]=v
    return d

def decode(raw):
    try:
        require(type(raw) is bytes and len(raw)<=16384,'size/type')
        return json.loads(raw.decode('utf-8'),object_pairs_hook=unique_pairs,parse_constant=lambda _: (_ for _ in ()).throw(Rejected('nonfinite')))
    except (UnicodeError,ValueError,TypeError) as e:raise Rejected(str(e)) from e

def canonical(payload):
    require(type(payload) is dict and set(payload)==FIELDS,'schema')
    for k,v in payload.items():
        if k in ('epoch','issued_at','expires_at'):
            require(type(v) is int and 0<=v<2**63,'integer field')
        elif k.endswith('_sha256'):
            require(type(v) is str and HEX.fullmatch(v) is not None,'digest field')
        else:require(type(v) is str and ID.fullmatch(v) is not None,'identifier field')
    require(payload['project']=='JMS-GRH-17000000' and payload['gate'] in {f'G{i}' for i in range(8)},'project/gate')
    require(payload['verdict'] in ('ACCEPT','REJECT','ABSTAIN'),'verdict')
    return json.dumps(payload,sort_keys=True,ensure_ascii=True,separators=(',',':')).encode('ascii')

def init_db(db,epoch):
    db.execute('CREATE TABLE IF NOT EXISTS control (id INTEGER PRIMARY KEY CHECK(id=1), epoch INTEGER NOT NULL)')
    db.execute('INSERT OR IGNORE INTO control VALUES(1,?)',(epoch,))
    db.execute('CREATE TABLE IF NOT EXISTS receipts (decision_id TEXT PRIMARY KEY, epoch INTEGER NOT NULL, gate TEXT NOT NULL, scope TEXT NOT NULL, artifact TEXT NOT NULL, digest TEXT NOT NULL, UNIQUE(epoch,gate,scope,artifact))')
    db.commit()

def verify_and_record(raw,*,policy,expected,db,now):
    require(policy.get('mode')=='SIMULATION','production disabled')
    obj=decode(raw);require(type(obj) is dict and set(obj)=={'payload','signature'},'envelope schema')
    p=obj['payload'];b=canonical(p);s=obj['signature'];require(type(s) is str and re.fullmatch('[a-f0-9]{128}',s) is not None,'signature encoding')
    binding={'project','scope','gate','artifact_sha256','source_sha256','environment_sha256','policy_sha256','evidence_sha256','epoch','producer_id'}
    require(set(expected)==binding,'expected binding schema')
    require(all(p[k]==expected[k] and type(p[k]) is type(expected[k]) for k in binding),'binding mismatch')
    require(p['producer_id']!=p['reviewer_id'],'self approval')
    key=policy.get('reviewers',{}).get(p['reviewer_id'])
    require(key is not None and p['reviewer_id'] not in policy.get('revoked',set()),'unauthorized/revoked')
    require(type(now) is int and p['issued_at']<=now<p['expires_at'] and 0<p['expires_at']-p['issued_at']<=86400,'time/expiry')
    try:Ed25519PublicKey.from_public_bytes(key).verify(bytes.fromhex(s),DOMAIN+b)
    except (InvalidSignature,ValueError,TypeError) as e:raise Rejected('invalid signature') from e
    digest=hashlib.sha256(DOMAIN+b+bytes.fromhex(s)).hexdigest()
    try:
        db.execute('BEGIN IMMEDIATE')
        require(db.execute('SELECT epoch FROM control WHERE id=1').fetchone()==(p['epoch'],),'stale epoch')
        db.execute('INSERT INTO receipts VALUES(?,?,?,?,?,?)',(p['decision_id'],p['epoch'],p['gate'],p['scope'],p['artifact_sha256'],digest))
        db.commit()
    except (sqlite3.IntegrityError,sqlite3.OperationalError,Rejected) as e:
        db.rollback();raise Rejected('transaction rejected: '+str(e)) from e
    return {'status':'SIMULATION_RECEIPT_RECORDED','receipt_digest':digest,'gate_opened':False,'certified_artifacts':0}
