"""Fail-closed producer audit, no signature or authorization functionality."""
import hashlib,json
from pathlib import Path
from recordcheck import load,check_region
ROOT=Path(__file__).resolve().parent
def require(ok):
    if not ok: raise ValueError("contract state mismatch")
def audit():
    g=load('gate-contracts.json'); o=load('proof-obligations.json'); r=load('spectral-results.json'); z=load('reconciliation.json')
    require(set(g['gates'])=={f'G{i}' for i in range(8)} and g['open_gates']==g['certified_artifacts']==0 and not o['authorized'])
    require(all(v['local_decision'] is None and v['status']=='CLOSED_PENDING_INDEPENDENT_EVIDENCE' for v in g['gates'].values()))
    require(len(o['obligations'])==16 and all(v['status']=='OPEN_UNVERIFIED' for v in o['obligations']))
    req=sum(len(v['requirements']) for v in g['gates'].values()); require(req==40)
    return {'checkpoint':'M0.250','classification':'UNSIGNED_CONDITIONAL_PRODUCER_EVIDENCE','regions':[check_region(load(f)) for f in ('result-T16.json','shifted-T18.json')],'jensen_pass':sum(v['conditional_all_roots_real_simple'] for v in r['jensen']),'hankel_pass':sum(v['positive_definite_conditional'] for v in r['hankel']),'overlap_pass':sum(v['overlap'] for v in z['overlap_checks']),'requirements':req,'obligations':16,'approved_gates':0,'certified_artifacts':0,'production_authorized':False,'universal_hecke23_grh':'OPEN','universal_hecke_grh':'OPEN','signed_independent_decision':None}
if __name__=='__main__':print(json.dumps(audit(),indent=2))
