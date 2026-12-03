"""Even moments with explicit strip quadrature and discrete tail estimates."""
from base import I,Q,C0,pi,weight
from math import factorial
from spectral import check
import json

def integral(k,b,L):
    # integral_L^infty t^k exp(-bt) dt
    return (-b*L).exp()*sum((I(factorial(k)//factorial(j))*L**j/b**(k-j+1) for j in range(k+1)),I(0))
def moments(K=20,n=128):
    if K%2 or not 0<=K<=24 or n not in (128,256): raise ValueError('scope')
    h=I(Q(4,n)); a=I('0.5'); b=C0*a.trig('cos'); q=(-b).exp(); L=I(4).exp(); out=[]; errors=[]
    nodes=[(h*j,h*weight(h*j)*(I('0.5') if j==0 else 1)) for j in range(n+1)]
    for k in range(0,K+1,2):
        # boundary L1 bound for W/2 times z^k
        B=2*(1+a)**k*integral(k,b,I(1))/(1-q)**2
        disc=2*B/((2*I(pi(3),pi(2))*a/h).exp()-1)
        if (C0*L).lo<=k+1: raise ValueError('tail monotonicity')
        trunc=2*4**k*(4-C0*L).exp()/(C0*L-1-I(Q(k,4)))
        err=(disc+trunc).hi
        v=sum((w*u**k for u,w in nodes),I(0))+I(-err,err)
        out.extend([v,I(0)]); errors.append(err)
    return out[:-1],errors

def power_sums(m,K):
    # g(w)=Xi(sqrt(w))/Xi(0); -g'/g=sum p_(k+1) w^k
    a=[(-1)**j*m[2*j]/(m[0]*factorial(2*j)) for j in range(K+1)]; p=[]
    for k in range(K):
        p.append(-(k+1)*a[k+1]-sum((a[j]*p[k-j] for j in range(1,k+1)),I(0)))
    return p

def ldlt(p,size,shift):
    A=[[p[i+j+shift] for j in range(size)] for i in range(size)]
    L=[[I(int(i==j)) for j in range(size)] for i in range(size)]; D=[]
    for i in range(size):
        d=A[i][i]-sum((L[i][k]*L[i][k]*D[k] for k in range(i)),I(0)); D.append(d)
        if d.lo<=0: break
        for j in range(i+1,size): L[j][i]=(A[j][i]-sum((L[j][k]*L[i][k]*D[k] for k in range(i)),I(0)))/d
    return {'size':size,'shift':shift,'pivots':[[d.lo,d.hi] for d in D],'positive_definite_conditional':len(D)==size and all(d.lo>0 for d in D)}
if __name__=='__main__':
    m,err=moments(); p=power_sums(m,10)
    print(json.dumps({'moments':[[x.lo,x.hi] for x in m],'quadrature_tail_error_upper':err,'jensen':[check(n,m) for n in range(2,21,2)],'power_sums':[[x.lo,x.hi] for x in p],'hankel':[ldlt(p,s,j) for s in range(1,6) for j in (0,1)],'universal':'OPEN','certified_artifacts':0},indent=2))
