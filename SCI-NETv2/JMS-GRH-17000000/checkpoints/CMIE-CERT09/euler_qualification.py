"""Exact quadratic field ideal-count and Hecke Euler recurrence qualification."""
from exact_arithmetic import theta,eta_pentagonal
from pathlib import Path
import json
R=Path(__file__).resolve().parent

def chi(n):
    # Kronecker(-23/n) = Legendre(n/23), including n even and multiples of 23.
    t=n%23
    return 0 if not t else 1 if pow(t,11,23)==1 else -1

def main():
    N=100000
    t,u,v=(theta(*q,N) for q in ((1,1,6),(2,1,3),(2,-1,3)))
    a=eta_pentagonal(N)
    count=[0]*(N+1)
    for d in range(1,N+1):
        z=chi(d)
        if z:
            for n in range(d,N+1,d):count[n]+=z
    for n in range(1,N+1):assert t[n]+u[n]+v[n]==2*count[n],n
    spf=list(range(N+1))
    for p in range(2,int(N**.5)+1):
        if spf[p]==p:
            for n in range(p*p,N+1,p):
                if spf[n]==n:spf[n]=p
    types={'split_principal':0,'split_nonprincipal':0,'inert':0,'ramified':0}
    for p in range(2,N+1):
        if spf[p]!=p:continue
        if p==23:assert a[p]==1;typ='ramified'
        elif chi(p)==-1:assert a[p]==0;typ='inert'
        elif t[p]:assert t[p]==4 and a[p]==2;typ='split_principal'
        else:assert u[p]==v[p]==2 and a[p]==-1;typ='split_nonprincipal'
        types[typ]+=1
    checks=0
    for n in range(2,N+1):
        p=spf[n];m=n//p
        pred=a[p]*a[m]-(chi(p)*a[m//p] if m%p==0 else 0)
        assert pred==a[n],(n,p,pred,a[n]);checks+=1
    out={'field':'Q(sqrt(-23))','fundamental_discriminant':-23,'class_number':3,'coefficient_limit':N,'dedekind_ideal_count_comparisons':N,'hecke_euler_recurrence_comparisons':checks,'prime_classification':types,'mismatches':0,'independent_gate_approval':False}
    (R/'euler-qualification.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
