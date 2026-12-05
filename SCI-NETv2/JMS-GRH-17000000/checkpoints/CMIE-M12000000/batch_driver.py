"""Run a restartable moment-window sweep, then replay every saved witness."""
import json,subprocess,sys,shutil,hashlib
from pathlib import Path
from quartic_bridge import cmp
ROOT=Path(__file__).resolve().parent
GRIDS=(3072,3584)
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def scope(boundary,end):
    first,last=boundary-15,end-2; length=last-first+1
    return [(first+length*i//4,first+length*(i+1)//4-1) for i in range(4)]
def execute(commands,cwd):
    jobs=[]
    for cmd,out,err in commands:
        a=(cwd/out).open('wb'); b=(cwd/err).open('wb');p=subprocess.Popen(cmd,cwd=cwd,stdout=a,stderr=b);jobs.append((p,a,b))
    results=[]
    for p,a,b in jobs:results.append(p.wait());a.close();b.close()
    if any(results):raise RuntimeError(f'process errors {results}')
def prepare(p,boundary,end):
    start=boundary-20; A=[]
    for g in GRIDS:
        x=json.loads((p/f'window{g}.json').read_text()); assert (x['grid'],x['start_moment'],x['max_moment'],len(x['moments']))==(g,start,end,end-start+1)
        assert all(cmp(*r)<=0 for r in x['moments']);A.append(x)
        with (p/f'grid{g}.txt').open('w') as f:
            f.write(str(len(x['moments']))+'\n');f.writelines(' '.join(str(v) for q in r for v in q)+'\n' for r in x['moments'])
    assert all(cmp(a[0],b[1])<=0 and cmp(b[0],a[1])<=0 for a,b in zip(A[0]['moments'],A[1]['moments']))
    out={'start':start,'end':end,'cross_grid_overlap':end-start+1,'widths':[a['max_relative_width_approx'] for a in A],'pruned':[{k:a[k] for k in ('pruned_real','pruned_boundary')} for a in A],'hashes':{f'window{g}.json':digest(p/f'window{g}.json') for g in GRIDS}}
    (p/'moment-audit.json').write_text(json.dumps(out,indent=2)+'\n')
    return out
def run(name,boundary,end):
    p=ROOT/name;p.mkdir(exist_ok=True)
    for d in range(2,17):shutil.copyfile(ROOT/f'points{d}.txt',p/f'points{d}.txt')
    execute([([sys.executable,str(ROOT/'bridge_window.py'),str(g),str(end),str(boundary-20)],f'window{g}.tmp',f'grid{g}.log') for g in GRIDS],p)
    for g in GRIDS:(p/f'window{g}.tmp').rename(p/f'window{g}.json')
    print(name,'moments',prepare(p,boundary,end),flush=True)
    for replay in (False,True):
        log='replay' if replay else 'part'
        execute([([str(ROOT/'multi'),f'grid{GRIDS[0]}.txt',f'grid{GRIDS[1]}.txt',str(boundary-20),str(l),str(h),str(boundary),'16',('@' if replay else '')+f'part{i}'],f'{log}{i}.log',f'{log}{i}.err') for i,(l,h) in enumerate(scope(boundary,end))],p)
        if replay:
            for i in range(4):assert (p/f'part{i}.log').read_bytes()==(p/f'replay{i}.log').read_bytes()
    n=sum(int(line.split()[3]) for i in range(4) for line in (p/f'replay{i}.log').read_text().splitlines());f=sum(int(line.split()[4]) for i in range(4) for line in (p/f'replay{i}.log').read_text().splitlines());assert n+f==15*(end-boundary)
    (p/'status.json').write_text(json.dumps({'boundary':boundary,'end':end,'pass':n,'inconclusive':f,'full_replay':True},indent=2)+'\n')
    print(name,'COMPLETE',n,f,flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
