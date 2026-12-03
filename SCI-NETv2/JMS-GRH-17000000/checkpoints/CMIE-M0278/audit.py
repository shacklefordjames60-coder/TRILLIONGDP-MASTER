from pathlib import Path
from fractions import Fraction as Q
import hashlib,json
from recordcheck import check
from analytic import run
from verify import verify
from measure import construct
from hausdorff import check as hausdorff_check

def load(n):return json.loads(Path(n).read_text())
def audit():
    pins={line.split()[1].removeprefix('./'):line.split()[0] for line in Path('parent-SHA256SUMS.txt').read_text().splitlines()}
    for old,new in [('checkpoint.json','parent-checkpoint.json'),('contour-T18.json','contour-T18.json'),('parent-reconciliation.json','parent-reconciliation.json'),('gate-contracts.json','gate-contracts.json'),('proof-obligations.json','proof-obligations.json')]:
        if hashlib.sha256(Path(new).read_bytes()).hexdigest()!=pins[old]:raise ValueError('parent hash mismatch')
    c=load('contour-T18.json');rec=load('parent-reconciliation.json');replay=check(c)
    if replay!=load('contour-replay.json') or not replay['conditional_complete'] or c['height']!=18 or replay['winding']!=9:raise ValueError('contour scope')
    for b,p in zip(c['brackets'],rec['refined_brackets'],strict=True):
        if [Q(x['t']) for x in b]!=[Q(p['a']),Q(p['b'])]:raise ValueError('bracket correspondence')
    if run()!=load('analytic-results.json'):raise ValueError('analytic mismatch')
    s=load('spectral-input.json');v=verify(s);m=construct(s);h=hausdorff_check(s)
    if v!=load('spectral-replay.json') or m!=load('measure-results.json') or h!=load('hausdorff-results.json'):raise ValueError('spectral mismatch')
    g=load('gate-contracts.json');o=load('proof-obligations.json')
    if len(g['gates'])!=8 or g['open_gates']!=0 or g['certified_artifacts']!=0 or g['production_target']!=17000000 or o['authorized'] or any(x['status']!='OPEN_UNVERIFIED' for x in o['obligations']):raise ValueError('authorization discrepancy')
    return {'parent_pins_matched':5,'parent_geometry':replay,'matrices_passed':v['passes'],'hausdorff_passed':h['positive'],'measure_weights':m['positive_weight_intervals'],'requirements':sum(len(x['requirements']) for x in g['gates'].values()),'obligations':len(o['obligations']),'approved_gates':0,'certified_artifacts':0,'universal':'OPEN','production_authorized':False}
if __name__=='__main__':print(json.dumps(audit(),indent=2))
