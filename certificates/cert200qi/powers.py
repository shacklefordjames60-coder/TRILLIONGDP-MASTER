"""Root counts by two independent integer counting algorithms; never count cumulative pi(Z)."""
import subprocess,sys,json
from math import isqrt
A=3*10**19; B=10**19; M=5*10**19; Z=2*10**20
X=[B,A,M,10**20,15*10**19,Z]
def root(n,k):
    l,h=0,1<<((n.bit_length()+k-1)//k)
    while h-l>1:
        m=(l+h)//2
        if m**k<=n:l=m
        else:h=m
    if h**k<=n:l=h
    assert l**k<=n<(l+1)**k
    return l
R=[[root(x,k) for x in X] for k in range(2,Z.bit_length())]
ns=sorted(set(n for r in R for n in r if n>=2))
def run(args):
    return dict(tuple(map(int,l.split(','))) for l in subprocess.check_output(args,text=True).splitlines())
a=run([sys.argv[1],*map(str,ns)]);b={}
for n in ns:b.update(run([sys.argv[2],str(n)]))
assert a==b and set(a)==set(ns)
a[1]=0
rows=[{'k':k,'roots':r,'counts':[a[n] for n in r]} for k,r in enumerate(R,2)]
print(json.dumps({'endpoints':X,'distinct_root_counts_agree':len(ns),'rows':rows,'additional_powers':sum(r['counts'][-1]-r['counts'][1] for r in rows)},indent=2))
