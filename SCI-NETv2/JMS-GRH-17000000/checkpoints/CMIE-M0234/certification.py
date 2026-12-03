"""M0.234 producer-side review inventory and exact-rational record checks.
No approval/signing capability. A record check does not authenticate its numeric inputs.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, hashlib, math
from backend import distance2,winding
ROOT=Path(__file__).resolve().parent

def load(name):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate JSON key')
            d[k]=v
        return d
    return json.loads((ROOT/name).read_text(),object_pairs_hook=unique,parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
def sha(name): return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
def check_region(r):
    T=Q(r['height']); rows=r['records']; poly=[]; failed=0; edges=[]
    if T not in (6,8,10) or len(rows)!=r['segments']: raise ValueError('region/count mismatch')
    for row in rows:
        a,b,p=[tuple(Q(x) for x in row[k]) for k in ('a','b','vertex')]
        if not (len(a)==len(b)==len(p)==2 and 0<=a[0]<=T and abs(a[1])<=Q(1,2) and 0<=b[0]<=T and abs(b[1])<=Q(1,2)): raise ValueError('coordinate scope')
        if a==b: raise ValueError('degenerate contour edge')
        if a[1]==b[1]==-Q(1,2) and a[0]<b[0]: side=0
        elif a[0]==b[0]==T and a[1]<b[1]: side=1
        elif a[1]==b[1]==Q(1,2) and a[0]>b[0]: side=2
        elif a[0]==b[0]==0 and a[1]>b[1]: side=3
        else: raise ValueError('invalid rectangle traversal')
        edges.append((a,b,side)); poly.append(p)
    if edges[0][0]!=(0,-Q(1,2)) or [e[2] for e in edges]!=sorted(e[2] for e in edges) or set(e[2] for e in edges)!={0,1,2,3}: raise ValueError('boundary coverage')
    for j,(row,edge) in enumerate(zip(rows,edges)):
        k=(j+1)%len(rows)
        if edge[1]!=edges[k][0]: raise ValueError('noncontiguous contour')
        dist=distance2(poly[j],poly[k]); err=row['error_upper']
        if not isinstance(err,(int,float)) or not math.isfinite(err) or err<0 or dist!=Q(row['distance_squared']): raise ValueError('invalid distance/error')
        ok=dist>Q(err)**2
        if row['pass'] is not ok: raise ValueError('forged segment status')
        failed+=not ok
    count=None if failed else winding(poly)
    if count!=r['winding'] or failed!=r['failed_segments']: raise ValueError('forged count')
    prev=None; brackets=[]
    if len(r['signs'])!=4*T+1: raise ValueError('sign grid coverage')
    for j,z in enumerate(r['signs']):
        t=Q(z['t']); lo,hi=z['enclosure']
        if t!=Q(j,4) or not all(math.isfinite(v) for v in (lo,hi)) or lo>hi: raise ValueError('invalid sign enclosure')
        s=1 if lo>0 else -1 if hi<0 else 0
        if s!=z['sign']: raise ValueError('forged sign')
        if s:
            if prev and s!=prev[1]: brackets.append([str(prev[0]),str(t)])
            prev=(t,s)
    complete=count is not None and count==len(brackets) and all(Q(a)>0 and Q(b)<T for a,b in brackets)
    if r['real_brackets']!=brackets or r['complete_conditional'] is not complete or r['certified_artifacts']!=0: raise ValueError('reconciliation mismatch')
    return {'height':int(T),'record_consistency':'PASS','winding':count,'positive_real_brackets':len(brackets),'conditional_complete':complete,'failed_segments':failed}

def audit():
    g=load('gate-contracts.json'); o=load('proof-obligations.json'); gates=g['gates']
    if set(gates)!={f'G{i}' for i in range(8)} or g['open_gates']!=0 or g['certified_artifacts']!=0 or o['authorized'] is not False: raise ValueError('scope mismatch')
    req=[{'gate':k,'id':r['id'],'status':'PENDING_INDEPENDENT_EVIDENCE'} for k,v in gates.items() for r in v['requirements']]
    if len(req)!=40 or len({r['id'] for r in req})!=40 or any(v['status']!='CLOSED_PENDING_INDEPENDENT_EVIDENCE' or v['local_decision'] is not None for v in gates.values()): raise ValueError('gate state mismatch')
    obligations=o['obligations']
    if len(obligations)!=16 or any(v['status']!='OPEN_UNVERIFIED' for v in obligations): raise ValueError('obligation state mismatch')
    results=[check_region(load(f'result-T{t}.json')) for t in (6,8,10)]
    evidence={'G0':['gate-contracts.json','proof-obligations.json','parent-checkpoint.json'], 'G1':[], 'G2':['result-T6.json','result-T8.json','result-T10.json','backend.py'], 'G3':[], 'G4':['backend.py','spectral.py','spectral-results.json','SPECTRAL.md'], 'G5':['parent-checkpoint.json'], 'G6':[], 'G7':[]}
    return {'checkpoint':'M0.234','classification':'UNSIGNED_PRODUCER_REVIEW_PACKET_NOT_CERTIFIED','record_checks':results,'gate_status':{k:{'state':'CLOSED','candidate_evidence':[{ 'file':p,'sha256':sha(p)} for p in files]} for k,files in evidence.items()},'requirements':req,'obligations':[{'id':v['obligation_id'],'status':v['status']} for v in obligations],'approved_gates':0,'certified_artifacts':0,'target':17000000,'production_authorized':False,'universal_hecke23_grh':'OPEN','universal_hecke_grh':'OPEN','signed_independent_decision':None}
if __name__=='__main__': print(json.dumps(audit(),indent=2))
