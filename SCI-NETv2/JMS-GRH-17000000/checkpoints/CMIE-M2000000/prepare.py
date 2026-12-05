import json,hashlib
from pathlib import Path
from quartic_bridge import cmp
ROOT=Path(__file__).resolve().parent
P=ROOT.parent/'CMIE-M1125000'
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def overlaps(a,b):return cmp(a[0],b[1])<=0 and cmp(b[0],a[1])<=0
A,B=[json.loads((ROOT/f'window{g}.json').read_text()) for g in (1024,1280)]
start,end=79980,140000
for g,a in zip((1024,1280),(A,B)):
    assert (a['grid'],a['start_moment'],a['max_moment'],len(a['moments']))==(g,start,end,end-start+1)
    assert all(cmp(*r)<=0 for r in a['moments'])
    with (ROOT/f'grid{g}.txt').open('w') as f:
        f.write(str(len(a['moments']))+'\n');f.writelines(' '.join(str(v) for p in r for v in p)+'\n' for r in a['moments'])
assert all(overlaps(a,b) for a,b in zip(A['moments'],B['moments']))
for g in (640,768):
    p=P/f'window{g}.json'; old=json.loads(p.read_text()); assert digest(p)==json.loads((P/'moment-audit.json').read_text())['new_grid_sha256'][p.name]
    for a in (A,B):assert all(overlaps(x,y) for x,y in zip(old['moments'][start-old['start_moment']:],a['moments'][:21]))
out={'start':start,'end':end,'cross_grid_overlap':end-start+1,'parent_overlap_each_pair':21,'widths':[a['max_relative_width_approx'] for a in (A,B)],'pruned':[{k:a[k] for k in ('pruned_real','pruned_boundary')} for a in (A,B)],'hashes':{f'window{g}.json':digest(ROOT/f'window{g}.json') for g in (1024,1280)}}
(ROOT/'moment-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
