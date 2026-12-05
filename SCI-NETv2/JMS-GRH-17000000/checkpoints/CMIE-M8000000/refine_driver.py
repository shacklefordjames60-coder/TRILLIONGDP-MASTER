"""Refine a complete moment window with the 1792/2048 pair; reuse the valid 1792 grid."""
import json,sys,shutil
from pathlib import Path
import batch_driver as B
ROOT=B.ROOT
B.GRIDS=(1792,2048)
def run(name,boundary,end):
    src=ROOT/name; p=ROOT/(name+'-fine');p.mkdir(exist_ok=True)
    for d in range(2,17):shutil.copyfile(ROOT/f'points{d}.txt',p/f'points{d}.txt')
    shutil.copyfile(src/'window1792.json',p/'window1792.json')
    B.execute([([sys.executable,str(ROOT/'bridge_window.py'),'2048',str(end),str(boundary-20)],'window2048.tmp','grid2048.log')],p)
    (p/'window2048.tmp').rename(p/'window2048.json')
    print(name,'refined moments',B.prepare(p,boundary,end),flush=True)
    for replay in (False,True):
        log='replay' if replay else 'part'
        B.execute([([str(ROOT/'multi'),'grid1792.txt','grid2048.txt',str(boundary-20),str(l),str(h),str(boundary),'16',('@' if replay else '')+f'part{i}'],f'{log}{i}.log',f'{log}{i}.err') for i,(l,h) in enumerate(B.scope(boundary,end))],p)
        if replay:
            for i in range(4):assert (p/f'part{i}.log').read_bytes()==(p/f'replay{i}.log').read_bytes()
    n=sum(int(line.split()[3]) for i in range(4) for line in (p/f'replay{i}.log').read_text().splitlines());f=sum(int(line.split()[4]) for i in range(4) for line in (p/f'replay{i}.log').read_text().splitlines());assert n+f==15*(end-boundary)
    (p/'status.json').write_text(json.dumps({'boundary':boundary,'end':end,'pass':n,'inconclusive':f,'full_replay':True},indent=2)+'\n')
    print(name,'COMPLETE',n,f,flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
