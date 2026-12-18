"""JMS-GRH 151-160: exact classical level-one Hecke calculations.
No GRH certification is implied. Requires SymPy 1.14.
"""
import itertools, math, json
from collections import Counter
from sympy import Matrix, eye, zeros, Poly, Symbol, divisors, trace, discriminant, gcd, factorint
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form as snf
from sympy.polys.domains import ZZ
from sympy.polys.numberfields import round_two
N=160; x=Symbol('x'); counts=Counter()
def ck(label,condition):
    assert condition, label
    counts[label]+=1
def integral(M): return all(z.q==1 for z in M)
def invs(M):
    S=snf(M,domain=ZZ); return [abs(int(S[i,i])) for i in range(M.rows)]
def mul(a,b):
    c=[0]*(N+1)
    for i,v in enumerate(a):
        if v:
            for j,w in enumerate(b[:N+1-i]):
                if w:c[i+j]+=v*w
    return c
def powers(a,d):
    out=[[1]+[0]*N]
    for i in range(d):out.append(mul(out[-1],a))
    return out
E4=[1]+[240*sum(int(i)**3 for i in divisors(n)) for n in range(1,N+1)]
E6=[1]+[-504*sum(int(i)**5 for i in divisors(n)) for n in range(1,N+1)]
D=[0,1]+[0]*(N-1)
for n in range(1,N):
    f=[0]*(N+1)
    for j in range(min(24,N//n)+1):f[n*j]=(-1)**j*math.comb(24,j)
    D=mul(D,f)
for a,b,c in zip(powers(E4,3)[3],powers(E6,2)[2],D):ck('Delta identity',a-b==1728*c)
E=powers(E4,21); DP=powers(D,8)
def compute(d):
    k=12*d; I=eye(d); B=[mul(DP[j],E[3*(d-j)]) for j in range(1,d+1)]
    for i in range(d):
        for j in range(i):
            a=B[j][i+1];B[j]=[v-a*w for v,w in zip(B[j],B[i])]
    ck('basis',Matrix([[b[i] for b in B] for i in range(1,d+1)])==I)
    def coeff(b,m,n):return sum(int(a)**(k-1)*b[m*n//int(a)**2] for a in divisors(math.gcd(m,n)))
    Ts={m:Matrix(d,d,lambda i,j:coeff(B[j],m,i+1)) for m in sorted(set(range(1,d+1))|{11,13,17,19})}
    H=[Ts[i] for i in range(1,d+1)]
    def mat(v):return sum((v[i]*H[i] for i in range(d)),zeros(d))
    for m,T in Ts.items():
        ck('Hecke span',T==mat(T[0,:]))
        for n in range(1,N//m+1):
            for j in range(d):ck('Fourier residual',coeff(B[j],m,n)==sum(B[i][n]*T[i,j] for i in range(d)))
    for A in H:
        for B0 in H:ck('order closure',A*B0==mat((A*B0)[0,:]))
    for A,B0 in itertools.combinations(Ts.values(),2):ck('commuting',A*B0==B0*A)
    D0=int(Matrix(d,d,lambda i,j:trace(H[i]*H[j])).det())
    def power(A):
        r=I[0,:];rows=[]
        for _ in range(d):rows.append(r);r=r*A
        return Matrix.vstack(*rows).T
    P=Poly(Ts[2].charpoly(x).as_expr(),x); ck('irreducible T2',P.is_irreducible)
    mats={m:power(T) for m,T in Ts.items() if m>1};J=mats[2];indices={};joint={}
    for m,M in mats.items():
        ix=abs(int(M.det()));indices[m]=ix
        ck('discriminant index',int(discriminant(Ts[m].charpoly(x).as_expr(),x))==ix**2*D0)
        J=hnf(J.row_join(M));joint[m]=abs(int(J.det()))
    ck('full additive span',abs(J.det())==1)
    return H,P,mats[2],{'weight':k,'dimension':d,'T2_charpoly':str(P.as_expr()),'order_discriminant':D0,'power_indices':indices,'cumulative_indices':joint,'matrices':{m:T.tolist() for m,T in Ts.items()}}
def conductor(H,B):
    d=len(H);I=eye(d)
    def mat(v):return sum((v[i]*H[i] for i in range(d)),zeros(d))
    BH=[mat(B[:,i]) for i in range(d)];Q=B.inv()
    ck('overorder inclusion',integral(Q))
    for A in BH:
        ck('integral overorder element',all(c.q==1 for c in A.charpoly().all_coeffs()))
        for D in BH:ck('overorder closure',integral(Q*(A*D)[0,:].T))
    # x in B coordinates; conductor iff every x*B_j lies in original order.
    S=Matrix.vstack(*(Matrix.hstack(*((A*D)[0,:].T for D in BH)) for A in BH),I)
    den=math.lcm(*(int(z.q) for z in S));du=hnf((den*S.T).applyfunc(int))/den;F=du.T.inv()
    ck('conductor containment',integral(S*F));ck('dual exactness',integral(du.inv()*S.T));ck('conductor integral',integral(F))
    for A in BH:
        T=Matrix.hstack(*((A*mat((B*F)[:,i]))[0,:].T for i in range(d)))
        ck('conductor ideal',integral(F.inv()*Q*T))
    qs=invs(Q);fs=invs(F);idx=abs(int(Q.det()));norm=abs(int(F.det()));
    ck('conductor index',norm%idx==0);ck('scalar clearing',integral(F.inv()*qs[-1]*I))
    for p in factorint(qs[-1]):ck('scalar minimality',not integral(Q.inv()*(qs[-1]//p)*I))
    disc=int(Matrix(d,d,lambda i,j:trace(BH[i]*BH[j])).det())
    return {'overorder_basis':str(B),'overorder_index':idx,'overorder_discriminant':disc,'quotient_snf':qs,'relative_conductor_norm':norm,'relative_conductor_snf':fs,'conductor_basis':hnf(F.applyfunc(int)).tolist()}
def local_enlarge(H,p,B,budget=10000):
    """Exhaust projective lines in the mod-p trace radical. A proper integral
    p-overlattice has an integral element x/p of order p in its quotient.
    Trace pairing against the current integral lattice forces x into radical.
    Exact characteristic polynomial tests certify integrality; no maximality
    is claimed if the budget is exhausted."""
    d=len(H);I=eye(d);tested=0;steps=0
    def mat(v):return sum((v[i]*H[i] for i in range(d)),zeros(d))
    while True:
        BH=[mat(B[:,i]) for i in range(d)]
        G=Matrix(d,d,lambda i,j:trace(BH[i]*BH[j]));ck('trace integrality',integral(G))
        # RREF over F_p, explicit pivot elimination
        A=[[int(G[i,j])%p for j in range(d)] for i in range(d)]; piv=[];r=0
        for j in range(d):
            k=next((i for i in range(r,d) if A[i][j]),None)
            if k is None:continue
            A[r],A[k]=A[k],A[r];inv=pow(A[r][j],-1,p);A[r]=[v*inv%p for v in A[r]]
            for i in range(d):
                if i!=r:
                    a=A[i][j];A[i]=[(v-a*w)%p for v,w in zip(A[i],A[r])]
            piv.append(j);r+=1
        free=[i for i in range(d) if i not in piv];K=zeros(d,len(free))
        for k,j in enumerate(free):
            K[j,k]=1
            for i,h in enumerate(piv):K[h,k]=-A[i][j]%p
        ck('trace radical',all(int(z)%p==0 for z in G*K))
        found=False
        for i in range(len(free)):
            for t in itertools.product(range(p),repeat=len(free)-i-1):
                if tested>=budget:return B,{'p':p,'steps':steps,'tested':tested,'p_maximal':False}
                v=(K*Matrix([0]*i+[1]+list(t))).applyfunc(lambda z:int(z)%p)
                tested+=1;C=mat(B*v)/p
                if all(c.q==1 for c in C.charpoly().all_coeffs()):
                    B=B*hnf((p*I).row_join(v))/p;steps+=1;found=True;break
            if found:break
        if not found:return B,{'p':p,'steps':steps,'tested':tested,'p_maximal':True}
def main():
    results={}
    for d in (5,6,7,8):
        H,P,M,out=compute(d);print('Hecke completed',12*d,flush=True)
        if d<=7:
            B=eye(d);stages=[]
            for p in (2,3,5,7):
                B,stage=local_enlarge(H,p,B);stages.append(stage);print('local',12*d,stage,flush=True)
            out['local_stages']=stages
            out['remaining_discriminant']=int(out['order_discriminant']*B.det()**2)
            try:out['relative_order']=conductor(H,B)
            except AssertionError as e:out['relative_order_error']=str(e)
        results[str(12*d)]=out
        with open('results.json','w') as f:json.dump({'weights':results,'counts':dict(counts),'total':sum(counts.values())},f,indent=2,sort_keys=True,default=int)
if __name__=='__main__':main()
