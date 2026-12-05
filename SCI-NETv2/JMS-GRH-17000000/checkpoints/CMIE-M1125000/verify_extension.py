"""Audit disjoint scope, complete replay logs, and exact Fraction witness samples."""
import hashlib,json,random,subprocess
from pathlib import Path
from fractions import Fraction as Q
from math import comb,prod
ROOT=Path(__file__).resolve().parent
P=ROOT.parent/'CMIE-M1000000'
T=2**32

def check(data,n,d,w):
    J=data['moments']; offset=data['start_moment']; j=n-offset
    u,e=J[j][0];v,f=J[j+1][0]
    def bound(k,hi):
        m,g=J[j+k][int(hi)];a,b=J[j][int(not hi)]
        x=Q(comb(d,k)*m*(u*(2*n+1))**k,a*v**k*prod(2*(n+i)+1 for i in range(k)))
        E=g-b+k*(e-f)
        return x*2**E if E>=0 else x/2**(-E)
    c=[(Q(1),Q(1))]+[(bound(k,False),bound(k,True)) for k in range(1,d+1)]
    if len(w)!=d+1 or w[-1]>T or any(x>=y for x,y in zip(w,w[1:])) or c[-1][0]<=0:return False
    for i,x in enumerate(w):
        z=Q(x,T)-1;lo=hi=Q(0)
        for l,h in reversed(c):lo,hi=hi*z+l,lo*z+h
        if not (lo>0 if (d-i)%2==0 else hi<0):return False
    return True

def main():
    a,b=[json.loads((ROOT/f'window{g}.json').read_text()) for g in (640,768)]
    parent=json.loads((P/'summary.json').read_text())
    # Recount parent records, not historical aggregate checkpoint claims.
    old=0
    for row in parent['counts']:
        d=row['degree'];p=f'direct{d}.txt';count=fail=0
        for n,line in enumerate((P/p).open()):
            fields=line.split();assert int(fields[0])==n
            if fields[1:]==['FAIL']:fail+=1
            else:count+=1
        assert count==row['passed_both'] and fail==row['inconclusive'] and count+fail==65543-d
        old+=count
    assert old==parent['passed_both']==1015518
    rows=[];samples=0;rng=random.Random(1125000)
    for d in range(2,10):
        start,end=65543-d,80000-d;witnesses=[];failed=0
        for n,line in enumerate((ROOT/f'extension{d}.txt').open(),start):
            fields=line.split();assert int(fields[0])==n
            if fields[1:]==['FAIL']:failed+=1;continue
            w=list(map(int,fields[1:]));assert len(w)==d+1 and w[-1]<=T and all(x<y for x,y in zip(w,w[1:]));witnesses.append((n,w))
        count=len(witnesses);assert count+failed==end-start+1
        expected=[d,start,end,count,failed];assert list(map(int,(ROOT/f'replay{d}.log').read_text().split()))==expected
        for i in sorted({0,count//2,count-1,*rng.sample(range(count),10)}):
            n,w=witnesses[i];assert check(a,n,d,w) and check(b,n,d,w),(d,n);samples+=2
        rows.append({'degree':d,'start':start,'end':end,'passed_both':count,'inconclusive':failed})
    new=sum(r['passed_both'] for r in rows)
    out={'parent_direct_count':old,'new_direct_count':new,'cumulative_direct_count':old+new,'target':1125000,'target_excess':old+new-1125000,'new_inconclusive':sum(r['inconclusive'] for r in rows),'new_full_replay':True,'new_fraction_samples':samples,'fresh_integration':True,'independent_certification':False,'degree_counts':rows,'moment_audit':json.loads((ROOT/'moment-audit.json').read_text())}
    (ROOT/'summary.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
