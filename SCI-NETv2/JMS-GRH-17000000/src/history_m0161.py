#!/usr/bin/env python3
"""M0.161 synthetic trust history. No production authority or timestamp service.
Caller must obtain anchor, policy pins and observation times independently.
Historical replay checks recorded validity, not current authorization. POSIX
controlled directory; bounded full replay; no automatic migration from v1.
"""
from __future__ import annotations
import argparse, json, sqlite3, os
from pathlib import Path
import registry_m0159 as r
import trust_m0160 as t

SCHEMA='JMS-GRH/synthetic-history/v1'
MAX_EVENTS=256
MAX_TOTAL=64*1024*1024
ZERO=r.ZERO


def event_hash(event):
    return r.digest('M0161-history-event',event)


def anchor(head=ZERO, sequence=0):
    t.need(r.is_hash(head) and t.integer(sequence) and sequence<=MAX_EVENTS and (head==ZERO)==(sequence==0),'invalid external anchor')
    return {'schema':SCHEMA,'head':head,'sequence':sequence}


def check_anchor(a):
    t.fields(a,'schema head sequence')
    t.need(a['schema']==SCHEMA,'anchor schema')
    return anchor(a['head'],a['sequence'])


class Replay:
    def __init__(self):
        self.head=ZERO; self.sequence=0; self.time=None
        self.policy=None; self.pin=None; self.policy_activated=None
        self.key_ids={}; self.material_ids={}; self.revoked={}
        self.snapshot=r.make_snapshot(0,ZERO,[]); self.receipt_head=ZERO
        self.nonces=set(); self.receipts=[]

    def apply(self,e):
        t.fields(e,'schema sequence parent observed_at kind body')
        t.need(e['schema']==SCHEMA and t.integer(e['sequence']) and e['sequence']==self.sequence+1 and e['sequence']<=MAX_EVENTS and e['parent']==self.head,'event sequence/parent')
        at=t.utc(e['observed_at'])
        t.need(self.time is None or at>=self.time,'observation time rollback')
        if e['kind']=='POLICY': self.policy_event(e['body'],at,e['observed_at'])
        elif e['kind']=='CHECKPOINT': self.checkpoint_event(e['body'],at)
        else: raise t.TrustError('unknown event kind')
        self.head=event_hash(e); self.sequence=e['sequence']; self.time=at

    def policy_event(self,b,at,stamp):
        t.fields(b,'policy pin')
        p=b['policy']; pin=b['pin']; keys=t.validate_policy(p,pin,at)
        if self.policy is None:
            t.need(p['revision']==1,'initial policy revision must be 1')
        else:
            t.need(p['revision']==self.policy['revision']+1,'policy revision gap or rollback')
            t.need(r.canonical_bytes(p['producer'])==r.canonical_bytes(self.policy['producer']),'producer change requires new history')
        for kid,k in keys.items():
            material=k['public_key']
            # Permanent identity binding; rotation requires a new key id.
            t.need(kid not in self.key_ids or self.key_ids[kid]==k,'key identity reassignment')
            t.need(material not in self.material_ids or self.material_ids[material]==kid,'key material alias')
            t.need(material not in self.revoked or kid in p['revoked'],'revoked key resurrection')
        for kid,k in keys.items():
            self.key_ids[kid]=k; self.material_ids[k['public_key']]=kid
            if kid in p['revoked']:
                self.revoked.setdefault(k['public_key'],{'key_id':kid,'first_observed_at':stamp,'policy_revision':p['revision']})
        self.policy=p; self.pin=pin; self.policy_activated=at

    def checkpoint_event(self,b,at):
        t.fields(b,'receipt snapshot')
        t.need(self.policy is not None,'no active policy')
        rec,s=b['receipt'],b['snapshot']; r.check_snapshot(s)
        old=self.snapshot
        t.need(s['parent']==old['snapshot_hash'] and s['epoch']==old['epoch']+1,'snapshot lineage')
        before={x['key']:x for x in old['entries']}; after={x['key']:x for x in s['entries']}
        t.need(len(after)==len(before)+1 and all(k in after and r.canonical_bytes(v)==r.canonical_bytes(after[k]) for k,v in before.items()),'non-append-only snapshot')
        verdict=t.verify_receipt(rec,self.policy,self.pin,s,self.receipt_head,old['epoch'],now=at)
        nonce=rec['payload']['nonce']; t.need(nonce not in self.nonces,'nonce replay')
        # Policy must have been activated before the receipt was observed;
        # issuance predating activation is rejected even if nominally valid.
        t.need(t.utc(rec['payload']['issued_at'])>=self.policy_activated,'receipt predates policy activation')
        keys={k['key_id']:k for k in self.policy['keys']}
        materials=[keys[sig['key_id']]['public_key'] for sig in rec['signatures']]
        self.receipts.append({'epoch':s['epoch'],'receipt_hash':verdict['receipt_hash'],'materials':materials})
        self.nonces.add(nonce); self.receipt_head=verdict['receipt_hash']; self.snapshot=s

    def result(self,as_of):
        t.need(self.time is None or self.time<=as_of,'history extends beyond observation horizon')
        affected=[rec['epoch'] for rec in self.receipts if any(k in self.revoked for k in rec['materials'])]
        return {'status':'PASS_SYNTHETIC_HISTORICAL_REPLAY','anchor':anchor(self.head,self.sequence),'checkpoint':r.checkpoint(self.snapshot),'receipt_head':self.receipt_head,'historical_receipts_verified':len(self.receipts),'later_revoked_receipt_epochs':affected,'revocations':sorted(self.revoked.values(),key=lambda x:x['key_id']),'policy_current':self.policy is not None and t.utc(self.policy['valid_from'])<=as_of<t.utc(self.policy['valid_until']),'timestamp_attested':False,'current_authorization_established':False,'gate_approved':False,'release_authorized':False,'certified_artifacts':0}


class SyntheticHistory:
    def __init__(self,path): self.path=Path(path)
    def connect(self):
        db=sqlite3.connect(self.path.resolve().as_uri()+'?mode=rw',uri=True,timeout=5,isolation_level=None)
        db.execute('PRAGMA synchronous=FULL'); return db

    def initialize(self):
        # Exclusive creation; interrupted initialization fails closed. Never reset.
        fd=os.open(self.path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600); os.close(fd)
        db=self.connect()
        try:
            db.execute('CREATE TABLE events(seq INTEGER PRIMARY KEY, head TEXT UNIQUE NOT NULL, body BLOB NOT NULL)')
        finally: db.close()
        return anchor()

    def _replay(self,db,expected,as_of):
        expected=check_anchor(expected); state=Replay(); total=0
        # Check size before reading blobs; bounded fixture, not hostile DB sandbox.
        count,size=db.execute('SELECT COUNT(*),COALESCE(SUM(length(body)),0) FROM events').fetchone()
        t.need(count<=MAX_EVENTS and size<=MAX_TOTAL,'history resource limit')
        for seq,head,body in db.execute('SELECT seq,head,body FROM events ORDER BY seq'):
            t.need(type(body) is bytes,'invalid stored body'); total+=len(body)
            t.need(total<=MAX_TOTAL and len(body)<=r.MAX_BYTES,'event resource limit')
            event=json.loads(body,object_pairs_hook=r.unique)
            t.need(r.canonical_bytes(event)==body,'noncanonical event encoding')
            state.apply(event)
            t.need(seq==state.sequence and head==state.head,'stored event digest mismatch')
        t.need(anchor(state.head,state.sequence)==expected,'external history anchor mismatch')
        state.result(as_of)
        return state,total

    def audit(self,expected,*,observed_at):
        as_of=t.utc(observed_at); db=self.connect()
        try:
            db.execute('BEGIN'); state,_=self._replay(db,expected,as_of); return state.result(as_of)
        finally: db.close()

    def _append(self,kind,body,expected,observed_at):
        at=t.utc(observed_at); db=self.connect()
        try:
            db.execute('BEGIN IMMEDIATE'); state,total=self._replay(db,expected,at)
            event={'schema':SCHEMA,'sequence':state.sequence+1,'parent':state.head,'observed_at':observed_at,'kind':kind,'body':body}
            raw=r.canonical_bytes(event)
            t.need(len(raw)<=r.MAX_BYTES and total+len(raw)<=MAX_TOTAL,'event resource limit')
            state.apply(event)
            db.execute('INSERT INTO events VALUES(?,?,?)',(state.sequence,state.head,raw))
            result=state.result(at); db.execute('COMMIT'); return result
        except BaseException:
            if db.in_transaction: db.execute('ROLLBACK')
            raise
        finally: db.close()

    def activate_policy(self,policy,external_pin,expected,*,observed_at):
        return self._append('POLICY',{'policy':policy,'pin':external_pin},expected,observed_at)

    def append_checkpoint(self,receipt,snapshot,expected,*,observed_at):
        return self._append('CHECKPOINT',{'receipt':receipt,'snapshot':snapshot},expected,observed_at)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('journal',type=Path); p.add_argument('--anchor',required=True,type=Path); p.add_argument('--observed-at',required=True)
    a=p.parse_args()
    try: result=SyntheticHistory(a.journal).audit(r.read_json(a.anchor),observed_at=a.observed_at)
    except (OSError,ValueError,TypeError,KeyError,RecursionError,sqlite3.Error) as exc:
        result={'status':'FAIL','reason':str(exc),'gate_approved':False,'release_authorized':False,'certified_artifacts':0}
    print(json.dumps(result,indent=2)); return int(result['status']=='FAIL')

if __name__=='__main__': raise SystemExit(main())
