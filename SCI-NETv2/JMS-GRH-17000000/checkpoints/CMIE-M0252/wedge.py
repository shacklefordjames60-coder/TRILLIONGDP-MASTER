from fractions import Fraction as Q
import json

def verify_constants():
 # Exact rational verification of constants after elementary analytic estimates.
 tail=16*(Q(6,324)*Q(4,3)+Q(12,18)*12)
 ratio=512*Q(63,200)**6
 return {'tail_upper':str(tail),'tail_less_than_256':tail<256,'ratio_at_k6':str(ratio),'ratio_less_than_one':ratio<1,'analytic_wedge':'k>=6, 0<=r<=k','universal':'OPEN'}
def covered(k,r):
 if type(k)!=int or type(r)!=int or min(k,r)<0:raise ValueError('indices')
 return 512*Q(1,10)**k*Q(63,20)**r<1
if __name__=='__main__':print(json.dumps(verify_constants(),indent=2))
