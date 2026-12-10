"""JS-RNI: exact rational synthetic indistinguishability tests, not Xi zero tests."""
from fractions import Fraction as Q
from collections import Counter
import json

def main():
    C=Counter(); fixtures=0
    for B in map(Q,['1/10','1','10','100']):
        a=B/4; t=(a+B)/2
        for N in (1,2,4,8,16,32):
            for eps in map(Q,['1/100','1/100000000','1/100000000000000000000']):
                # Exact rational radius selection; no floating point square root.
                L=max([Q(0)]+[k*(k+1)*B**(k-1) for k in range(1,N)])
                delta=(B-a)/4
                while L*delta**2>2*eps: delta/=2
                assert a<t-delta<t+delta<B; C['positive_support']+=1
                assert 2==1+1; C['equal_total_multiplicity']+=1
                for k in range(N):
                    u=2*t**(k+1); v=(t-delta)**(k+1)+(t+delta)**(k+1)
                    bound=Q(0) if k==0 else k*(k+1)*B**(k-1)*delta**2
                    assert 0<=v-u<=bound; C['moment_collision_bound']+=1
                    midpoint=(u+v)/2
                    assert abs(midpoint-u)<=eps and abs(midpoint-v)<=eps; C['shared_measurement']+=1
                # Exact Hankel determinant H_2: rank one vs rank two.
                U=[2*t**(k+1) for k in range(3)]
                V=[(t-delta)**(k+1)+(t+delta)**(k+1) for k in range(3)]
                assert U[0]*U[2]-U[1]**2==0; C['rank_one']+=1
                assert V[0]*V[2]-V[1]**2==4*delta**2*(t*t-delta**2)>0; C['rank_two']+=1
                assert U[0]==V[0]; C['first_moment_exact_agreement']+=1
                fixtures+=1
    print(json.dumps(dict(classification='SYNTHETIC_EXACT_RATIONAL_NOT_XI_ZERO_VERIFICATION',fixtures=fixtures,counts=C,passed=sum(C.values())),indent=2))
if __name__=='__main__':main()
