"""Combine complete contiguous block receipts; directed integer acceptance, not a zero test."""
import csv,json,sys
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
S=10**12; STEP=10**6; START=42*10**9; END=43*10**9
names=['psi','theta','chi3','chi4','chi8','chi_minus8']
def unit(a,b):
    z=F(a-b,a+b); z2=z*z; p=z; t=F(0)
    for j in range(16): t+=2*p/(2*j+1);p*=z2
    return t,t+2*p/(33*(1-z2))
ln2=unit(2,1)
def log_bounds(n):
    k=n.bit_length()-1;l,u=unit(n,1<<k);return l+k*ln2[0],u+k*ln2[1]
def den(a):
    l=int(log_bounds(a)[0]*S);r=isqrt(a*S*S)
    return ((r*(l*l//S)//S)*7)//176
seed=json.load(open('parent_endpoint.json'));assert seed['endpoint']==START
pc=seed['prime_count'];seedpc=pc
acc=[seed['enclosures_scaled'][name] for name in names]
assert all(l<=u for l,u in acc)
rows={}; logs={}
for f in sorted(Path('.').glob('shard*.csv')):
    for row in csv.reader(f.open()):
        if row[0]=='block' and len(row)==29:
            a=int(row[1]);assert a not in rows;rows[a]=list(map(int,row[1:]))
        elif row[0]=='log' and len(row)==4:
            p,l,u=map(int,row[1:]);assert p not in logs;logs[p]=(l,u)
        else: raise ValueError(f'Invalid record {f}: {row}')
assert len(rows)==(END-START)//STEP and set(rows)==set(range(START,END,STEP))
assert len(logs)==len(rows)
a=START; nh=0; maxima=[F(0)]*len(names); block_max=[None]*len(names); samples=0; out=[]
while a in rows:
    aa,b,np,h,*data=rows[a];assert aa==a and b==a+STEP and np>=0 and h>=0 and np+h<=STEP
    d=den(a);assert d>0
    for i,(L,U) in enumerate(acc):
        l,u,m,M=data[4*i:4*i+4];assert l<=u and m<=0<=M
        shift=a*S if i<2 else 0
        error=max(abs(L-shift+m),abs(U-shift+M))
        ratio=F(error,d)
        if ratio>maxima[i]:maxima[i]=ratio;block_max[i]=a
        if i==0:assert error<d,(a,error,d)
        acc[i]=[L+l,U+u]
    pc+=np;nh+=h;a=b
    if a%100_000_000==0 or a not in rows:out.append({'endpoint':a,'prime_count':pc,'new_higher_powers':nh,'enclosures_scaled':dict(zip(names,acc))})
# independently verify log enclosures on one sample per completed block
for p,(l,u) in sorted(logs.items()):
    if p<=a:
        ll,uu=log_bounds(p);assert F(l,S)<=ll<=uu<=F(u,S),(p,l,u);samples+=1
assert a==END and samples==len(rows)
r={'requested_domain':[START,END],'certified_contiguous_domain':[START,a],'blocks_certified':(a-START)//STEP,'blocks_scanned_total':len(rows),'new_primes':pc-seedpc,'new_higher_prime_powers':nh,'total_new_prime_power_events':pc-seedpc+nh,'prime_count':pc,'log_enclosures_independently_compared':samples,'maxima':{name:{'ratio_exact':str(v),'ratio_display':float(v),'strict_cap_per_1000':(1000*v.numerator)//v.denominator+1,'worst_block_start':block_max[i]} for i,(name,v) in enumerate(zip(names,maxima))},'snapshots':out,'full_range_completed':a==END,'classification':'FINITE_PARENT_CONDITIONAL_NOT_RH_CERTIFIED'}
print(json.dumps(r,indent=2))
