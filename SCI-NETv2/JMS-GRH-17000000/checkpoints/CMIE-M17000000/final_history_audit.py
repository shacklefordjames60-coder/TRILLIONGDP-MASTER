"""Recount historical archive identities, verify archived manifests and replay logs.
This is a record and integrity audit, not a fresh historical Horner replay.
"""
import hashlib,json,zipfile
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parent
P=ROOT.parent
MAX=1137922
labels=[1000000,1125000,2000000,3000000,4100000,4250000,6000000,8000000,12000000,15000000]
scopes={2000000:[('',80000,140000)],3000000:[('',140000,205000)],4100000:[('',205000,278000)],4250000:[('',278000,287922)],6000000:[('',287922,307922),('batch01/',307922,356255),('batch02/',356255,404588)],8000000:[('batch01/',404588,449032),('batch02-fine/',449032,493477),('batch03-fine/',493477,537922)],12000000:[('batch01/',537922,604589),('batch02/',604589,671256),('batch03/',671256,737923),('batch04/',737923,804589)],15000000:[('batch01/',804589,824589),('batch02/',824589,884589),('batch03/',884589,944589),('batch04/',944589,1004588)],17000000:[('batch01/',1004588,1071255),('batch02/',1071255,1137922)]}
states={d:bytearray(MAX+1) for d in range(2,19)}
counts=defaultdict(lambda:[0,0]); reports=[]; manifest_total=0

def scan(stream,d,l,h,log):
    assert log[:3]==[d,l,h] and 0<=l<=h<=MAX
    state=states[d]
    assert not any(state[l:h+1]),('duplicate scope',d,l,h)
    good=bad=total=0
    for n,line in enumerate(stream,l):
        a=line.split(None,2); assert int(a[0])==n and n<=h
        if a[1]==b'FAIL':
            assert len(a)==2; state[n]=2;bad+=1
        else:
            assert len(a)==3 and len(a[2].split())==d
            state[n]=1;good+=1
        total+=1
    assert total==h-l+1 and log[3:]==[good,bad],(d,l,h,good,bad,log)
    counts[d][0]+=good;counts[d][1]+=bad
    return good,bad

def process(m,read,op):
    todo=[]
    if m in (1000000,1125000):
        for d in range(2,19 if m==1000000 else 10):
            l,h=(0,65542-d) if m==1000000 else (65543-d,80000-d)
            todo.append((f'direct{d}.txt' if m==1000000 else f'extension{d}.txt',d,l,h,list(map(int,read(f'replay{d}.log').split()))))
    else:
        for sub,boundary,end in scopes[m]:
            cursor={d:boundary+1-d for d in range(2,17)}
            for i in range(4):
                raw=read(f'{sub}replay{i}.log'); assert raw==read(f'{sub}part{i}.log')
                for row in raw.splitlines():
                    rec=list(map(int,row.split()));d,l,h,_,_=rec
                    assert l==cursor[d] and h<=end-d
                    cursor[d]=h+1;todo.append((f'{sub}part{i}-d{d}.txt',d,l,h,rec))
            assert all(cursor[d]==end-d+1 for d in cursor)
    g=b=0
    for name,d,l,h,rec in todo:
        with op(name) as f:
            x,y=scan(f,d,l,h,rec);g+=x;b+=y
    return g,b

for m in labels:
    prefix=f'CMIE-M{m}/'; path=P/f'CMIE-M{m}.zip'
    with zipfile.ZipFile(path) as z:
        read=lambda n:z.read(prefix+n)
        op=lambda n:z.open(prefix+n)
        manifest=read('SHA256SUMS').decode().splitlines(); names=set()
        for row in manifest:
            h,n=row.split('  ',1);assert n not in names;names.add(n)
            with op(n) as f: assert hashlib.file_digest(f,'sha256').hexdigest()==h,(m,n)
        manifest_total+=len(manifest)
        g,b=process(m,read,op)
        reports.append({'checkpoint':m,'passing':g,'inconclusive':b,'manifest_entries':len(manifest)})
        print(reports[-1],flush=True)
# Validate the original arithmetic enclosure archive as a dependency as well.
with zipfile.ZipFile(P/'CMIE-M110259.zip') as z:
    lines=z.read('CMIE-M110259/SHA256SUMS').decode().splitlines()
    for row in lines:
        h,n=row.split('  ',1)
        with z.open('CMIE-M110259/'+n) as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h,n
    manifest_total+=len(lines)
    base_entries=len(lines)
g,b=process(17000000,lambda n:(ROOT/n).read_bytes(),lambda n:(ROOT/n).open('rb'))
reports.append({'checkpoint':17000000,'passing':g,'inconclusive':b,'manifest_entries':None})
print(reports[-1],flush=True)
pass_count=sum(x[0] for x in counts.values());bad_count=sum(x[1] for x in counts.values())
assert pass_count==17000012 and bad_count==98543
assert sum(s.count(1) for s in states.values())==pass_count
assert sum(s.count(2) for s in states.values())==bad_count
prev=json.loads((ROOT/'parent-register.json').read_text()); s=json.loads((ROOT/'summary.json').read_text());
for batch in s['batches']:
    for row in batch['degree_counts']:
        v=prev['per_degree'][str(row['degree'])];v['passed']+=row['passed_both'];v['inconclusive']+=row['inconclusive']
per_degree={str(d):{'passed':v[0],'inconclusive':v[1]} for d,v in sorted(counts.items())}
assert per_degree==prev['per_degree']
out={'passing_distinct':pass_count,'inconclusive_distinct':bad_count,'attempted_distinct':pass_count+bad_count,'duplicate_identities':0,'historical_archive_manifest_entries_verified':manifest_total,'original_moment_archive_manifest_entries':base_entries,'checkpoints':reports,'per_degree':per_degree,'fresh_historical_horner_replay':False,'independent_certification':False}
(ROOT/'final-history-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('checkpoints','per_degree')},indent=2),flush=True)
