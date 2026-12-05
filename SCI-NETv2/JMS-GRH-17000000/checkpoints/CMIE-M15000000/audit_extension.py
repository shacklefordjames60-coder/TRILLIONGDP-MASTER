"""Reconcile only fully replayed, contiguous new windows with the audited parent register."""
import json, random, hashlib
from pathlib import Path
import audit_batches_parent as A
from audit_batches_parent import read_windows, audit_batch, GRIDS
ROOT=Path(__file__).resolve().parent
P=ROOT.parent
SCOPE=[('batch01',804589,824589),('batch02',824589,884589),('batch03',884589,944589),('batch04',944589,1004588)]
def main():
    prev=json.loads((ROOT/'parent-register.json').read_text())
    parent=read_windows(P/'CMIE-M12000000'/'batch04',(3072,3584))
    assert prev['totals']['passing_distinct']==12000017
    assert prev['moment_coverage']['max_index']==804589
    assert sum(v['passed'] for v in prev['per_degree'].values())==12000017
    assert sum(v['inconclusive'] for v in prev['per_degree'].values())==98543
    assert sum(v['passing'] for v in prev['batches'])==12000017
    assert sum(v['inconclusive'] for v in prev['batches'])==98543
    total=12000017; bad=0; end=804589; batches=[]; rng=random.Random(15000000)
    for name,l,h in SCOPE:
        p=ROOT/name
        if not (p/'status.json').is_file():break
        status=json.loads((p/'status.json').read_text())
        assert (status['boundary'],status['end'],status['full_replay'])==(l,h,True)
        assert l==end
        A.GRIDS=(3584,4096)
        result,parent=audit_batch(p,l,h,parent,rng)
        assert (result['passed'],result['inconclusive'])==(status['pass'],status['inconclusive'])
        total+=result['passed'];bad+=result['inconclusive'];end=h
        result['cumulative_passing']=total;batches.append(result)
        print(name,result['passed'],result['inconclusive'],result['fraction_sample_evaluations'],flush=True)
    summary={'checkpoint':'M15000000','parent_direct_count':12000017,'new_direct_count':total-12000017,'cumulative_direct_count':total,'target':15000000,'target_delta':total-15000000,'historical_inconclusive':98543,'new_inconclusive':bad,'moment_boundary':end,'completed_batches':len(batches),'fresh_integration':bool(batches),'new_full_replay':bool(batches),'independent_certification':False,'batches':batches}
    (ROOT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='batches'},indent=2),flush=True)
if __name__=='__main__':main()
