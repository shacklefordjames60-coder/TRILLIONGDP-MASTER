#!/usr/bin/env python3
"""M0.160 synthetic checkpoint trust verifier; no release or gate authority.
Trust policy digest, current UTC clock and prior receipt head must come from
an independent external channel. No signing, key generation or mutation CLI.
Controlled POSIX filesystem; SQLite journal is a fixture, not production.
"""
from __future__ import annotations
import argparse, hashlib, json, sqlite3
from datetime import datetime, timezone
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
import registry_m0159 as r

POLICY='JMS-GRH/synthetic-trust-policy/v1'
RECEIPT='JMS-GRH/synthetic-checkpoint-receipt/v1'
PURPOSE='SYNTHETIC_CHECKPOINT_ONLY'
ZERO=r.ZERO
MAX_LIFETIME=86400
MAX_RECORDS=4096

class TrustError(ValueError): pass

def need(ok,msg):
    if not ok: raise TrustError(msg)

def fields(obj,names):
    need(type(obj) is dict and set(obj)==set(names.split()),'unexpected fields')

def text(x): return type(x) is str and 0<len(x)<=128 and x==x.strip() and x.isascii() and all(32<=ord(c)<127 for c in x)
def integer(x): return type(x) is int and 0<=x<2**63

def hexbytes(s,n):
    need(type(s) is str and len(s)==2*n and all(c in '0123456789abcdef' for c in s),'invalid hex encoding')
    return bytes.fromhex(s)

def utc(s):
    need(type(s) is str and len(s)==20,'invalid UTC timestamp')
    try: dt=datetime.strptime(s,'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    except ValueError as e: raise TrustError('invalid UTC timestamp') from e
    need(dt.strftime('%Y-%m-%dT%H:%M:%SZ')==s,'noncanonical UTC timestamp')
    return dt

def digest(tag,obj):
    return hashlib.sha256(b'JMS-GRH/M0160/'+tag.encode('ascii')+b'\0'+r.canonical_bytes(obj)).hexdigest()

def signing_bytes(payload): return b'JMS-GRH/M0160/checkpoint/v1\0'+r.canonical_bytes(payload)

def policy_digest(policy): return digest('policy',policy)
def receipt_digest(receipt): return digest('receipt',receipt)

def validate_policy(policy,pin,now):
    fields(policy,'schema purpose revision valid_from valid_until producer keys revoked')
    need(policy['schema']==POLICY and policy['purpose']==PURPOSE,'policy scope')
    need(r.is_hash(pin) and policy_digest(policy)==pin,'external policy pin mismatch')
    need(integer(policy['revision']) and policy['revision']>0,'policy revision')
    start,end=utc(policy['valid_from']),utc(policy['valid_until'])
    need(start<=now<end,'policy not current')
    producer=policy['producer']; fields(producer,'id org')
    need(text(producer['id']) and text(producer['org']),'producer identity')
    keys=policy['keys']; revoked=policy['revoked']
    need(type(keys) is list and 2<=len(keys)<=64 and type(revoked) is list,'key inventory')
    byid={}; material=set()
    for key in keys:
        fields(key,'key_id public_key role person_id org')
        for k in ('key_id','person_id','org'): need(text(key[k]),'invalid key identity')
        need(key['role'] in ('reviewer','authority'),'invalid role')
        raw=hexbytes(key['public_key'],32)
        need(key['key_id'] not in byid and raw not in material,'duplicate key identity/material')
        need(key['person_id']!=producer['id'] and key['org']!=producer['org'],'producer self approval')
        byid[key['key_id']]=key; material.add(raw)
    need(all(text(k) and k in byid for k in revoked) and len(set(revoked))==len(revoked),'revocation inventory')
    return byid

def verify_receipt(receipt,policy,pin,snapshot,prior_head,prior_epoch,*,now=None):
    """Verify exact snapshot + dual signatures under a current pinned policy.
    No side effects; the caller must supply authentic prior head and epoch.
    Success describes synthetic cryptographic consistency only.
    """
    now=datetime.now(timezone.utc) if now is None else now
    need(isinstance(now,datetime) and now.tzinfo is not None,'trusted clock required')
    keys=validate_policy(policy,pin,now)
    r.check_snapshot(snapshot)
    cp=r.checkpoint(snapshot)
    fields(receipt,'payload signatures'); p=receipt['payload']
    fields(p,'schema purpose policy_hash policy_revision prior_head epoch checkpoint producer_id issued_at expires_at nonce')
    need(p['schema']==RECEIPT and p['purpose']==PURPOSE,'receipt scope')
    need(p['policy_hash']==pin and integer(p['policy_revision']) and p['policy_revision']==policy['revision'],'policy binding')
    need(r.is_hash(prior_head) and integer(prior_epoch) and (prior_epoch==0)==(prior_head==ZERO),'invalid external prior')
    need(p['prior_head']==prior_head and integer(p['epoch']) and p['epoch']==prior_epoch+1 and p['epoch']==cp['epoch'],'stale or skipped epoch/head')
    need(r.canonical_bytes(p['checkpoint'])==r.canonical_bytes(cp),'checkpoint mismatch')
    need(p['producer_id']==policy['producer']['id'] and all(e['producer_id']==p['producer_id'] for e in snapshot['entries']),'producer label mismatch')
    hexbytes(p['nonce'],16)
    issued,expires=utc(p['issued_at']),utc(p['expires_at'])
    need(utc(policy['valid_from'])<=issued<=now<expires<=utc(policy['valid_until']),'receipt validity window')
    need(0<(expires-issued).total_seconds()<=MAX_LIFETIME,'receipt lifetime')
    signatures=receipt['signatures']; need(type(signatures) is list and len(signatures)==2,'two signatures required')
    people=set(); orgs=set(); roles=set(); used=set()
    for sig in signatures:
        fields(sig,'key_id signature'); kid=sig['key_id']
        need(text(kid) and kid in keys and kid not in used and kid not in policy['revoked'],'unknown, duplicate or revoked key')
        k=keys[kid]; used.add(kid); people.add(k['person_id']); orgs.add(k['org']); roles.add(k['role'])
        try: Ed25519PublicKey.from_public_bytes(hexbytes(k['public_key'],32)).verify(hexbytes(sig['signature'],64),signing_bytes(p))
        except InvalidSignature as e: raise TrustError('invalid signature') from e
    need(len(people)==len(orgs)==2 and roles=={'reviewer','authority'},'independent role quorum required')
    need([s['key_id'] for s in signatures]==sorted(used),'noncanonical signature order')
    return {'status':'PASS_SYNTHETIC_SIGNATURES','receipt_hash':receipt_digest(receipt),'epoch':cp['epoch'], 'certified_artifacts':0,'release_authorized':False,'gate_approved':False}

class SyntheticJournal:
    """Atomic sequence of verified synthetic receipts, externally anchored.
    Each transition requires the full prior snapshot and prior receipt head.
    No local trust-policy bootstrapping or public mutation command.
    """
    def __init__(self,path): self.path=Path(path)
    def initialize(self):
        # Exclusive file creation prevents destructive reinitialization.
        with self.path.open('xb'): pass
        db=sqlite3.connect(self.path)
        try:
            db.execute('PRAGMA synchronous=FULL')
            db.execute('CREATE TABLE receipts(epoch INTEGER PRIMARY KEY, head TEXT UNIQUE NOT NULL, parent TEXT NOT NULL, nonce TEXT UNIQUE NOT NULL, body BLOB NOT NULL)')
            db.commit()
        finally: db.close()
    def connect(self):
        db=sqlite3.connect(self.path.resolve().as_uri()+'?mode=rw',uri=True,timeout=5,isolation_level=None)
        db.execute('PRAGMA synchronous=FULL'); return db
    def _audit(self,db,expected_head,expected_epoch):
        need(r.is_hash(expected_head) and integer(expected_epoch) and expected_epoch<=MAX_RECORDS,'external anchor required')
        head=ZERO; epoch=0
        for seq,h,parent,nonce,body in db.execute('SELECT epoch,head,parent,nonce,body FROM receipts ORDER BY epoch'):
            epoch+=1; need(epoch<=MAX_RECORDS and seq==epoch and parent==head,'journal sequence mismatch')
            rec=json.loads(body,object_pairs_hook=r.unique); need(r.canonical_bytes(rec)==body,'noncanonical journal')
            p=rec['payload']; need(receipt_digest(rec)==h and p['prior_head']==parent and p['epoch']==epoch and p['nonce']==nonce,'journal digest mismatch'); head=h
        need(head==expected_head and epoch==expected_epoch,'external journal anchor mismatch')
        return {'head':head,'epoch':epoch}
    def audit(self,expected_head,expected_epoch):
        db=self.connect()
        try:
            db.execute('BEGIN'); return self._audit(db,expected_head,expected_epoch)
        finally: db.close()
    def reconcile(self,snapshot,expected_head,expected_epoch):
        """Bind a current JSON snapshot to an independently retained journal head.
        Does not reverify historical signatures or assert current authorization.
        """
        r.check_snapshot(snapshot)
        need(snapshot['epoch']==expected_epoch,'snapshot epoch mismatch')
        db=self.connect()
        try:
            db.execute('BEGIN'); result=self._audit(db,expected_head,expected_epoch)
            if expected_epoch:
                body=db.execute('SELECT body FROM receipts WHERE epoch=?',(expected_epoch,)).fetchone()[0]
                p=json.loads(body,object_pairs_hook=r.unique)['payload']
                need(r.canonical_bytes(p['checkpoint'])==r.canonical_bytes(r.checkpoint(snapshot)),'snapshot checkpoint mismatch')
            else:
                need(r.canonical_bytes(snapshot)==r.canonical_bytes(r.make_snapshot(0,r.ZERO,[])),'invalid genesis')
            return {**result,'snapshot_hash':snapshot['snapshot_hash'],'certified_artifacts':0,'release_authorized':False,'gate_approved':False}
        finally: db.close()
    def append(self,receipt,policy,pin,snapshot,prior_snapshot,prior_head,prior_epoch,*,now=None):
        r.check_snapshot(prior_snapshot); r.check_snapshot(snapshot)
        need(prior_snapshot['epoch']==prior_epoch and snapshot['parent']==prior_snapshot['snapshot_hash'],'snapshot lineage mismatch')
        before={e['key']:e for e in prior_snapshot['entries']}; after={e['key']:e for e in snapshot['entries']}
        need(len(after)==len(before)+1 and all(k in after and r.canonical_bytes(v)==r.canonical_bytes(after[k]) for k,v in before.items()),'snapshot not append-only')
        result=verify_receipt(receipt,policy,pin,snapshot,prior_head,prior_epoch,now=now)
        db=self.connect()
        try:
            db.execute('BEGIN IMMEDIATE'); self._audit(db,prior_head,prior_epoch)
            if prior_epoch:
                row=db.execute('SELECT body FROM receipts WHERE epoch=?',(prior_epoch,)).fetchone()
                previous=json.loads(row[0],object_pairs_hook=r.unique)['payload']
                need(r.canonical_bytes(previous['checkpoint'])==r.canonical_bytes(r.checkpoint(prior_snapshot)),'prior snapshot not bound to journal')
                need(receipt['payload']['policy_revision']>=previous['policy_revision'],'policy revision rollback')
                if receipt['payload']['policy_revision']==previous['policy_revision']:
                    need(receipt['payload']['policy_hash']==previous['policy_hash'],'policy changed without revision')
            db.execute('INSERT INTO receipts VALUES(?,?,?,?,?)',(result['epoch'],result['receipt_hash'],prior_head,receipt['payload']['nonce'],r.canonical_bytes(receipt)))
            db.execute('COMMIT'); return result
        except BaseException:
            if db.in_transaction: db.execute('ROLLBACK')
            raise
        finally: db.close()

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['verify','audit','reconcile']); p.add_argument('--journal',type=Path); p.add_argument('--receipt',type=Path); p.add_argument('--policy',type=Path); p.add_argument('--policy-pin'); p.add_argument('--snapshot',type=Path); p.add_argument('--prior-head',required=True); p.add_argument('--prior-epoch',type=int,required=True); a=p.parse_args()
    try:
        if a.command=='verify':
            need(all((a.receipt,a.policy,a.policy_pin,a.snapshot)),'verification inputs required')
            result=verify_receipt(r.read_json(a.receipt),r.read_json(a.policy),a.policy_pin,r.read_json(a.snapshot),a.prior_head,a.prior_epoch)
        elif a.command=='audit':
            need(a.journal is not None,'journal required'); result={'status':'PASS_ANCHORED_JOURNAL',**SyntheticJournal(a.journal).audit(a.prior_head,a.prior_epoch)}
        else:
            need(a.journal is not None and a.snapshot is not None,'journal and snapshot required')
            result={'status':'PASS_ANCHORED_SNAPSHOT',**SyntheticJournal(a.journal).reconcile(r.read_json(a.snapshot),a.prior_head,a.prior_epoch)}
    except (OSError,ValueError,TypeError,KeyError,RecursionError,sqlite3.Error) as e: result={'status':'FAIL','reason':str(e)}
    result.update(certified_artifacts=0,release_authorized=False,gate_approved=False)
    print(json.dumps(result,indent=2)); return int(result['status']=='FAIL')

if __name__=='__main__': raise SystemExit(main())
