"""JS-121–130: bounded denotation-supervised symbolic language discovery.
Signatures and grammar are provided; operation labels are hidden during learning.
No neural training, network access, or execution authority.
"""
from itertools import permutations, product
import hashlib, json
from grammar import OPS, encode, evaluate, LIMIT

# 121: externally provided type signature groups, with opaque wire symbols.
GROUPS = ((('u1',), ('INT',)), (('u2',), ('BOOL',)),
          (('a1','a2','a3'), ('ADD','SUB','MUL')),
          (('c1','c2'), ('EQ','LT')), (('b1',), ('AND',)), (('b2',), ('NOT',)))
SYMBOLS = {s for ss,_ in GROUPS for s in ss}

def validate_mapping(m):
    if type(m) is not dict or set(m)!=SYMBOLS or any(set(m[s] for s in ss)!=set(ops) for ss,ops in GROUPS):
        raise ValueError('invalid typed mapping')
    return m

# 122: bounded hypothesis space.
def hypotheses():
    for assignment in product(*(tuple(permutations(ops)) for _,ops in GROUPS)):
        yield {s:o for (ss,_),oo in zip(GROUPS,assignment) for s,o in zip(ss,oo)}

# 123: translate opaque nested messages, validating type/depth/token budgets.
def translate(wire,m):
    validate_mapping(m); budget=128
    def visit(w,d):
        nonlocal budget
        budget-=1
        if budget<0 or d>16 or type(w) is not list or not w or type(w[0]) is not str or w[0] not in m: raise ValueError('wire bound')
        op=m[w[0]]
        if op in ('INT','BOOL'):
            if len(w)!=2 or type(w[1]) is not int: raise ValueError('literal')
            return [op,w[1]]
        if len(w)!=1+len(OPS[op][1]): raise ValueError('arity')
        return [op]+[visit(x,d+1) for x in w[1:]]
    e=visit(wire,1); encode(e); return e

# 124: observation from independently supplied exact denotation.
def prediction(wire,m):
    return evaluate(translate(wire,m))

def matches(wire,target,m):
    if type(target) not in (bool,int) or abs(target)>LIMIT: raise ValueError('target bound')
    try: result=prediction(wire,m)
    except ValueError: return False
    return type(result) is type(target) and result==target

# 125–126: version space; abstain unless exactly one hypothesis remains.
def infer(observations):
    if type(observations) is not list or not 1<=len(observations)<=128: raise ValueError('observation budget')
    candidates=list(hypotheses())
    for row in observations:
        if type(row) not in (list,tuple) or len(row)!=2: raise ValueError('observation schema')
        w,y=row
        if type(y) not in (bool,int) or abs(y)>LIMIT: raise ValueError('target bound')
        # Type and structure must be valid independent of hypothesis.
        translate(w,next(hypotheses()))
        candidates=[m for m in candidates if matches(w,y,m)]
    return {'status':'UNIQUE' if len(candidates)==1 else 'AMBIGUOUS' if candidates else 'INCONSISTENT', 'remaining':len(candidates),'mapping':candidates[0] if len(candidates)==1 else None,'executionAuthorized':False}

# 127: sender encoding; the test sender alone has the hidden mapping.
def emit(expr,m):
    validate_mapping(m); encode(expr); inv={o:s for s,o in m.items()}
    def visit(e): return [inv[e[0]],e[1]] if e[0] in ('INT','BOOL') else [inv[e[0]]]+[visit(x) for x in e[1:]]
    return visit(expr)

# 128: a versioned digest commits to the exact codebook (not authentication).
def pin(m):
    validate_mapping(m)
    return hashlib.sha256(json.dumps(['JNP9',m],sort_keys=True,separators=(',',':')).encode()).hexdigest()

# 129: reject wrong pin and unresolved language; no action authority.
def receive_learned(wire,result,expected_pin):
    if result.get('status')!='UNIQUE' or result.get('remaining')!=1 or result.get('mapping') is None: raise ValueError('unresolved language')
    m=result['mapping']
    if pin(m)!=expected_pin: raise ValueError('codebook mismatch')
    e=translate(wire,m)
    return {'expression':e,'value':evaluate(e),'executionAuthorized':False}

# 130: bounded independent held-out semantic and structural comparisons.
def assess(expressions,sender,learned):
    if type(expressions) is not list or not 1<=len(expressions)<=4096: raise ValueError('assessment bound')
    p=pin(sender); semantic=structural=0
    for e in expressions:
        r=receive_learned(emit(e,sender),learned,p); y=evaluate(e)
        semantic+=int(type(r['value']) is type(y) and r['value']==y)
        structural+=int(r['expression']==e)
    return {'total':len(expressions),'semantic':semantic,'structural':structural,'executionAuthorized':False}
