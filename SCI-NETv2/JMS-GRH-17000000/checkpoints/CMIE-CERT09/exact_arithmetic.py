"""Separate exact coefficient check: reduced quadratic forms vs Euler pentagonal product.
Finite arithmetic cross-check only, not a proof of the theta identity."""
from math import isqrt,gcd
import json
from pathlib import Path
R=Path(__file__).resolve().parent

def theta(a,b,c,N):
    # 4a Q=(2ax+by)^2+(4ac-b²)y²; enumerate exact integer region.
    disc=4*a*c-b*b
    out=[0]*(N+1)
    for y in range(-isqrt(4*a*N//disc),isqrt(4*a*N//disc)+1):
        m=isqrt(4*a*N-disc*y*y)
        low=-((-(-m-b*y))//(2*a)); high=(m-b*y)//(2*a)
        for x in range(low,high+1):
            q=a*x*x+b*x*y+c*y*y
            assert 0<=q<=N
            out[q]+=1
    return out

def eta_pentagonal(N):
    p=[(0,1)]
    for k in range(1,N+1):
        x=k*(3*k-1)//2
        if x>N:break
        p.append((x,(-1)**k))
        y=k*(3*k+1)//2
        if y<=N:p.append((y,(-1)**k))
    a=[0]*(N+1)
    for j,s in p:
        for k,t in p:
            n=1+j+23*k
            if n<=N:a[n]+=s*t
    return a

def characters(p):
    # prime modulus; all nontrivial characters primitive. Exponents of a primitive root of unity.
    assert p>=3 and all(p%j for j in range(2,isqrt(p)+1))
    g=next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
    logs={pow(g,j,p):j for j in range(p-1)}
    tab=[[None]+[(k*logs[x])%(p-1) for x in range(1,p)] for k in range(p-1)]
    checks=0
    for k,t in enumerate(tab):
        for x in range(1,p):
            for y in range(1,p):
                assert t[x*y%p]==(t[x]+t[y])%(p-1);checks+=1
        assert t[p-1] in (0,(p-1)//2)
    return {'modulus':p,'primitive_root':g,'character_count':p-1,'primitive_nonprincipal':p-2,'principal_conductor':1,'multiplicativity_checks':checks,'exponents':tab,'root_of_unity_order':p-1}

def main():
    N=100000
    t=theta(1,1,6,N);u=theta(2,1,3,N);v=theta(2,-1,3,N);e=eta_pentagonal(N)
    assert u==v
    assert all((a-b)%2==0 and (a-b)//2==c for a,b,c in zip(t,u,e))
    # Discriminant -23 reduced positive definite forms, enumerated with boundary convention.
    forms=[]
    for a in range(1,isqrt(23//3)+1):
        for b in range(-a,a+1):
            if (b*b+23)%(4*a):continue
            c=(b*b+23)//(4*a)
            if a>c or ((abs(b)==a or a==c) and b<0):continue
            if gcd(gcd(a,b),c)==1:forms.append([a,b,c])
    assert forms==[[1,1,6],[2,-1,3],[2,1,3]]
    ch=[characters(p) for p in (3,5,7,11,13,17,19,23)]
    out={'coefficient_limit':N,'coefficient_comparisons_including_constant':N+1,'coefficient_mismatches':0,'conjugate_form_comparisons':N+1,'discriminant':-23,'reduced_forms':forms,'prime_modulus_character_tables':ch,'multiplicativity_checks':sum(x['multiplicativity_checks'] for x in ch),'universal_theta_identity_proven':False,'independent_gate_approval':False}
    (R/'exact-arithmetic.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='prime_modulus_character_tables'})
if __name__=='__main__':main()
