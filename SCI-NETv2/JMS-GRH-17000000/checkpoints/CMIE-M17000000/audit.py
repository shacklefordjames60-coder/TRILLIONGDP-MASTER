"""Audit disjoint coverage and replay logs, plus independent Fraction signs."""
import json,hashlib,random
from pathlib import Path
from fractions import Fraction as Q
from math import comb,prod
ROOT=Path(__file__).resolve().parent
T=2**32

def check(data,n,d,w):
    J=data['moments'];j=n-data['start_moment'];u,e=J[j][0];v,f=J[j+1][0]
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

def count_file(path,start,end,d):
    good=bad=total=0
    for n,line in enumerate(path.open(),start):
        fields=line.split();assert int(fields[0])==n
        if fields[1:]==['FAIL']:bad+=1
        else:
            assert len(fields)==d+2
            good+=1
        total+=1
    assert total==end-start+1
    return good,bad

def main():
    P=ROOT.parent/'CMIE-M1000000';Qp=ROOT.parent/'CMIE-M1125000'
    parent=json.loads((P/'summary.json').read_text());old=0
    for r in parent['counts']:
        d=r['degree'];g,f=count_file(P/f'direct{d}.txt',0,65542-d,d)
        assert (g,f)==(r['passed_both'],r['inconclusive']);old+=g
    assert old==1015518
    ext=json.loads((Qp/'summary.json').read_text());newold=0
    for r in ext['degree_counts']:
        d=r['degree'];start,end=r['start'],r['end'];assert (start,end)==(65543-d,80000-d)
        g,f=count_file(Qp/f'extension{d}.txt',start,end,d);assert (g,f)==(r['passed_both'],r['inconclusive']);newold+=g
    assert newold==115664 and old+newold==ext['cumulative_direct_count']==1131182
    # Recount the third direct sweep, not just its reported aggregate.
    P2=ROOT.parent/'CMIE-M2000000'
    third=json.loads((P2/'summary.json').read_text());oldthird=0
    for r in third['degree_counts']:
        d=r['degree'];start,end=80001-d,140000-d;assert (start,end)==(r['start'],r['end'])
        good=bad=0;next_n=start
        for i,(l,h) in enumerate([(79985,94999),(95000,109999),(110000,124999),(125000,139998)]):
            first,last=max(l,start),min(h,end);assert first==next_n
            g,f=count_file(P2/f'part{i}-d{d}.txt',first,last,d)
            log=[list(map(int,v.split())) for v in (P2/f'replay{i}.log').read_text().splitlines()]
            assert log[d-2]==[d,first,last,g,f]
            assert (P2/f'part{i}.log').read_bytes()==(P2/f'replay{i}.log').read_bytes()
            good+=g;bad+=f;next_n=last+1
        assert next_n==end+1 and (good,bad)==(r['passed_both'],r['inconclusive'])
        oldthird+=good
    assert oldthird==900000 and old+newold+oldthird==third['cumulative_direct_count']==2031182
    P3=ROOT.parent/'CMIE-M3000000'
    fourth=json.loads((P3/'summary.json').read_text());oldfourth=0
    for r in fourth['degree_counts']:
        d=r['degree'];start,end=140001-d,205000-d;assert (start,end)==(r['start'],r['end'])
        good=bad=0;next_n=start
        for i,(l,h) in enumerate([(139985,156249),(156250,172499),(172500,188749),(188750,204998)]):
            first,last=max(l,start),min(h,end);assert first==next_n
            g,f=count_file(P3/f'part{i}-d{d}.txt',first,last,d)
            log=[list(map(int,v.split())) for v in (P3/f'replay{i}.log').read_text().splitlines()]
            assert log[d-2]==[d,first,last,g,f]
            assert (P3/f'part{i}.log').read_bytes()==(P3/f'replay{i}.log').read_bytes()
            good+=g;bad+=f;next_n=last+1
        assert next_n==end+1 and (good,bad)==(r['passed_both'],r['inconclusive'])
        oldfourth+=good
    assert oldfourth==975000 and old+newold+oldthird+oldfourth==fourth['cumulative_direct_count']==3006182
    P4=ROOT.parent/'CMIE-M4100000'
    fifth=json.loads((P4/'summary.json').read_text());oldfifth=0
    for r in fifth['degree_counts']:
        d=r['degree'];start,end=205001-d,278000-d;assert (start,end)==(r['start'],r['end'])
        good=bad=0;next_n=start
        for i,(l,h) in enumerate([(204985,223249),(223250,241499),(241500,259749),(259750,277998)]):
            first,last=max(l,start),min(h,end);assert first==next_n
            g,f=count_file(P4/f'part{i}-d{d}.txt',first,last,d)
            log=[list(map(int,v.split())) for v in (P4/f'replay{i}.log').read_text().splitlines()]
            assert log[d-2]==[d,first,last,g,f]
            assert (P4/f'part{i}.log').read_bytes()==(P4/f'replay{i}.log').read_bytes()
            good+=g;bad+=f;next_n=last+1
        assert next_n==end+1 and (good,bad)==(r['passed_both'],r['inconclusive'])
        oldfifth+=good
    assert oldfifth==1095000 and old+newold+oldthird+oldfourth+oldfifth==fifth['cumulative_direct_count']==4101182
    A,B=[json.loads((ROOT/f'window{g}.json').read_text()) for g in (1024,1280)]
    counts=[];samples=0;rng=random.Random(4250000)
    for d in range(2,17):
        start,end=278001-d,287922-d;next_n=start;good=bad=0
        for i,(l,r) in enumerate([(277985,280479),(280480,282959),(282960,285439),(285440,287920)]):
            first,last=max(l,start),min(r,end);assert first==next_n
            log=[list(map(int,v.split())) for v in (ROOT/f'replay{i}.log').read_text().splitlines()];rec=log[d-2];assert rec[:3]==[d,first,last]
            assert (ROOT/f'part{i}.log').read_bytes()==(ROOT/f'replay{i}.log').read_bytes()
            rows=[];failed=0;total=0
            for n,line in enumerate((ROOT/f'part{i}-d{d}.txt').open(),first):
                f=line.split();assert int(f[0])==n
                if f[1:]==['FAIL']:failed+=1
                else:
                    w=list(map(int,f[1:]));assert len(w)==d+1 and w[-1]<=T and all(x<y for x,y in zip(w,w[1:]));rows.append((n,w))
                total+=1
            assert total==last-first+1 and rec[3:]==[len(rows),failed]
            for j in sorted({0,len(rows)//2,len(rows)-1,*rng.sample(range(len(rows)),3)}):
                n,w=rows[j];assert check(A,n,d,w) and check(B,n,d,w),(d,n);samples+=2
            next_n=last+1;good+=len(rows);bad+=failed
        assert next_n==end+1 and good+bad==9922
        counts.append({'degree':d,'start':start,'end':end,'passed_both':good,'inconclusive':bad})
    new=sum(r['passed_both'] for r in counts);cumulative=old+newold+oldthird+oldfourth+oldfifth+new
    result={'parent_direct_count':old+newold+oldthird+oldfourth+oldfifth,'new_direct_count':new,'cumulative_direct_count':cumulative,'target':4250000,'target_excess':cumulative-4250000,'new_inconclusive':sum(r['inconclusive'] for r in counts),'new_full_replay':True,'fraction_sample_evaluations':samples,'fresh_integration':True,'independent_certification':False,'degree_counts':counts,'moment_audit':json.loads((ROOT/'moment-audit.json').read_text())}
    (ROOT/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
