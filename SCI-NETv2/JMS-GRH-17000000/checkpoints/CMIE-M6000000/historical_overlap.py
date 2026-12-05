"""Audit actual degree/shift identities, replay logs, manifest hashes and moment overlaps.
No fresh integration, no fresh full Horner replay; samples in audit_batches.py.
"""
import hashlib,json,zipfile
from pathlib import Path
from quartic_bridge import cmp
from collections import defaultdict
ROOT=Path(__file__).resolve().parent; P=ROOT.parent
MAX=404588

def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def manifest(p):
    count=0
    for line in (p/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1);assert digest(p/n)==h,(p,n);count+=1
    return count

def zip_parent():
    z=zipfile.ZipFile(P/'CMIE-M110259.zip');pre='CMIE-M110259/'
    count=0
    for line in z.read(pre+'SHA256SUMS').decode().splitlines():
        h,n=line.split('  ',1);assert sha(z.read(pre+n))==h,n;count+=1
    expected=json.loads(z.read(pre+'parent-grid-hashes.json')); ans=[]
    for g in (512,640):
        name=f'grid{g}.json';b=z.read(pre+name);assert sha(b)==expected[name];a=json.loads(b);a.setdefault('start_moment',0);ans.append(a)
    z.close();return count,ans

def load(p,gs):
    s=json.loads((p/'moment-audit.json').read_text());hashes=s.get('hashes',s.get('new_grid_sha256'));ans=[]
    for g in gs:
        q=p/f'window{g}.json';assert digest(q)==hashes[q.name];a=json.loads(q.read_text());assert a['grid']==g;ans.append(a)
        # Verify temporary textual inputs (if retained) are byte-equivalent to JSON endpoints.
        t=p/f'grid{g}.txt'
        if t.exists():
            with t.open() as f:
                assert int(f.readline())==len(a['moments'])
                for r in a['moments']:assert list(map(int,f.readline().split()))==[v for e in r for v in e]
                assert not f.read().strip()
    return ans

def overlaps(a,b):
    l=max(a['start_moment'],b['start_moment']);h=min(a['max_moment'],b['max_moment']);n=max(0,h-l+1)
    for k in range(l,h+1):
        x=a['moments'][k-a['start_moment']];y=b['moments'][k-b['start_moment']];assert cmp(x[0],y[1])<=0 and cmp(y[0],x[1])<=0,(k,a['grid'],b['grid'])
    return n

def main():
    labels=['CMIE-M1000000','CMIE-M1125000','CMIE-M2000000','CMIE-M3000000','CMIE-M4100000','CMIE-M4250000'];paths=[P/s for s in labels]
    manifests={p.name:manifest(p) for p in paths}; m,old=zip_parent();manifests['CMIE-M110259.zip']=m
    windows=[('base',old)]+[(p.name,load(p,gs)) for p,gs in zip(paths[1:],[(640,768)]+[(1024,1280)]*4)]+[(p.name if p!=ROOT else 'initial',load(p,(1536,1792))) for p in [ROOT,ROOT/'batch01',ROOT/'batch02']]
    window_report=[];last=None
    for name,pair in windows:
        a,b=pair;start,end=a['start_moment'],a['max_moment']; assert (start,end)==(b['start_moment'],b['max_moment']);size=end-start+1
        for v in pair:
            assert len(v['moments'])==size
            assert all(cmp(*r)<=0 for r in v['moments'])
        assert overlaps(a,b)==size
        matches=[]
        if last:
            for v in last:
                for w in pair:matches.append(overlaps(v,w))
            assert len(set(matches))==1 and matches[0]>0
        window_report.append({'batch':name,'start':start,'end':end,'cross_grid_overlaps':size,'boundary_overlaps_each_pair':matches[0] if matches else 0,'boundary_pair_comparisons':sum(matches)})
        last=pair
    states={d:bytearray(MAX+1) for d in range(2,19)};degree=defaultdict(lambda:[0,0]);batches=[]
    def scan(p,d,l,h,log):
        good=bad=total=0;s=states[d]
        with p.open() as f:
            for n,line in enumerate(f,l):
                x=line.split();assert int(x[0])==n and 0<=n<=MAX
                assert s[n]==0,('duplicate',d,n,p)
                if x[1:]==['FAIL']:s[n]=2;bad+=1
                else:
                    w=list(map(int,x[1:]));assert len(w)==d+1 and w[-1]<=2**32 and all(i<j for i,j in zip(w,w[1:])),(d,n,p)
                    s[n]=1;good+=1
                total+=1
        assert total==h-l+1 and [d,l,h,good,bad]==log,(p,log)
        degree[d][0]+=good;degree[d][1]+=bad;return good,bad
    for i,p in enumerate(paths+[ROOT,ROOT/'batch01',ROOT/'batch02']):
        totals=[0,0]
        if i<2:
            for d in range(2,19 if i==0 else 10):
                l,h=(0,65542-d) if i==0 else (65543-d,80000-d)
                log=list(map(int,(p/f'replay{d}.log').read_text().split()));name=f'direct{d}.txt' if i==0 else f'extension{d}.txt'
                g,b=scan(p/name,d,l,h,log);totals[0]+=g;totals[1]+=b
        else:
            for j in range(4):
                r=p/f'replay{j}.log';assert r.read_bytes()==(p/f'part{j}.log').read_bytes()
                for row in r.read_text().splitlines():
                    rec=list(map(int,row.split()));d,l,h,_,_=rec;g,b=scan(p/f'part{j}-d{d}.txt',d,l,h,rec);totals[0]+=g;totals[1]+=b
        batches.append({'batch':p.name if p!=ROOT else 'initial','passed':totals[0],'inconclusive':totals[1]})
        print('unique record audit',batches[-1],flush=True)
    total=sum(v[0] for v in degree.values());bad=sum(v[1] for v in degree.values());assert total==6000002 and bad==98543
    assert sum(s.count(1) for s in states.values())==total and sum(s.count(2) for s in states.values())==bad
    out={'manifest_checks':manifests,'manifest_checks_total':sum(manifests.values()),'window_audit':window_report,'cross_grid_overlaps_total':sum(x['cross_grid_overlaps'] for x in window_report),'boundary_comparisons_total':sum(x['boundary_pair_comparisons'] for x in window_report),'unique_passing':total,'unique_inconclusive':bad,'duplicates':0,'record_count':total+bad,'batches':batches,'per_degree':{str(d):{'passed':g,'inconclusive':b} for d,(g,b) in sorted(degree.items())},'fresh_full_replay':False,'independent_certification':False}
    (ROOT/'historical-overlap.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('window_audit','batches','per_degree')},indent=2))
if __name__=='__main__':main()
