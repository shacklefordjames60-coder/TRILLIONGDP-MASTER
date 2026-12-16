"""JShackleford JS-081–100: bounded offline interoperability research."""
from collections import Counter
from fractions import Fraction
from itertools import product
import hashlib
import json
from grammar import encode, decode, evaluate, OPS, LIMIT
from graph_reasoning import build_graph, graph_certificate, substitute

CODES = tuple(sorted(v[0] for v in OPS.values()))

# 081: typed opcode observations, excluding literal values.
def opcodes(expr):
    tokens = encode(expr)
    out, i = [], 0
    while i < len(tokens):
        op = tokens[i]; out.append(op); i += 2 if op in (1, 2) else 1
    return out

# 082: empirical compositional transition counts.
def transitions(corpus):
    if type(corpus) is not list or not 1 <= len(corpus) <= 4096:
        raise ValueError('corpus bound')
    counts = Counter()
    for expr in corpus:
        ops = opcodes(expr); counts.update(zip(ops, ops[1:]))
    return dict(counts)

# 083: learn a bijective symbol mapping from paired opcode observations.
def learn_mapping(anchors):
    if type(anchors) is not list or not 1 <= len(anchors) <= 4096:
        raise ValueError('anchor bound')
    mapping = {}
    for pair in anchors:
        if type(pair) not in (tuple, list) or len(pair) != 2:
            raise ValueError('anchor pair')
        a, b = pair
        if type(a) is not int or a not in CODES or type(b) is not int or not 0 <= b <= 65535:
            raise ValueError('symbol bound')
        if a in mapping and mapping[a] != b:
            raise ValueError('conflicting anchors')
        mapping[a] = b
    if set(mapping) != set(CODES) or len(set(mapping.values())) != len(CODES):
        raise ValueError('incomplete or ambiguous mapping')
    return mapping

# 084: encode only opcodes through the learned mapping; literals remain exact.
def mapped_encode(expr, mapping):
    m = learn_mapping(list(mapping.items()))
    tokens = encode(expr); out = []; i = 0
    while i < len(tokens):
        op = tokens[i]; out.append(m[op]); i += 1
        if op in (1, 2): out.append(tokens[i]); i += 1
    return out

# 085: strict inverse translation.
def mapped_decode(tokens, mapping):
    m = learn_mapping(list(mapping.items())); inverse = {v:k for k,v in m.items()}
    if type(tokens) is not list or not 1 <= len(tokens) <= 128 or any(type(t) is not int or abs(t) > LIMIT for t in tokens):
        raise ValueError('wire bound')
    out = []; i = 0
    while i < len(tokens):
        if tokens[i] not in inverse: raise ValueError('unknown symbol')
        op = inverse[tokens[i]]; out.append(op); i += 1
        if op in (1, 2):
            if i == len(tokens): raise ValueError('truncated literal')
            out.append(tokens[i]); i += 1
    return decode(out)

# 086: exact polynomial multiplication with explicit degree and term bounds.
def poly_mul(a, b):
    result = Counter()
    for i, x in a.items():
        for j, y in b.items():
            if i+j > 32: raise ValueError('degree bound')
            result[i+j] += x*y
    return {i:c for i,c in result.items() if c}

# 087: normalize a univariate arithmetic template over mathematical integers.
def polynomial(template):
    budget = 128
    def visit(node, depth):
        nonlocal budget
        budget -= 1
        if budget < 0 or depth > 16 or type(node) is not list or not node or type(node[0]) is not str:
            raise ValueError('template bound')
        op = node[0]
        if op == 'VAR' and node == ['VAR','x']: return {1:1}
        if op == 'INT' and len(node) == 2 and type(node[1]) is int and abs(node[1]) <= LIMIT:
            return {0:node[1]} if node[1] else {}
        if op not in ('ADD','SUB','MUL') or len(node) != 3: raise ValueError('polynomial grammar')
        a, b = visit(node[1],depth+1), visit(node[2],depth+1)
        if op == 'MUL': return poly_mul(a,b)
        out = Counter(a)
        for i,c in b.items(): out[i] += c if op == 'ADD' else -c
        return {i:c for i,c in out.items() if c}
    return visit(template,1)

# 088: mathematical polynomial identity certificate, NOT bounded runtime equivalence.
def identity(left, right):
    a, b = polynomial(left), polynomial(right)
    return {'equal':a == b,'left':sorted(a.items()),'right':sorted(b.items()),'scope':'UNBOUNDED_INTEGER_POLYNOMIAL','executionAuthorized':False}

# 089: independent direct recursive mathematical-integer evaluation.
def exact_value(template, x):
    if type(x) is not int or abs(x) > LIMIT: raise ValueError('input bound')
    polynomial(template)
    def run(n):
        if n[0] == 'VAR': return x
        if n[0] == 'INT': return n[1]
        a,b = run(n[1]),run(n[2])
        return a+b if n[0]=='ADD' else a-b if n[0]=='SUB' else a*b
    return run(template)

# 090: compare polynomial evaluation to direct evaluation at supplied points.
def check_polynomial(template, points):
    if type(points) is not list or not 1 <= len(points) <= 4096: raise ValueError('point budget')
    p = polynomial(template)
    return all(exact_value(template,x) == sum(c*x**i for i,c in p.items()) for x in points)

# 091: versioned codebook identity.
def mapping_digest(mapping):
    m = learn_mapping(list(mapping.items()))
    raw = json.dumps(sorted(m.items()),separators=(',',':')).encode()
    return hashlib.sha256(b'JNP7 codebook\0'+raw).hexdigest()

# 092: bind translation to a trusted mapping digest.
def pinned_decode(tokens, mapping, expected):
    if mapping_digest(mapping) != expected: raise ValueError('codebook mismatch')
    return mapped_decode(tokens,mapping)

# 093: translate between two synthetic representation alphabets.
def transcode(tokens, source, target):
    return mapped_encode(mapped_decode(tokens,source),target)

# 094: held-out expression interoperability checks, exact structural matching.
def interoperability(corpus, source, target):
    if type(corpus) is not list or not 1 <= len(corpus) <= 4096: raise ValueError('corpus bound')
    passed = 0
    for expr in corpus:
        out = mapped_decode(transcode(mapped_encode(expr,source),source,target),target)
        passed += encode(out) == encode(expr)
    return {'passed':passed,'total':len(corpus),'scope':'SYNTHETIC_ALPHABETS'}

# 095: exact observed accuracy, not a calibrated probability.
def accuracy(passed, total):
    if type(passed) is not int or type(total) is not int or not 0 <= passed <= total or total == 0:
        raise ValueError('count bound')
    return Fraction(passed,total)

# 096: explicit translation envelope, no action authority.
def envelope(expr, mapping):
    return {'version':'JNP7','codebook':mapping_digest(mapping),'tokens':mapped_encode(expr,mapping)}

# 097: strict receiving contract.
def receive(packet, mapping, expected):
    if type(packet) is not dict or set(packet) != {'version','codebook','tokens'} or packet['version'] != 'JNP7' or packet['codebook'] != expected:
        raise ValueError('envelope mismatch')
    return pinned_decode(packet['tokens'],mapping,expected)

# 098: exact mathematical verification after translation.
def verify_exchange(packet, mapping, expected):
    expr = receive(packet,mapping,expected)
    return graph_certificate(expr,build_graph(expr))

# 099: fail-closed local research gate.
def research_gate(packet, mapping, expected):
    try:
        return {'status':'VERIFIED_LOCAL','certificate':verify_exchange(packet,mapping,expected),'executionAuthorized':False}
    except (ValueError,TypeError,AttributeError,KeyError,RecursionError,OverflowError):
        return {'status':'REJECTED','executionAuthorized':False}

# 100: integrated local benchmark report.
def research_report(corpus, source, target):
    r = interoperability(corpus,source,target)
    return {**r,'accuracy':str(accuracy(r['passed'],r['total'])),'source':mapping_digest(source),'target':mapping_digest(target),'executionAuthorized':False}
