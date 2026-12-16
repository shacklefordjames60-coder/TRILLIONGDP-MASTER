"""JShackleford JS-101–120: exact bounded symbolic research, no execution authority."""
from itertools import product
from math import prod
from collections import Counter
from grammar import LIMIT

# 101–102: explicit variable schema and bounded canonical coefficients.
def variables(names):
    if type(names) not in (tuple, list) or not 1 <= len(names) <= 4 or any(type(n) is not str or not n.isascii() or not n.isidentifier() or len(n)>32 for n in names) or len(set(names)) != len(names):
        raise ValueError('variable schema')
    return tuple(names)

def canonical(p, n):
    if type(n) is not int or not 1 <= n <= 4 or type(p) is not dict or len(p)>2048:
        raise ValueError('polynomial budget')
    if any(type(k) is not tuple or len(k)!=n or any(type(e) is not int or e<0 for e in k) or sum(k)>16 or type(v) is not int or v.bit_length()>4096 for k,v in p.items()):
        raise ValueError('coefficient or degree bound')
    return {k:v for k,v in sorted(p.items()) if v}

# 103–104: exact arithmetic.
def add(a,b,n,sign=1):
    a,b=canonical(a,n),canonical(b,n)
    if type(sign) is not int or sign not in (-1,1): raise ValueError('sign')
    c=Counter(a)
    for k,v in b.items(): c[k]+=sign*v
    return canonical(dict(c),n)

def multiply(a,b,n):
    a,b=canonical(a,n),canonical(b,n)
    if len(a)*len(b)>65536: raise ValueError('work budget')
    c=Counter()
    for i,x in a.items():
        for j,y in b.items():
            k=tuple(u+v for u,v in zip(i,j))
            if sum(k)>16: raise ValueError('degree bound')
            c[k]+=x*y
    return canonical(dict(c),n)

# 105: compile symbolic AST; 106: coefficient identity.
def polynomial(expr,names):
    names=variables(names); n=len(names); budget=128
    def visit(e,d):
        nonlocal budget
        budget-=1
        if budget<0 or d>16 or type(e) is not list or not e or type(e[0]) is not str: raise ValueError('AST bound')
        op=e[0]
        if op=='INT' and len(e)==2 and type(e[1]) is int and abs(e[1])<=LIMIT: return canonical({(0,)*n:e[1]},n)
        if op=='VAR' and len(e)==2 and type(e[1]) is str and e[1] in names: return {tuple(int(v==e[1]) for v in names):1}
        if op not in ('ADD','SUB','MUL') or len(e)!=3: raise ValueError('AST schema')
        a,b=visit(e[1],d+1),visit(e[2],d+1)
        return multiply(a,b,n) if op=='MUL' else add(a,b,n,-1 if op=='SUB' else 1)
    return visit(expr,1)

def identity(left,right,names):
    a,b=polynomial(left,names),polynomial(right,names)
    return {'equal':a==b,'difference':list(add(a,b,len(names),-1).items()),'scope':'INTEGER_POLYNOMIAL','executionAuthorized':False}

# 107–110: partial derivative, exact evaluation, direct AST and comparison.
def derivative(p,n,index):
    p=canonical(p,n)
    if type(index) is not int or not 0<=index<n: raise ValueError('variable index')
    return canonical({tuple(e-int(i==index) for i,e in enumerate(k)):v*k[index] for k,v in p.items() if k[index]},n)

def value(p,point):
    if type(point) not in (tuple,list) or any(type(x) is not int or abs(x)>LIMIT for x in point): raise ValueError('point bound')
    return sum(v*prod(x**e for x,e in zip(point,k)) for k,v in canonical(p,len(point)).items())

def direct(expr,names,point):
    names=variables(names)
    if type(point) not in (list,tuple) or len(point)!=len(names) or any(type(x) is not int or abs(x)>LIMIT for x in point): raise ValueError('point bound')
    budget=128
    def run(e,d):
        nonlocal budget
        budget-=1
        if budget<0 or d>16 or type(e) is not list or not e or type(e[0]) is not str: raise ValueError('AST bound')
        op=e[0]
        if op=='INT' and len(e)==2 and type(e[1]) is int and abs(e[1])<=LIMIT: return e[1]
        if op=='VAR' and len(e)==2 and type(e[1]) is str and e[1] in names: return point[names.index(e[1])]
        if op not in ('ADD','SUB','MUL') or len(e)!=3: raise ValueError('AST schema')
        a,b=run(e[1],d+1),run(e[2],d+1)
        return a+b if op=='ADD' else a-b if op=='SUB' else a*b
    return run(expr,1)

def compare(expr,names,point):
    a=value(polynomial(expr,names),point); b=direct(expr,names,point)
    if a!=b: raise ValueError('evaluator disagreement')
    return a

# 111–115: relation grammar, constraint compilation, evaluation, domain and work bound.
def relation(op,a,b):
    if op=='EQ': return a==b
    if op=='LT': return a<b
    if op=='LE': return a<=b
    if op=='NE': return a!=b
    raise ValueError('relation')

def compile_constraints(claims,names):
    names=variables(names)
    if type(claims) is not list or not 1<=len(claims)<=16: raise ValueError('constraint budget')
    out=[]
    for c in claims:
        if type(c) is not list or len(c)!=3 or type(c[0]) is not str or c[0] not in ('EQ','LT','LE','NE'): raise ValueError('constraint schema')
        out.append((c[0],polynomial(c[1],names),polynomial(c[2],names)))
    return out

def satisfies(compiled,point):
    return all(relation(op,value(a,point),value(b,point)) for op,a,b in compiled)

def domain(names,bounds):
    names=variables(names)
    if type(bounds) is not dict or set(bounds)!=set(names): raise ValueError('domain schema')
    ranges=[]
    for name in names:
        pair=bounds[name]
        if type(pair) not in (tuple,list) or len(pair)!=2 or any(type(x) is not int for x in pair) or not -LIMIT<=pair[0]<=pair[1]<=LIMIT or pair[1]-pair[0]>4095: raise ValueError('domain bound')
        ranges.append(range(pair[0],pair[1]+1))
    if prod(map(len,ranges))>4096: raise ValueError('search budget')
    return ranges

def search_size(names,bounds):
    return prod(map(len,domain(names,bounds)))

# 116–120: cross-check witnesses, solve, universal check, witness verification, report.
def checked_truth(claims,compiled,names,point):
    a=satisfies(compiled,point)
    b=all(relation(op,direct(l,names,point),direct(r,names,point)) for op,l,r in claims)
    if a!=b: raise ValueError('constraint disagreement')
    return a

def solve(claims,names,bounds):
    c=compile_constraints(claims,names); ranges=domain(names,bounds)
    for i,p in enumerate(product(*ranges),1):
        if checked_truth(claims,c,names,p): return {'status':'SAT','witness':dict(zip(names,p)),'checked':i}
    return {'status':'UNSAT_FINITE','witness':None,'checked':prod(map(len,ranges))}

def universal(claims,names,bounds):
    c=compile_constraints(claims,names); ranges=domain(names,bounds)
    for i,p in enumerate(product(*ranges),1):
        if not checked_truth(claims,c,names,p): return {'status':'COUNTEREXAMPLE','witness':dict(zip(names,p)),'checked':i}
    return {'status':'HOLDS_FINITE','witness':None,'checked':prod(map(len,ranges))}

def verify_witness(claims,names,bounds,witness,expected):
    ranges=domain(names,bounds)
    if type(expected) is not bool or type(witness) is not dict or set(witness)!=set(names): return False
    p=tuple(witness[n] for n in names)
    if any(type(x) is not int or x not in r for x,r in zip(p,ranges)): return False
    return checked_truth(claims,compile_constraints(claims,names),names,p) is expected

def report(claims,names,bounds):
    return {'domain_size':search_size(names,bounds),'existential':solve(claims,names,bounds),'universal':universal(claims,names,bounds),'executionAuthorized':False}
