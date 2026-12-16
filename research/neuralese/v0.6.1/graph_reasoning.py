"""JShackleford JS-071–080: local, bounded symbolic graph research."""
import hashlib
import json
from grammar import encode, decode, evaluate, OPS, LIMIT
from neuralese import independent_evaluate


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

# 071: content-addressed expression DAG, with identical subtrees deduplicated.
def build_graph(expr):
    encode(expr)
    nodes = {}
    def visit(e):
        op = e[0]
        body = [op, e[1]] if op in ('INT', 'BOOL') else [op, *[visit(c) for c in e[1:]]]
        key = _digest(body)
        nodes[key] = body
        return key
    root = visit(expr)
    return {'root': root, 'nodes': nodes}

# 072: bounded graph validation, with independent expansion and canonicality.
def expand_graph(graph):
    if type(graph) is not dict or set(graph) != {'root', 'nodes'}:
        raise ValueError('graph schema')
    nodes = graph['nodes']
    if type(nodes) is not dict or not 1 <= len(nodes) <= 128:
        raise ValueError('graph size')
    visited, active = set(), set()
    budget = 128
    def visit(key, depth):
        nonlocal budget
        budget -= 1
        if budget < 0 or depth > 16 or type(key) is not str or key not in nodes or key in active:
            raise ValueError('invalid graph reference or budget')
        body = nodes[key]
        if type(body) is not list or not body or type(body[0]) is not str or body[0] not in OPS:
            raise ValueError('node schema')
        op = body[0]
        arity = 1 if op in ('INT', 'BOOL') else len(OPS[op][1])
        if len(body) != arity + 1:
            raise ValueError('node arity')
        if op in ('INT', 'BOOL'):
            if type(body[1]) is not int or abs(body[1]) > LIMIT:
                raise ValueError('literal bound')
        elif any(type(c) is not str or len(c) != 64 for c in body[1:]):
            raise ValueError('reference schema')
        if key != _digest(body):
            raise ValueError('node digest')
        active.add(key); visited.add(key)
        result = list(body) if op in ('INT', 'BOOL') else [op, *[visit(c, depth + 1) for c in body[1:]]]
        active.remove(key)
        return result
    expr = visit(graph['root'], 1)
    encode(expr)
    if visited != set(nodes):
        raise ValueError('unreachable node')
    return expr

# 073: deterministic topological schedule (children first).
def graph_order(graph):
    expand_graph(graph)
    seen, order = set(), []
    def visit(key):
        if key in seen: return
        node = graph['nodes'][key]
        if node[0] not in ('INT', 'BOOL'):
            for c in node[1:]: visit(c)
        seen.add(key); order.append(key)
    visit(graph['root'])
    return order

# 074: evaluate DAG once per unique node, with typed bounded operations.
def evaluate_graph(graph):
    values = {}
    for key in graph_order(graph):
        node = graph['nodes'][key]
        op = node[0]
        if op in ('INT', 'BOOL'):
            expr = node
        else:
            expr = [op, *[['BOOL', int(values[c])] if type(values[c]) is bool else ['INT', values[c]] for c in node[1:]]]
        values[key] = evaluate(expr)
    return values[graph['root']]

# 075: graph evidence tied to original expression; compare two existing evaluators.
def graph_certificate(expr, graph):
    tokens = encode(expr)
    if encode(expand_graph(graph)) != tokens:
        raise ValueError('target mismatch')
    a, b, c = evaluate(expr), independent_evaluate(tokens), evaluate_graph(graph)
    if type(a) is not type(b) or type(a) is not type(c) or a != b or a != c:
        raise ValueError('evaluator disagreement')
    return {'root': graph['root'], 'result': a, 'unique_nodes': len(graph['nodes']), 'executionAuthorized': False}

# 076: exact substitution of bounded integer variables into a symbolic template.
def substitute(template, bindings):
    if type(bindings) is not dict or len(bindings) > 16 or any(type(k) is not str or not 1 <= len(k) <= 32 or type(v) is not int or abs(v) > LIMIT for k,v in bindings.items()):
        raise ValueError('binding schema')
    budget = 128
    def visit(e, d):
        nonlocal budget
        budget -= 1
        if budget < 0 or d > 16 or type(e) is not list or not e or type(e[0]) is not str:
            raise ValueError('template bound')
        op = e[0]
        if op == 'VAR':
            if len(e) != 2 or type(e[1]) is not str or e[1] not in bindings: raise ValueError('unknown variable')
            return ['INT', bindings[e[1]]]
        if op in ('INT', 'BOOL'): return list(e)
        if op not in OPS or len(e) != 1 + len(OPS[op][1]): raise ValueError('template operator')
        return [op, *[visit(c,d+1) for c in e[1:]]]
    expr = visit(template, 1); encode(expr)
    return expr

# 077: exact finite-domain claim checking, with first counterexample.
def finite_claim(template, variable, lower, upper):
    if type(variable) is not str or type(lower) is not int or type(upper) is not int or not -LIMIT <= lower <= upper <= LIMIT or upper-lower > 4095:
        raise ValueError('domain bound')
    for i, v in enumerate(range(lower, upper+1), 1):
        expr = substitute(template, {variable:v})
        r = graph_certificate(expr, build_graph(expr))['result']
        if type(r) is not bool: raise ValueError('claim must be Boolean')
        if not r: return {'holds':False, 'cases':i, 'counterexample':v}
    return {'holds':True, 'cases':upper-lower+1, 'counterexample':None}

# 078: advisory score ranking; no score may change a verified result.
def rank_candidates(expressions, scores):
    if type(expressions) is not list or type(scores) is not list or not 1 <= len(expressions) == len(scores) <= 128 or any(type(s) is not int or not 0 <= s <= 10000 for s in scores):
        raise ValueError('candidate bounds')
    for e in expressions: encode(e)
    return sorted(range(len(scores)), key=lambda i:(-scores[i],i))

# 079: select only an actually true Boolean candidate; otherwise abstain.
def verified_selection(expressions, scores):
    for i in rank_candidates(expressions, scores):
        e = expressions[i]
        if graph_certificate(e, build_graph(e))['result'] is True:
            return {'index':i, 'result':True, 'executionAuthorized':False}
    return {'index':None, 'result':None, 'executionAuthorized':False}

# 080: unified local graph report and explicit authority boundary.
def hybrid_report(expr):
    graph = build_graph(expr)
    cert = graph_certificate(expr, graph)
    return {'status':'VERIFIED_LOCAL_GRAPH', 'tokens':encode(expr), 'certificate':cert, 'executionAuthorized':False}
