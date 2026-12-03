"""M0.4000: exact finite weighted dyadic-probe energy.
Infinite energy and its radius criterion are conditional analytic results;
finite sums are lower bounds, not universal certificates.
"""
from fractions import Fraction as Q
import unittest


def add(a,b): return a[0]+b[0], a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def power(a,n):
    if type(n) is not int or n < 0: raise ValueError('degree')
    out=(Q(1),Q(0))
    while n:
        if n&1: out=mul(out,a)
        a=mul(a,a); n//=2
    return out


def inverse_node(a,b):
    a,b=Q(a),Q(b)
    if a<=4 or abs(b)>Q(1,2): raise ValueError('node')
    d=(a*a+b*b)**2
    return 16*(a*a-b*b)/d, -32*a*b/d


def probe(n,j,nodes):
    if type(j) is not int or j<0: raise ValueError('probe index')
    if type(n) is not int or n<0: raise ValueError('degree')
    m=2**j
    zminus1=(Q(-2,m*m+1),Q(2*m,m*m+1))
    out=(Q(0),Q(0))
    for x in nodes: out=add(out,mul(x,power(add((Q(1),Q(0)),mul(x,zminus1)),n)))
    return out


def energy(n,J,nodes):
    if type(J) is not int or J<1: raise ValueError('positive truncation required')
    nodes=tuple(nodes)
    return sum(Q(1,2**(j+1))*norm2(probe(n,j,nodes)) for j in range(J))


def tail_bound(n,J,S,A):
    S,A=Q(S),Q(A)
    if type(n) is not int or n<0 or type(J) is not int or J<1 or S<0 or A<1:
        raise ValueError('invalid bound')
    return S*S*A**(2*n)/2**J


class Tests(unittest.TestCase):
    def test_degree_zero(self):
        x=inverse_node(5,0)
        self.assertEqual(energy(0,5,[x]),norm2(x)*Q(31,32))
    def test_real_bound(self):
        xs=[inverse_node(5,0),inverse_node(8,0)]
        mass=sum(x[0] for x in xs)
        for n in range(9): self.assertLessEqual(energy(n,8,xs),mass**2)
    def test_tail(self):
        xs=[inverse_node(105,Q(1,2)),inverse_node(105,-Q(1,2))]
        S=Q(1,100); A=Q(2)
        for n in range(6):
            self.assertLessEqual(energy(n,10,xs)-energy(n,4,xs),tail_bound(n,4,S,A))
    def test_parseval_polynomial(self):
        x=inverse_node(5,0)
        self.assertEqual(probe(1,0,[x]),(x[0]*(1-x[0]),x[0]**2))
    def test_invalid(self):
        with self.assertRaises(ValueError): energy(2,0,[])
        with self.assertRaises(ValueError): probe(-1,0,[])
        with self.assertRaises(ValueError): tail_bound(1,2,1,Q(1,2))


if __name__ == '__main__':
    unittest.main()
