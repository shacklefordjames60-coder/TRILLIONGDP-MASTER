#!/usr/bin/env python3
"""CMIE-01 M0.226 | James Marcelle Shackelford / TrillionGDP (project originator).
Read-only packet validator. No theorem checking or release authorization.
"""
import argparse, hashlib, json, re
from pathlib import Path

PINS = {'gate-contracts.json':'568002efdad2334f16795a02240729807a77eca6dfea3c498e1cad170039638a','proof-obligations.json':'fe30802572040d040e90a8bfa0e703e65de1736899406c3dfe7b7bc049519da4'}
UPSTREAM='72fead102f663d5c7a407964a13dc0cf9d977207'
EXPORT='ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b'
LOGS=('con-ron-verified.log','con-leche-verified.log','con-ron-bounded.log')
REQUIRED=('REPRODUCE.md','REVIEW_REQUEST.md','source-and-export-digests.txt','project-structural-audit.json','compact-solution.check.log',*LOGS,*PINS)

def digest(b): return hashlib.sha256(b).hexdigest()

def pairs(items):
    d={}
    for k,v in items:
        if k in d: raise ValueError('duplicate JSON key')
        d[k]=v
    return d

def reject_constant(s): raise ValueError('nonfinite JSON constant')

def load_json(b): return json.loads(b.decode('utf-8'),object_pairs_hook=pairs,parse_constant=reject_constant)

def graph_check(graph):
    seen=set(); active=set()
    def visit(k):
        if k in active: raise ValueError('dependency cycle')
        if k in seen: return
        if k not in graph: raise ValueError('unknown dependency: '+k)
        active.add(k)
        for p in graph[k]: visit(p)
        active.remove(k); seen.add(k)
    for k in graph: visit(k)

def classify_log(s):
    reasons=[]
    for pattern,label in [(r'memory allocation.*failed','MEMORY_FAILURE'),(r'failed to create thread','THREAD_FAILURE'),(r'stopped at time limit|timed out','TIME_LIMIT'),(r'\bAborted\b','ABORTED'),(r'exit=-?\d+','EXIT_REPORTED')]:
        if re.search(pattern,s,re.I): reasons.append(label)
    progress=[(int(a),int(b)) for a,b in re.findall(r'\bcheck (\d+)/(\d+)',s)]
    if any(b<=0 or a>b for a,b in progress): raise ValueError('invalid progress')
    # A plain transcript is not an authenticated execution receipt, even if it says PASS.
    return {'classification':'NO_VERIFIED_LOCAL_VERDICT','observed_indicators':reasons,'last_checkpoint':list(progress[-1]) if progress else None}

def audit(folder):
    folder=Path(folder); data={}; errors=[]
    for name in REQUIRED:
        try: data[name]=(folder/name).read_bytes()
        except OSError: errors.append('missing/unreadable: '+name)
    hashes={k:digest(v) for k,v in sorted(data.items())}
    for k,v in PINS.items():
        if hashes.get(k)!=v: errors.append('pinned digest mismatch: '+k)
    out={'project':'CMIE-01','milestone':'M0.226','packet_status':'REJECTED','authorization':False,'approved_gates':0,'certified_artifacts':0,'local_proof_replay':'NOT_PERFORMED','hashes':hashes,'errors':errors}
    if errors: return out
    try:
        g=load_json(data['gate-contracts.json']); p=load_json(data['proof-obligations.json']); a=load_json(data['project-structural-audit.json'])
        gates=g['gates']; obs=p['obligations']; ids=[x['obligation_id'] for x in obs]
        if set(gates)!={f'G{i}' for i in range(8)} or set(ids)!={f'P{i:02}' for i in range(16)} or len(ids)!=16: raise ValueError('gate/obligation inventory mismatch')
        graph_check({k:v['predecessors'] for k,v in gates.items()}); graph_check({x['obligation_id']:x['requires'] for x in obs})
        req=[r for gate in gates.values() for r in gate['requirements']]
        if len(req)!=40 or len({r['id'] for r in req})!=40: raise ValueError('requirement count/identity mismatch')
        if any(x['gate'] not in gates or x['status']!='OPEN_UNVERIFIED' for x in obs): raise ValueError('obligation status mismatch')
        if any(x['status']!='CLOSED_PENDING_INDEPENDENT_EVIDENCE' or x['local_decision'] is not None for x in gates.values()): raise ValueError('gate status mismatch')
        if any(r['status']!='NOT_VERIFIED_IN_THIS_RELEASE' for r in req): raise ValueError('requirement status mismatch')
        expected={'gates':8,'requirements':40,'obligations':16,'approved_gates':0,'certified_artifacts':0,'authorization':'DISABLED','structural_status':'PASS','math_regression':'NOT_RUN','lean_build':'NOT_RUN','issues':[]}
        if any(type(a.get(k)) is not type(v) or a[k]!=v for k,v in expected.items()): raise ValueError('structural audit inconsistent')
        if p['authorized'] is not False or g['open_gates']!=0 or g['certified_artifacts']!=0: raise ValueError('authorization inconsistent')
        if data['compact-solution.check.log'].decode().splitlines()!=[EXPORT+' compact-solution.ndjson','5172274528 compact-solution.ndjson']: raise ValueError('export metadata mismatch')
        manifest=data['source-and-export-digests.txt'].decode().splitlines()
        for k,v in PINS.items():
            if [line for line in manifest if line.endswith('  '+k)]!=[v+'  '+k]: raise ValueError('manifest mismatch: '+k)
        if f'Upstream: {UPSTREAM}' not in manifest: raise ValueError('upstream pin mismatch')
        out['logs']={k:classify_log(data[k].decode('utf-8')) for k in LOGS}
        out.update(packet_status='PINNED_CONTRACTS_AND_PACKET_CONSISTENCY_PASS',requirements=40,open_obligations=16,export_metadata='MATCH_REFERENCE_PIN_BINARY_ABSENT',external_evidence='REPORTED_MACHINE_VERIFICATION_NOT_LOCAL_ACCEPTANCE')
    except (ValueError,KeyError,TypeError,UnicodeError) as e: errors.append(str(e))
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('packet',type=Path); args=parser.parse_args(); result=audit(args.packet); print(json.dumps(result,indent=2,sort_keys=True)); raise SystemExit(1 if result['errors'] else 0)
