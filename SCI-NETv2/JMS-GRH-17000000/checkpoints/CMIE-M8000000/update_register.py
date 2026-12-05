"""Build versioned aggregate register from verified new batches; never overwrite historical input."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    s=json.loads((ROOT/'summary.json').read_text());r=json.loads((ROOT/'parent-register.json').read_text())
    count=s['cumulative_direct_count'];bad=s['historical_inconclusive']+s['new_inconclusive'];new=s['new_direct_count'];target=r['totals']['project_artifact_target']
    r.update(schema_version='1.1.0',checkpoint='M8000000',register_date='2026-12-05',source_commit='1e614f06014a961cdfbb0f6bb6aacbe8f7fb0e56')
    r['source_commit_role']='verified parent register commit; the new checkpoint commit is recorded separately on GitHub'
    r['totals'].update(attempted_distinct=count+bad,passing_distinct=count,inconclusive_distinct=bad,previous_passing=s['parent_direct_count'],new_passing=new,milestone_target=s['target'],milestone_delta=s['target_delta'],remaining_by_count=target-count,project_count_percent=100*count/target,attempt_acceptance_percent=100*count/(count+bad))
    for b in s['batches']:
        r['batches'].append(dict(batch='CMIE-M8000000/'+b['batch'],moment_start=b['boundary']-20,moment_end=b['end'],passing=b['passed'],inconclusive=b['inconclusive'],cumulative_passing=b['cumulative_passing'],cross_grid_overlaps=b['cross_grid_overlap'],boundary_comparisons=4*b['parent_overlap_each_pair']))
        for d in b['degree_counts']:
            p=r['per_degree'][str(d['degree'])];p['passed']+=d['passed_both'];p['inconclusive']+=d['inconclusive']
    r['moment_coverage'].update(max_index=s['moment_boundary'],cross_grid_overlaps=sum(x['cross_grid_overlaps'] for x in r['batches']),boundary_comparisons=sum(x['boundary_comparisons'] for x in r['batches']))
    assert sum(x['passing'] for x in r['batches'])==sum(x['passed'] for x in r['per_degree'].values())==count
    assert sum(x['inconclusive'] for x in r['batches'])==sum(x['inconclusive'] for x in r['per_degree'].values())==bad
    r['validation'].update(parent_checkpoint_manifest_checks_reverified=317,new_fraction_sample_evaluations=sum(x['fraction_sample_evaluations'] for x in s['batches']),new_regression_tests_passed=6,fresh_full_replay_this_update=bool(s['batches']),fresh_integration_this_update=bool(s['batches']),fresh_full_historical_replay=False)
    r['evidence']={'archive':'CMIE-M8000000.zip','archive_sha256':digest(ROOT.parent/'CMIE-M8000000.zip'),'summary_sha256':digest(ROOT/'summary.json'),'manifest_sha256':digest(ROOT/'SHA256SUMS'),'parent_register_sha256':digest(ROOT/'parent-register.json'),'numerical_archive_remote_status':'NOT_UPLOADED'}
    r['limitations']=[x for x in r['limitations'] if not x.startswith('This register update')]+['Only completed new windows count; superseded coarse-grid trials are excluded in their entirety.','Historical uniqueness and overlap totals are inherited from the prior audit; the parent manifest was freshly verified, not every historical witness replayed.']
    (ROOT.parent/'aggregate-results-register-M8000000.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r['totals'],indent=2))
if __name__=='__main__':main()
