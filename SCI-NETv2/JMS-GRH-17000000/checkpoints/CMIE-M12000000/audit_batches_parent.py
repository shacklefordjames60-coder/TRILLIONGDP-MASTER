"""Recount distinct configurations and cross-grid overlap; sample exact rational signs."""
import json, random, hashlib
from pathlib import Path
from audit import check,count_file
from batch_driver import scope, digest, GRIDS
from quartic_bridge import cmp
ROOT=Path(__file__).resolve().parent
P=ROOT.parent

def historical():
    total=0; failed=0
    a=P/'CMIE-M1000000'; sm=json.loads((a/'summary.json').read_text())
    for r in sm['counts']:
        d=r['degree'];g,f=count_file(a/f'direct{d}.txt',0,65542-d,d);assert (g,f)==(r['passed_both'],r['inconclusive']);total+=g;failed+=f
    assert total==1015518 and failed==98543
    a=P/'CMIE-M1125000';sm=json.loads((a/'summary.json').read_text())
    for r in sm['degree_counts']:
        d=r['degree'];l,h=r['start'],r['end'];assert (l,h)==(65543-d,80000-d)
        g,f=count_file(a/f'extension{d}.txt',l,h,d);assert (g,f)==(r['passed_both'],r['inconclusive']);total+=g;failed+=f
    assert total==1131182
    windows=[('CMIE-M2000000',80000,140000,2031182),('CMIE-M3000000',140000,205000,3006182),('CMIE-M4100000',205000,278000,4101182),('CMIE-M4250000',278000,287922,4250012)]
    for name,boundary,end,expected in windows:
        a=P/name;sm=json.loads((a/'summary.json').read_text())
        for r in sm['degree_counts']:
            d=r['degree'];next_n=boundary+1-d;g=f=0
            assert (r['start'],r['end'])==(next_n,end-d)
            for i in range(4):
                l,h,x,y=list(map(int,(a/f'replay{i}.log').read_text().splitlines()[d-2].split()))[1:]
                assert (a/f'replay{i}.log').read_bytes()==(a/f'part{i}.log').read_bytes()
                assert l==next_n and h>=l
                xx,yy=count_file(a/f'part{i}-d{d}.txt',l,h,d);assert (xx,yy)==(x,y);g+=x;f+=y;next_n=h+1
            assert next_n==end-d+1 and (g,f)==(r['passed_both'],r['inconclusive']);total+=g;failed+=f
        assert total==expected==sm['cumulative_direct_count']
    return total,failed

def read_windows(p,grids):
    s=json.loads((p/'moment-audit.json').read_text());ans=[]
    for g in grids:
        q=p/f'window{g}.json';assert digest(q)==s['hashes'][q.name];ans.append(json.loads(q.read_text()))
    return ans

def overlap(a,b):return cmp(a[0],b[1])<=0 and cmp(b[0],a[1])<=0

def audit_batch(p,boundary,end,parent,rng):
    A,B=read_windows(p,GRIDS);start=boundary-20
    for a in (A,B):
        assert (a['start_moment'],a['max_moment'],len(a['moments']))==(start,end,end-start+1)
        assert all(cmp(*r)<=0 for r in a['moments'])
        for old in parent:
            assert old['max_moment']==boundary
            assert all(overlap(x,y) for x,y in zip(old['moments'][-21:],a['moments'][:21]))
    assert all(overlap(a,b) for a,b in zip(A['moments'],B['moments']))
    counts=[];samples=0
    for d in range(2,17):
        start_d,end_d=boundary+1-d,end-d;next_n=start_d;good=bad=0
        for i,(l,h) in enumerate(scope(boundary,end)):
            first,last=max(l,start_d),min(h,end_d);assert first==next_n
            a=p/f'part{i}.log';b=p/f'replay{i}.log';assert a.read_bytes()==b.read_bytes()
            rec=list(map(int,b.read_text().splitlines()[d-2].split()));assert rec[:3]==[d,first,last]
            rows=[];fail=total=0
            for n,line in enumerate((p/f'part{i}-d{d}.txt').open(),first):
                f=line.split();assert int(f[0])==n
                if f[1:]==['FAIL']:fail+=1
                else:
                    w=list(map(int,f[1:]));assert len(w)==d+1 and w[-1]<=2**32 and all(x<y for x,y in zip(w,w[1:]));rows.append((n,w))
                total+=1
            assert total==last-first+1 and rec[3:]==[len(rows),fail]
            if rows:
                for j in sorted({0,len(rows)//2,len(rows)-1,*rng.sample(range(len(rows)),min(3,len(rows)))}):
                    n,w=rows[j];assert check(A,n,d,w) and check(B,n,d,w),(p.name,d,n);samples+=2
            next_n=last+1;good+=len(rows);bad+=fail
        assert next_n==end_d+1 and good+bad==end-boundary
        counts.append({'degree':d,'start':start_d,'end':end_d,'passed_both':good,'inconclusive':bad})
    result={'batch':p.name,'boundary':boundary,'end':end,'moment_intervals_per_grid':end-boundary+21,'cross_grid_overlap':end-boundary+21,'parent_overlap_each_pair':21,'passed':sum(r['passed_both'] for r in counts),'inconclusive':sum(r['inconclusive'] for r in counts),'fraction_sample_evaluations':samples,'full_replay':True,'degree_counts':counts}
    return result,[A,B]

def main():
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    total,failed=historical();parent_count=total;historical_failed=failed
    parent=read_windows(P/'CMIE-M4250000',(1024,1280));rng=random.Random(6000000);batches=[]
    for p,boundary,end in [(ROOT,287922,307922),(ROOT/'batch01',307922,356255),(ROOT/'batch02',356255,404588)][:n]:
        result,parent=audit_batch(p,boundary,end,parent,rng);batches.append(result);total+=result['passed'];failed+=result['inconclusive'];print(result['batch'],result['passed'],result['fraction_sample_evaluations'],flush=True)
    result={'parent_direct_count':parent_count,'new_direct_count':total-parent_count,'cumulative_direct_count':total,'target':6000000,'target_delta':total-6000000,'historical_inconclusive':historical_failed,'new_inconclusive':failed-historical_failed,'new_full_replay':True,'fresh_integration':True,'independent_certification':False,'batches':batches}
    (ROOT/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='batches'},indent=2))
if __name__=='__main__':main()
