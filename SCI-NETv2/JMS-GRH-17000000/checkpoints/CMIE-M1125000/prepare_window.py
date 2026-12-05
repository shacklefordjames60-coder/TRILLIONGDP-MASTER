import json,hashlib
from pathlib import Path
from quartic_bridge import cmp
ROOT=Path(__file__).resolve().parent
P=ROOT.parent/'CMIE-M110259'
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def valid(row):return len(row)==2 and cmp(*row)<=0
def overlaps(a,b):return cmp(a[0],b[1])<=0 and cmp(b[0],a[1])<=0
def main():
    parent_hashes=json.loads((P/'parent-grid-hashes.json').read_text())
    assert {f'grid{g}.json':digest(P/f'grid{g}.json') for g in (512,640)}==parent_hashes
    old=[json.loads((P/f'grid{g}.json').read_text()) for g in (512,640)]
    new=[json.loads((ROOT/f'window{g}.json').read_text()) for g in (640,768)]
    start,end=65530,80000
    for g,a in zip((640,768),new):
        assert a['grid']==g and a['start_moment']==start and a['max_moment']==end and len(a['moments'])==end-start+1
        assert all(valid(r) for r in a['moments'])
    assert all(overlaps(a,b) for a,b in zip(new[0]['moments'],new[1]['moments']))
    for a in old:
        assert a['max_moment']==65542 and len(a['moments'])==65543
        for b in new:assert all(overlaps(x,y) for x,y in zip(a['moments'][start:],b['moments']))
    for g,a,b in zip((640,768),old,new):
        with (ROOT/f'combined{g}.txt').open('w') as f:
            f.write(f'{end+1}\n');f.writelines(' '.join(str(x) for p in r for x in p)+'\n' for r in a['moments'][:start]);f.writelines(' '.join(str(x) for p in r for x in p)+'\n' for r in b['moments'])
    out={'start':start,'end':end,'new_window_size':end-start+1,'cross_grid_overlap':end-start+1,'parent_overlap_each_pair':65543-start,'parent_hashes':parent_hashes,'new_grid_sha256':{f'window{g}.json':digest(ROOT/f'window{g}.json') for g in (640,768)},'max_relative_width_approx':[a['max_relative_width_approx'] for a in new]}
    (ROOT/'moment-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
