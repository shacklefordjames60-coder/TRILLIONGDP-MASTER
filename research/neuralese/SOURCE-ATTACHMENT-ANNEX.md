# JS-NIP-001 — source and test attachment annex

Research attribution: JShackleford. Readable contents recovered from the conversation attachments, not a complete standalone source tree or a byte-exact binary ZIP export. Original release manifests apply to original release files, not this Markdown transcription.

Included files:
- v0.1.0/README.md
- v0.2.0/grammar.py
- v0.2.0/reasoning.py
- v0.2.0/test_reasoning.py
- v0.2.0/TEST-RESULTS.txt
- v0.2.0/README.md
- v0.4.1/robustness.py
- v0.4.1/TEST-RESULTS-v0.4.1.txt
- v0.4.1/BENCHMARK-v0.4.1.json
- v0.5.0/integrity.py
- v0.5.0/TEST-RESULTS-v0.5.0.txt
- v0.5.0/BENCHMARK-v0.5.0.json
- v0.5.0/README-v0.5.0.md
- v0.6.0/federation.py
- v0.6.0/test_federation.py
- v0.6.0/TEST-RESULTS-v0.6.0.txt
- v0.6.0/BENCHMARK-v0.6.0.json
- v0.6.0/benchmark_v6.py
- v0.6.0/SHA256SUMS-v0.6.0
- v0.6.0/README-v0.6.0.md

Unavailable or incomplete items: [{"warnings":["File is not visible in the requested files surface. Use a visible files.search/files.list/files.find/files.read citation reference such as turn2file0, or pass a file_id that appeared in one of those results."]}]

## v0.1.0/README.md

````text
# JS-NIP-001 v0.1.0
Research attribution: JShackleford. OMEGATRON Ω research prototype.

Offline simulation only. This project contains an engineered three-symbol numerical codebook, not an emergent neural language. The separate alignment experiment learns a linear map on synthetic, deliberately invertible data, not actual model activations. No network access, external model integration, or command execution is provided.

## Run
Python 3 and NumPy are required.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python alignment.py
```

## Controls
Strict packet schema, HMAC-SHA256 integrity, recipient binding, sender/intent allowlist, bounded TTL, nonce replay rejection, explicit intent-vector equality and in-memory hash-linked audit entries. Every validation response sets executionAuthorized to false. HMAC does not provide nonrepudiation; the local ledger has no independent anchor and can be rewritten by a privileged process. Replay state and keys are not persisted. The API accepts pre-parsed Python dictionaries and is not a hardened wire parser. Concurrency, storage quotas, key rotation, durable logging and real model evaluation are not implemented. Not production-ready.

## Evidence
TEST-RESULTS.txt records the actual 16-test run. ALIGNMENT-RESULTS.json records the actual synthetic experiment. No GitHub push or integration into an existing system was performed.

## Research
Andreas, Dragan & Klein (2017), Translating Neuralese: https://aclanthology.org/P17-1022/
Beyond Tokens: https://arxiv.org/abs/2606.05711
````


## v0.2.0/grammar.py

````python
"""JS-NCG-010: bounded, typed prefix grammar; no arbitrary code execution."""
OPS = {
    'INT': (1, (), 'int'), 'BOOL': (2, (), 'bool'),
    'ADD': (10, ('int', 'int'), 'int'),
    'SUB': (11, ('int', 'int'), 'int'),
    'MUL': (12, ('int', 'int'), 'int'),
    'EQ': (20, ('int', 'int'), 'bool'),
    'LT': (21, ('int', 'int'), 'bool'),
    'AND': (30, ('bool', 'bool'), 'bool'),
    'NOT': (31, ('bool',), 'bool'),
}
BY_CODE = {spec[0]: name for name, spec in OPS.items()}
MAX_DEPTH, MAX_TOKENS, LIMIT = 16, 128, 10**9

class GrammarError(ValueError):
    pass

def encode(expr):
    tokens = []
    def visit(node, depth):
        if depth > MAX_DEPTH or type(node) is not list or not node:
            raise GrammarError('invalid node or depth')
        name = node[0]
        if type(name) is not str or name not in OPS:
            raise GrammarError('unknown operation')
        code, inputs, output = OPS[name]
        tokens.append(code)
        if name in ('INT', 'BOOL'):
            if len(node) != 2 or type(node[1]) is not int:
                raise GrammarError('invalid literal')
            n = node[1]
            if (name == 'INT' and abs(n) > LIMIT) or (name == 'BOOL' and n not in (0, 1)):
                raise GrammarError('literal out of range')
            tokens.append(n)
        else:
            if len(node) != len(inputs) + 1:
                raise GrammarError('wrong arity')
            for child, expected in zip(node[1:], inputs):
                if visit(child, depth + 1) != expected:
                    raise GrammarError('type mismatch')
        if len(tokens) > MAX_TOKENS:
            raise GrammarError('token budget exceeded')
        return output
    visit(expr, 1)
    return tokens

def decode(tokens):
    if type(tokens) is not list or not 1 <= len(tokens) <= MAX_TOKENS:
        raise GrammarError('invalid token length')
    if any(type(t) is not int or abs(t) > LIMIT for t in tokens):
        raise GrammarError('invalid token')
    i = 0
    def take():
        nonlocal i
        if i >= len(tokens):
            raise GrammarError('truncated expression')
        value = tokens[i]; i += 1
        return value
    def parse(depth):
        if depth > MAX_DEPTH:
            raise GrammarError('depth exceeded')
        name = BY_CODE.get(take())
        if name is None:
            raise GrammarError('unknown opcode')
        if name in ('INT', 'BOOL'):
            return [name, take()]
        return [name] + [parse(depth + 1) for _ in OPS[name][1]]
    expr = parse(1)
    if i != len(tokens) or encode(expr) != tokens:
        raise GrammarError('noncanonical or trailing tokens')
    return expr

def evaluate(expr):
    """Local mathematical interpretation, never an external action."""
    encode(expr)
    def run(node):
        name = node[0]
        if name == 'INT': return node[1]
        if name == 'BOOL': return bool(node[1])
        a = [run(x) for x in node[1:]]
        if name == 'ADD': result = a[0] + a[1]
        elif name == 'SUB': result = a[0] - a[1]
        elif name == 'MUL': result = a[0] * a[1]
        elif name == 'EQ': return a[0] == a[1]
        elif name == 'LT': return a[0] < a[1]
        elif name == 'AND': return a[0] and a[1]
        elif name == 'NOT': return not a[0]
        else: raise GrammarError('unknown operation')
        if abs(result) > LIMIT:
            raise GrammarError('arithmetic bound exceeded')
        return result
    return run(expr)
````


## v0.2.0/reasoning.py

````python
"""JS-NRE-011: authenticated reasoning messages; offline only."""
import hmac
import secrets
import time
from protocol import Gateway, sign
from grammar import encode, decode, GrammarError

VERSION = 'JS-NIP-001/0.2.0'
FIELDS = {'version', 'sender', 'receiver', 'intent', 'expression', 'tokens',
          'confidence_bp', 'evidence_sha256', 'nonce', 'issued', 'expires', 'mac'}
HEX = frozenset('0123456789abcdef')

def hexstr(s, n):
    return type(s) is str and len(s) == n and all(c in HEX for c in s)

def create_message(sender, receiver, expr, key, confidence_bp=0,
                   evidence_sha256=None, now=None, ttl=30):
    now = int(time.time()) if now is None else now
    if type(now) is not int or type(ttl) is not int or not 1 <= ttl <= 60:
        raise ValueError('invalid time')
    if type(confidence_bp) is not int or not 0 <= confidence_bp <= 10000:
        raise ValueError('invalid confidence')
    if evidence_sha256 is not None and not hexstr(evidence_sha256, 64):
        raise ValueError('invalid evidence digest')
    tokens = encode(expr)
    body = dict(version=VERSION, sender=sender, receiver=receiver,
                intent='REASON', expression=decode(tokens), tokens=tokens,
                confidence_bp=confidence_bp, evidence_sha256=evidence_sha256,
                nonce=secrets.token_hex(16), issued=now, expires=now+ttl)
    return dict(body, mac=sign(body, key))

class ReasoningGateway(Gateway):
    def validate(self, p, now=None):
        now = int(time.time()) if now is None else now
        def reject(reason): return self._record('REJECTED', reason)
        if type(p) is not dict or set(p) != FIELDS: return reject('SCHEMA')
        if any(type(p[k]) is not str or not 1 <= len(p[k]) <= 128
               for k in ('version','sender','receiver','intent')): return reject('SCHEMA')
        if not hexstr(p['nonce'],32) or not hexstr(p['mac'],64): return reject('FORMAT')
        if any(type(p[k]) is not int or not 0 <= p[k] <= 2**63-1
               for k in ('issued','expires')) or type(now) is not int: return reject('TIME')
        if type(p['confidence_bp']) is not int or not 0 <= p['confidence_bp'] <= 10000:
            return reject('CONFIDENCE')
        if p['evidence_sha256'] is not None and not hexstr(p['evidence_sha256'],64):
            return reject('EVIDENCE_FORMAT')
        if p['version'] != VERSION or p['receiver'] != self.receiver: return reject('ROUTE')
        key = self.keys.get(p['sender'])
        if key is None: return reject('UNKNOWN_SENDER')
        if p['intent'] != 'REASON' or (p['sender'],p['intent']) not in self.grants:
            return reject('POLICY')
        try:
            expected = encode(p['expression'])
            decoded = decode(p['tokens'])
        except GrammarError:
            return reject('GRAMMAR')
        body = {k:v for k,v in p.items() if k != 'mac'}
        if not hmac.compare_digest(p['mac'], sign(body,key)): return reject('INTEGRITY')
        if not 1 <= p['expires']-p['issued'] <= 60 or not p['issued'] <= now < p['expires']:
            return reject('FRESHNESS')
        if expected != p['tokens'] or decoded != p['expression']: return reject('SEMANTIC_MISMATCH')
        nonce = (p['sender'],p['nonce'])
        if nonce in self.seen: return reject('REPLAY')
        self.seen.add(nonce)
        return self._record('VALIDATED_SIMULATION','OK',p)
````


## v0.2.0/test_reasoning.py

````python
import unittest
from grammar import encode, decode, evaluate, GrammarError
from reasoning import create_message, ReasoningGateway
from protocol import sign

EXPR = ['EQ',['ADD',['INT',2],['INT',3]],['INT',5]]
class GrammarTests(unittest.TestCase):
    def test_roundtrip(self): self.assertEqual(decode(encode(EXPR)),EXPR)
    def test_tokens(self): self.assertEqual(encode(EXPR),[20,10,1,2,1,3,1,5])
    def test_evaluate(self): self.assertIs(evaluate(EXPR),True)
    def test_false(self): self.assertIs(evaluate(['LT',['INT',5],['INT',2]]),False)
    def test_sub(self): self.assertEqual(evaluate(['SUB',['INT',2],['INT',3]]),-1)
    def test_mul(self): self.assertEqual(evaluate(['MUL',['INT',2],['INT',3]]),6)
    def test_logic(self): self.assertIs(evaluate(['AND',['BOOL',1],['NOT',['BOOL',0]]]),True)
    def test_type(self):
        with self.assertRaises(GrammarError): encode(['ADD',['BOOL',1],['INT',2]])
    def test_boolean_literal(self):
        with self.assertRaises(GrammarError): encode(['BOOL',True])
    def test_bool_range(self):
        with self.assertRaises(GrammarError): decode([2,2])
    def test_unknown(self):
        with self.assertRaises(GrammarError): decode([99])
    def test_truncated(self):
        with self.assertRaises(GrammarError): decode([10,1,2])
    def test_trailing(self):
        with self.assertRaises(GrammarError): decode([1,2,1,3])
    def test_arity(self):
        with self.assertRaises(GrammarError): encode(['NOT'])
    def test_depth(self):
        e=['BOOL',1]
        for _ in range(16): e=['NOT',e]
        with self.assertRaises(GrammarError): encode(e)
    def test_length(self):
        with self.assertRaises(GrammarError): decode([1]*129)
    def test_overflow(self):
        with self.assertRaises(GrammarError): evaluate(['MUL',['INT',10**9],['INT',2]])
    def test_literal_bound(self):
        with self.assertRaises(GrammarError): encode(['INT',10**9+1])
    def test_token_bool(self):
        with self.assertRaises(GrammarError): decode([1,True])

class GatewayTests(unittest.TestCase):
    def setUp(self):
        self.key=b'offline-test-key-only'
        self.g=ReasoningGateway('B',{'A':self.key},{('A','REASON')})
        self.p=create_message('A','B',EXPR,self.key,9000,now=100)
    def check(self,reason,now=101):
        r=self.g.validate(self.p,now); self.assertEqual(r['reason'],reason); self.assertFalse(r['executionAuthorized'])
    def resign(self): self.p['mac']=sign({k:v for k,v in self.p.items() if k!='mac'},self.key)
    def test_ok(self): self.check('OK')
    def test_replay(self): self.check('OK'); self.check('REPLAY')
    def test_tamper(self): self.p['confidence_bp']=5000; self.check('INTEGRITY')
    def test_signed_mismatch(self): self.p['tokens']=[1,5]; self.resign(); self.check('SEMANTIC_MISMATCH')
    def test_expired(self): self.check('FRESHNESS',130)
    def test_future(self): self.check('FRESHNESS',99)
    def test_policy(self): self.g.grants.clear(); self.check('POLICY')
    def test_route(self): self.p['receiver']='C'; self.check('ROUTE')
    def test_unknown(self): self.p['sender']='C'; self.check('UNKNOWN_SENDER')
    def test_confidence(self): self.p['confidence_bp']=10001; self.check('CONFIDENCE')
    def test_evidence(self): self.p['evidence_sha256']='bad'; self.check('EVIDENCE_FORMAT')
    def test_evidence_reference(self): self.p['evidence_sha256']='a'*64; self.resign(); self.check('OK')
    def test_grammar(self): self.p['tokens']=[99]; self.check('GRAMMAR')
    def test_ledger(self):
        self.check('OK'); self.check('REPLAY'); self.assertTrue(self.g.verify_ledger())
        self.g.ledger[0]['reason']='changed'; self.assertFalse(self.g.verify_ledger())
    def test_no_alias(self):
        e=['INT',1]; p=create_message('A','B',e,self.key,now=100); e[1]=2
        self.assertEqual(p['expression'],['INT',1])
    def test_schema(self): self.p['extra']=1; self.check('SCHEMA')
    def test_time(self): self.p['issued']=True; self.check('TIME')
    def test_format(self): self.p['nonce']='bad'; self.check('FORMAT')
    def test_false_is_not_invalid(self):
        self.p=create_message('A','B',['BOOL',0],self.key,now=100); self.check('OK')
````


## v0.2.0/TEST-RESULTS.txt

````text
test_alignment (test_protocol.ProtocolTests.test_alignment) ... ok
test_expired (test_protocol.ProtocolTests.test_expired) ... ok
test_future (test_protocol.ProtocolTests.test_future) ... ok
test_ledger (test_protocol.ProtocolTests.test_ledger) ... ok
test_nan (test_protocol.ProtocolTests.test_nan) ... ok
test_nonce (test_protocol.ProtocolTests.test_nonce) ... ok
test_policy (test_protocol.ProtocolTests.test_policy) ... ok
test_replay (test_protocol.ProtocolTests.test_replay) ... ok
test_route (test_protocol.ProtocolTests.test_route) ... ok
test_schema (test_protocol.ProtocolTests.test_schema) ... ok
test_signed_mismatch (test_protocol.ProtocolTests.test_signed_mismatch) ... ok
test_tamper (test_protocol.ProtocolTests.test_tamper) ... ok
test_ttl (test_protocol.ProtocolTests.test_ttl) ... ok
test_unknown (test_protocol.ProtocolTests.test_unknown) ... ok
test_valid (test_protocol.ProtocolTests.test_valid) ... ok
test_vector (test_protocol.ProtocolTests.test_vector) ... ok
test_confidence (test_reasoning.GatewayTests.test_confidence) ... ok
test_evidence (test_reasoning.GatewayTests.test_evidence) ... ok
test_evidence_reference (test_reasoning.GatewayTests.test_evidence_reference) ... ok
test_expired (test_reasoning.GatewayTests.test_expired) ... ok
test_false_is_not_invalid (test_reasoning.GatewayTests.test_false_is_not_invalid) ... ok
test_format (test_reasoning.GatewayTests.test_format) ... ok
test_future (test_reasoning.GatewayTests.test_future) ... ok
test_grammar (test_reasoning.GatewayTests.test_grammar) ... ok
test_ledger (test_reasoning.GatewayTests.test_ledger) ... ok
test_no_alias (test_reasoning.GatewayTests.test_no_alias) ... ok
test_ok (test_reasoning.GatewayTests.test_ok) ... ok
test_policy (test_reasoning.GatewayTests.test_policy) ... ok
test_replay (test_reasoning.GatewayTests.test_replay) ... ok
test_route (test_reasoning.GatewayTests.test_route) ... ok
test_schema (test_reasoning.GatewayTests.test_schema) ... ok
test_signed_mismatch (test_reasoning.GatewayTests.test_signed_mismatch) ... ok
test_tamper (test_reasoning.GatewayTests.test_tamper) ... ok
test_time (test_reasoning.GatewayTests.test_time) ... ok
test_unknown (test_reasoning.GatewayTests.test_unknown) ... ok
test_arity (test_reasoning.GrammarTests.test_arity) ... ok
test_bool_range (test_reasoning.GrammarTests.test_bool_range) ... ok
test_boolean_literal (test_reasoning.GrammarTests.test_boolean_literal) ... ok
test_depth (test_reasoning.GrammarTests.test_depth) ... ok
test_evaluate (test_reasoning.GrammarTests.test_evaluate) ... ok
test_false (test_reasoning.GrammarTests.test_false) ... ok
test_length (test_reasoning.GrammarTests.test_length) ... ok
test_literal_bound (test_reasoning.GrammarTests.test_literal_bound) ... ok
test_logic (test_reasoning.GrammarTests.test_logic) ... ok
test_mul (test_reasoning.GrammarTests.test_mul) ... ok
test_overflow (test_reasoning.GrammarTests.test_overflow) ... ok
test_roundtrip (test_reasoning.GrammarTests.test_roundtrip) ... ok
test_sub (test_reasoning.GrammarTests.test_sub) ... ok
test_token_bool (test_reasoning.GrammarTests.test_token_bool) ... ok
test_tokens (test_reasoning.GrammarTests.test_tokens) ... ok
test_trailing (test_reasoning.GrammarTests.test_trailing) ... ok
test_truncated (test_reasoning.GrammarTests.test_truncated) ... ok
test_type (test_reasoning.GrammarTests.test_type) ... ok
test_unknown (test_reasoning.GrammarTests.test_unknown) ... ok

----------------------------------------------------------------------
Ran 54 tests in 0.004s

OK
````


## v0.2.0/README.md

````text
# JS-NIP-001 v0.2.0 — OMEGATRON Ω
Research attribution: JShackleford. Offline research prototype, not a deployed neural model.

Adds JS-NCG-010 (typed compositional prefix grammar) and JS-NRE-011 (authenticated reasoning envelope). Original v0.1.0 protocol and synthetic alignment experiment are retained unchanged. New protocol uses a separate version and gateway.

## Run
From this directory, with Python 3 and NumPy installed:

```
python -m pip install -r requirements.txt
python -m unittest -v
python demo.py
python alignment.py
```

Grammar uses integer opcodes for integer/Boolean literals, ADD, SUB, MUL, EQ, LT, AND, NOT. The canonical AST is a nested JSON array. Strict type and arity checking, depth <=16, <=128 tokens, and integer magnitude <=10^9 are enforced; intermediate arithmetic is bounded in the optional local interpreter. The gateway authenticates messages with HMAC-SHA256, checks recipient, sender permission, freshness, exact AST/token correspondence and replay; it never evaluates or executes the received expression. Local evaluation is explicitly invoked by the demo. Confidence in basis points is self-reported, not calibrated. Evidence SHA-256 is an optional reference, not proof that evidence exists or is true. An accepted false proposition is valid syntax, not a verified fact.

## Limitations
Engineered grammar, not learned Neuralese; no live model, network, tool or external integration. Input is a pre-parsed Python dictionary, not a hardened wire parser. Replay protection and ledger are in memory, not concurrency-safe or durable; the ledger has no external anchor. HMAC keys are provisioned by the caller; no key rotation or nonrepudiation. No claim of compression advantage or model interoperability. Test count measures these cases only; no production security certification. ALIGNMENT-RESULTS.json is inherited from the v0.1.0 synthetic benchmark, not a new neural experiment. No GitHub push performed.
````


## v0.4.1/robustness.py

````python
"""JS-031–033: exact integer robustness and strict local envelope validation.
No network, database integration, or execution authority.
"""
import json
from itertools import product
from advanced import import_expression, export_expression
from grammar import encode
from neuralese import independent_evaluate


def _vector(x, dimension=None):
    if (type(x) not in (tuple, list) or not 1 <= len(x) <= 64
            or (dimension is not None and len(x) != dimension)
            or any(type(v) is not int or abs(v) > 10**6 for v in x)):
        raise ValueError('invalid integer vector')
    return tuple(x)


def _inputs(point, centers, radius):
    x = _vector(point)
    if (type(centers) not in (list, tuple) or not 2 <= len(centers) <= 128
            or type(radius) is not int or not 0 <= radius <= 1000):
        raise ValueError('invalid certificate contract')
    c = [_vector(v, len(x)) for v in centers]
    return x, c


def _distance(x, c):
    return sum((a-b)**2 for a, b in zip(x, c))


def certify_symbol(point, centers, radius):
    """JS-031: exact strict nearest-center stability on an L-infinity ball."""
    x, c = _inputs(point, centers, radius)
    distances = [_distance(x, v) for v in c]
    winner = min(range(len(c)), key=distances.__getitem__)
    margins = [distances[j] - distances[winner]
               - 2*radius*sum(abs(a-b) for a,b in zip(c[j], c[winner]))
               for j in range(len(c)) if j != winner]
    return {'symbol': winner, 'certified': min(margins) > 0,
            'minimum_margin': min(margins), 'radius': radius,
            'executionAuthorized': False}


def exhaustive_robustness(point, centers, radius):
    """JS-032: enumerate bounded integer perturbations and check unique winner."""
    x, c = _inputs(point, centers, radius)
    size = (2*radius+1)**len(x)
    if size > 100000:
        raise ValueError('enumeration budget exceeded')
    winner = certify_symbol(x, c, radius)['symbol']
    for index, delta in enumerate(product(range(-radius, radius+1), repeat=len(x)), 1):
        y = tuple(a+b for a,b in zip(x, delta))
        d = [_distance(y, v) for v in c]
        if any(d[j] <= d[winner] for j in range(len(c)) if j != winner):
            return {'stable': False, 'cases': index, 'witness': list(delta)}
    return {'stable': True, 'cases': size, 'witness': None}


def _unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError('duplicate JSON key')
        out[key] = value
    return out


def _reject_constant(value):
    raise ValueError('nonfinite JSON constant')


def canonical_wire(expr):
    return json.dumps(export_expression(expr), sort_keys=True,
                      separators=(',', ':'), ensure_ascii=True).encode('ascii')


def strict_import(raw):
    """JS-033: canonical local JSON + differential verification; not authentication."""
    if type(raw) is not bytes or not 1 <= len(raw) <= 8192:
        raise ValueError('invalid wire budget')
    try:
        packet = json.loads(raw.decode('ascii'), object_pairs_hook=_unique_object,
                            parse_constant=_reject_constant)
        result = import_expression(packet)
        if canonical_wire(result['expression']) != raw:
            raise ValueError('noncanonical wire')
        second = independent_evaluate(encode(result['expression']))
        if type(second) is not type(result['result']) or second != result['result']:
            raise ValueError('evaluator disagreement')
        return result
    except (RecursionError, UnicodeError, TypeError, KeyError, OverflowError) as exc:
        raise ValueError('invalid wire') from exc
````


## v0.4.1/TEST-RESULTS-v0.4.1.txt

````text
test_adapter (test_advanced.AdvancedTests.test_adapter) ... ok
test_adapter_reject (test_advanced.AdvancedTests.test_adapter_reject) ... ok
test_adapter_shape (test_advanced.AdvancedTests.test_adapter_shape) ... ok
test_attention (test_advanced.AdvancedTests.test_attention) ... ok
test_attention_bad (test_advanced.AdvancedTests.test_attention_bad) ... ok
test_attention_nonfinite (test_advanced.AdvancedTests.test_attention_nonfinite) ... ok
test_bandit (test_advanced.AdvancedTests.test_bandit) ... ok
test_bandit_budget (test_advanced.AdvancedTests.test_bandit_budget) ... ok
test_bandit_unexplored (test_advanced.AdvancedTests.test_bandit_unexplored) ... ok
test_bayes (test_advanced.AdvancedTests.test_bayes) ... ok
test_bayes_range (test_advanced.AdvancedTests.test_bayes_range) ... ok
test_bayes_zero (test_advanced.AdvancedTests.test_bayes_zero) ... ok
test_federation (test_advanced.AdvancedTests.test_federation) ... ok
test_federation_bad (test_advanced.AdvancedTests.test_federation_bad) ... ok
test_federation_route (test_advanced.AdvancedTests.test_federation_route) ... ok
test_finite (test_advanced.AdvancedTests.test_finite) ... ok
test_finite_budget (test_advanced.AdvancedTests.test_finite_budget) ... ok
test_fusion (test_advanced.AdvancedTests.test_fusion) ... ok
test_fusion_shape (test_advanced.AdvancedTests.test_fusion_shape) ... ok
test_fusion_weights (test_advanced.AdvancedTests.test_fusion_weights) ... ok
test_grammar (test_advanced.AdvancedTests.test_grammar) ... ok
test_grammar_bad (test_advanced.AdvancedTests.test_grammar_bad) ... ok
test_grammar_min (test_advanced.AdvancedTests.test_grammar_min) ... ok
test_instability (test_advanced.AdvancedTests.test_instability) ... ok
test_stability (test_advanced.AdvancedTests.test_stability) ... ok
test_stability_shape (test_advanced.AdvancedTests.test_stability_shape) ... ok
test_wire (test_advanced.AdvancedTests.test_wire) ... ok
test_wire_bool_literal (test_advanced.AdvancedTests.test_wire_bool_literal) ... ok
test_wire_mismatch (test_advanced.AdvancedTests.test_wire_mismatch) ... ok
test_wire_no_authority (test_advanced.AdvancedTests.test_wire_no_authority) ... ok
test_wire_version (test_advanced.AdvancedTests.test_wire_version) ... ok
test_accept (test_neuralese.GatewayTests.test_accept) ... ok
test_bad_mac (test_neuralese.GatewayTests.test_bad_mac) ... ok
test_duplicate_sender (test_neuralese.GatewayTests.test_duplicate_sender) ... ok
test_expiry (test_neuralese.GatewayTests.test_expiry) ... ok
test_false_proposition_is_not_true (test_neuralese.GatewayTests.test_false_proposition_is_not_true) ... ok
test_ledger_tamper (test_neuralese.GatewayTests.test_ledger_tamper) ... ok
test_missing_evidence (test_neuralese.GatewayTests.test_missing_evidence) ... ok
test_policy (test_neuralese.GatewayTests.test_policy) ... ok
test_quorum (test_neuralese.GatewayTests.test_quorum) ... ok
test_restart_replay (test_neuralese.GatewayTests.test_restart_replay) ... ok
test_tamper_evidence (test_neuralese.GatewayTests.test_tamper_evidence) ... ok
test_wrong_proposition (test_neuralese.GatewayTests.test_wrong_proposition) ... ok
test_alignment (test_neuralese.NeuralTests.test_alignment) ... ok
test_alignment_nan (test_neuralese.NeuralTests.test_alignment_nan) ... ok
test_alignment_rank (test_neuralese.NeuralTests.test_alignment_rank) ... ok
test_codebook (test_neuralese.NeuralTests.test_codebook) ... ok
test_codebook_invalid (test_neuralese.NeuralTests.test_codebook_invalid) ... ok
test_compression (test_neuralese.NeuralTests.test_compression) ... ok
test_embedding_deterministic (test_neuralese.NeuralTests.test_embedding_deterministic) ... ok
test_embedding_invalid (test_neuralese.NeuralTests.test_embedding_invalid) ... ok
test_embedding_shape (test_neuralese.NeuralTests.test_embedding_shape) ... ok
test_evidence (test_neuralese.NeuralTests.test_evidence) ... ok
test_evidence_type (test_neuralese.NeuralTests.test_evidence_type) ... ok
test_evidence_wrong_expression (test_neuralese.NeuralTests.test_evidence_wrong_expression) ... ok
test_false_evidence (test_neuralese.NeuralTests.test_false_evidence) ... ok
test_independent_operations (test_neuralese.NeuralTests.test_independent_operations) ... ok
test_independent_overflow (test_neuralese.NeuralTests.test_independent_overflow) ... ok
test_noncanonical (test_neuralese.NeuralTests.test_noncanonical) ... ok
test_oversized (test_neuralese.NeuralTests.test_oversized) ... ok
test_quant_bad_code (test_neuralese.NeuralTests.test_quant_bad_code) ... ok
test_quant_error (test_neuralese.NeuralTests.test_quant_error) ... ok
test_quant_nan (test_neuralese.NeuralTests.test_quant_nan) ... ok
test_quant_zero (test_neuralese.NeuralTests.test_quant_zero) ... ok
test_random_differential (test_neuralese.NeuralTests.test_random_differential) ... ok
test_signed_limits (test_neuralese.NeuralTests.test_signed_limits) ... ok
test_truncated (test_neuralese.NeuralTests.test_truncated) ... ok
test_varint_bound (test_neuralese.NeuralTests.test_varint_bound) ... ok
test_alignment (test_protocol.ProtocolTests.test_alignment) ... ok
test_expired (test_protocol.ProtocolTests.test_expired) ... ok
test_future (test_protocol.ProtocolTests.test_future) ... ok
test_ledger (test_protocol.ProtocolTests.test_ledger) ... ok
test_nan (test_protocol.ProtocolTests.test_nan) ... ok
test_nonce (test_protocol.ProtocolTests.test_nonce) ... ok
test_policy (test_protocol.ProtocolTests.test_policy) ... ok
test_replay (test_protocol.ProtocolTests.test_replay) ... ok
test_route (test_protocol.ProtocolTests.test_route) ... ok
test_schema (test_protocol.ProtocolTests.test_schema) ... ok
test_signed_mismatch (test_protocol.ProtocolTests.test_signed_mismatch) ... ok
test_tamper (test_protocol.ProtocolTests.test_tamper) ... ok
test_ttl (test_protocol.ProtocolTests.test_ttl) ... ok
test_unknown (test_protocol.ProtocolTests.test_unknown) ... ok
test_valid (test_protocol.ProtocolTests.test_valid) ... ok
test_vector (test_protocol.ProtocolTests.test_vector) ... ok
test_confidence (test_reasoning.GatewayTests.test_confidence) ... ok
test_evidence (test_reasoning.GatewayTests.test_evidence) ... ok
test_evidence_reference (test_reasoning.GatewayTests.test_evidence_reference) ... ok
test_expired (test_reasoning.GatewayTests.test_expired) ... ok
test_false_is_not_invalid (test_reasoning.GatewayTests.test_false_is_not_invalid) ... ok
test_format (test_reasoning.GatewayTests.test_format) ... ok
test_future (test_reasoning.GatewayTests.test_future) ... ok
test_grammar (test_reasoning.GatewayTests.test_grammar) ... ok
test_ledger (test_reasoning.GatewayTests.test_ledger) ... ok
test_no_alias (test_reasoning.GatewayTests.test_no_alias) ... ok
test_ok (test_reasoning.GatewayTests.test_ok) ... ok
test_policy (test_reasoning.GatewayTests.test_policy) ... ok
test_replay (test_reasoning.GatewayTests.test_replay) ... ok
test_route (test_reasoning.GatewayTests.test_route) ... ok
test_schema (test_reasoning.GatewayTests.test_schema) ... ok
test_signed_mismatch (test_reasoning.GatewayTests.test_signed_mismatch) ... ok
test_tamper (test_reasoning.GatewayTests.test_tamper) ... ok
test_time (test_reasoning.GatewayTests.test_time) ... ok
test_unknown (test_reasoning.GatewayTests.test_unknown) ... ok
test_arity (test_reasoning.GrammarTests.test_arity) ... ok
test_bool_range (test_reasoning.GrammarTests.test_bool_range) ... ok
test_boolean_literal (test_reasoning.GrammarTests.test_boolean_literal) ... ok
test_depth (test_reasoning.GrammarTests.test_depth) ... ok
test_evaluate (test_reasoning.GrammarTests.test_evaluate) ... ok
test_false (test_reasoning.GrammarTests.test_false) ... ok
test_length (test_reasoning.GrammarTests.test_length) ... ok
test_literal_bound (test_reasoning.GrammarTests.test_literal_bound) ... ok
test_logic (test_reasoning.GrammarTests.test_logic) ... ok
test_mul (test_reasoning.GrammarTests.test_mul) ... ok
test_overflow (test_reasoning.GrammarTests.test_overflow) ... ok
test_roundtrip (test_reasoning.GrammarTests.test_roundtrip) ... ok
test_sub (test_reasoning.GrammarTests.test_sub) ... ok
test_token_bool (test_reasoning.GrammarTests.test_token_bool) ... ok
test_tokens (test_reasoning.GrammarTests.test_tokens) ... ok
test_trailing (test_reasoning.GrammarTests.test_trailing) ... ok
test_truncated (test_reasoning.GrammarTests.test_truncated) ... ok
test_type (test_reasoning.GrammarTests.test_type) ... ok
test_unknown (test_reasoning.GrammarTests.test_unknown) ... ok
test_bad_dimension (test_robustness.RobustnessTests.test_bad_dimension) ... ok
test_boolean_rejected (test_robustness.RobustnessTests.test_boolean_rejected) ... ok
test_budget (test_robustness.RobustnessTests.test_budget) ... ok
test_certified (test_robustness.RobustnessTests.test_certified) ... ok
test_duplicate_center (test_robustness.RobustnessTests.test_duplicate_center) ... ok
test_exhaustive_agrees (test_robustness.RobustnessTests.test_exhaustive_agrees) ... ok
test_exhaustive_witness (test_robustness.RobustnessTests.test_exhaustive_witness) ... ok
test_float_rejected (test_robustness.RobustnessTests.test_float_rejected) ... ok
test_negative_coordinates (test_robustness.RobustnessTests.test_negative_coordinates) ... ok
test_radius_rejected (test_robustness.RobustnessTests.test_radius_rejected) ... ok
test_tie_boundary (test_robustness.RobustnessTests.test_tie_boundary) ... ok
test_wire_bad_encoding (test_robustness.RobustnessTests.test_wire_bad_encoding) ... ok
test_wire_budget (test_robustness.RobustnessTests.test_wire_budget) ... ok
test_wire_deep (test_robustness.RobustnessTests.test_wire_deep) ... ok
test_wire_duplicate (test_robustness.RobustnessTests.test_wire_duplicate) ... ok
test_wire_mismatch (test_robustness.RobustnessTests.test_wire_mismatch) ... ok
test_wire_no_authority (test_robustness.RobustnessTests.test_wire_no_authority) ... ok
test_wire_nonfinite (test_robustness.RobustnessTests.test_wire_nonfinite) ... ok
test_wire_round_trip (test_robustness.RobustnessTests.test_wire_round_trip) ... ok
test_wire_whitespace (test_robustness.RobustnessTests.test_wire_whitespace) ... ok

----------------------------------------------------------------------
Ran 142 tests in 0.221s

OK
````


## v0.4.1/BENCHMARK-v0.4.1.json

````json
[
  {
    "radius": 0,
    "cases": 121,
    "certified": 115,
    "agreement": 121
  },
  {
    "radius": 1,
    "cases": 121,
    "certified": 69,
    "agreement": 121
  },
  {
    "radius": 2,
    "cases": 121,
    "certified": 37,
    "agreement": 121
  },
  {
    "radius": 3,
    "cases": 121,
    "certified": 18,
    "agreement": 121
  },
  {
    "radius": 4,
    "cases": 121,
    "certified": 6,
    "agreement": 121
  }
]
````


## v0.5.0/integrity.py

````python
"""JS-034–040: isolated offline research; no database or network access."""
import hashlib
import hmac
import math
from collections import Counter
import numpy as np
from advanced import matrix, attention
from robustness import _vector, _inputs, _distance, canonical_wire, strict_import
from grammar import encode
from neuralese import verify_evidence
from reasoning import ReasoningGateway, hexstr

# 034: exact distance-based outlier gate; thresholds externally selected.
def anomaly(point, centers, max_squared_distance):
    x, c = _inputs(point, centers, 0)
    if type(max_squared_distance) is not int or not 0 <= max_squared_distance <= 10**15:
        raise ValueError('invalid threshold')
    d = min(_distance(x, v) for v in c)
    return {'distance_squared': d, 'anomaly': d > max_squared_distance}

# 035: repetition-3 error correction, authenticated digest supplied out of band.
def frame(expr):
    raw = canonical_wire(expr)
    return bytes(b for v in raw for b in (v, v, v))


def recover(data, expected_digest):
    if (type(data) is not bytes or not 3 <= len(data) <= 24576
            or len(data) % 3 or not hexstr(expected_digest, 64)):
        raise ValueError('invalid frame')
    raw = bytearray()
    for i in range(0, len(data), 3):
        a,b,c = data[i:i+3]
        if a == b or a == c: raw.append(a)
        elif b == c: raw.append(b)
        else: raise ValueError('no majority')
    raw = bytes(raw)
    if not hmac.compare_digest(hashlib.sha256(raw).hexdigest(), expected_digest):
        raise ValueError('digest mismatch')
    return strict_import(raw)

# 036: empirical symbol entropy, not semantic truth or covert-channel detection.
def symbol_entropy(symbols):
    if (type(symbols) not in (list,tuple) or not 1 <= len(symbols) <= 4096
            or any(type(s) is not int or not 0 <= s <= 65535 for s in symbols)):
        raise ValueError('invalid symbols')
    n = len(symbols)
    return -sum((v/n)*math.log2(v/n) for v in Counter(symbols).values())

# 037: compare attention outputs in an explicitly shared feature basis.
def attention_alignment(q_a,k_a,v_a,q_b,k_b,v_b, tolerance):
    if type(tolerance) not in (int,float) or not math.isfinite(tolerance) or not 0 <= tolerance <= 1:
        raise ValueError('invalid tolerance')
    a = attention(q_a,k_a,v_a)
    b = attention(q_b,k_b,v_b)
    if a.shape != b.shape: raise ValueError('output shape mismatch')
    rmse = float(np.sqrt(np.mean((a-b)**2)))
    return {'rmse': rmse, 'aligned': rmse <= tolerance}

# 038: safe commutative normalization, verified for the concrete expression.
COMMUTATIVE = frozenset(('ADD','MUL','EQ','AND'))
def normalize(expr):
    original = strict_import(canonical_wire(expr))
    def visit(node):
        op = node[0]
        if op in ('INT','BOOL'): return list(node)
        children = [visit(c) for c in node[1:]]
        if op in COMMUTATIVE: children.sort(key=encode)
        return [op, *children]
    candidate = visit(original['expression'])
    result = strict_import(canonical_wire(candidate))
    if type(result['result']) is not type(original['result']) or result['result'] != original['result']:
        raise ValueError('rewrite disagreement')
    return result

# 039: authenticated, distinct-sender agreement for a fixed local expression.
class Consensus:
    def __init__(self, receiver, keys, quorum):
        if (type(receiver) is not str or not 1 <= len(receiver) <= 128
                or type(keys) is not dict or not 1 <= len(keys) <= 32
                or any(type(k) is not str or not 1 <= len(k) <= 128
                       or type(v) is not bytes or len(v) != 32 for k,v in keys.items())
                or len(set(keys.values())) != len(keys)
                or type(quorum) is not int or not 1 <= quorum <= len(keys)):
            raise ValueError('invalid local trust configuration')
        self.gateway = ReasoningGateway(receiver, keys, {(k,'REASON') for k in keys})
        self.quorum = quorum

    def check(self, expr, submissions, now):
        target = strict_import(canonical_wire(expr))
        if type(submissions) not in (tuple,list) or len(submissions) > 128 or type(now) is not int:
            raise ValueError('invalid batch')
        accepted = set()
        for item in submissions:
            if type(item) not in (tuple,list) or len(item) != 2: continue
            p,e = item
            if type(p) is not dict: continue
            try:
                if encode(p.get('expression')) != encode(target['expression']): continue
                if not verify_evidence(e,p.get('evidence_sha256'),target['expression']): continue
                result = self.gateway.validate(p,now)
            except (ValueError,TypeError,OverflowError,RecursionError): continue
            if result['status'] == 'VALIDATED_SIMULATION': accepted.add(p['sender'])
        return {'status':'QUORUM' if len(accepted)>=self.quorum else 'INSUFFICIENT',
                'senders': sorted(accepted), 'result':target['result'],
                'executionAuthorized':False}

# 040: compose transport recovery, normalization and evidence agreement.
def integrated_check(data, expected_digest, consensus, submissions, now):
    recovered = recover(data, expected_digest)
    normalized = normalize(recovered['expression'])
    agreement = consensus.check(recovered['expression'], submissions, now)
    return {'status':agreement['status'], 'expression':normalized['expression'],
            'result':normalized['result'], 'senders':agreement['senders'],
            'executionAuthorized':False}
````


## v0.5.0/TEST-RESULTS-v0.5.0.txt

````text
test_adapter (test_advanced.AdvancedTests.test_adapter) ... ok
test_adapter_reject (test_advanced.AdvancedTests.test_adapter_reject) ... ok
test_adapter_shape (test_advanced.AdvancedTests.test_adapter_shape) ... ok
test_attention (test_advanced.AdvancedTests.test_attention) ... ok
test_attention_bad (test_advanced.AdvancedTests.test_attention_bad) ... ok
test_attention_nonfinite (test_advanced.AdvancedTests.test_attention_nonfinite) ... ok
test_bandit (test_advanced.AdvancedTests.test_bandit) ... ok
test_bandit_budget (test_advanced.AdvancedTests.test_bandit_budget) ... ok
test_bandit_unexplored (test_advanced.AdvancedTests.test_bandit_unexplored) ... ok
test_bayes (test_advanced.AdvancedTests.test_bayes) ... ok
test_bayes_range (test_advanced.AdvancedTests.test_bayes_range) ... ok
test_bayes_zero (test_advanced.AdvancedTests.test_bayes_zero) ... ok
test_federation (test_advanced.AdvancedTests.test_federation) ... ok
test_federation_bad (test_advanced.AdvancedTests.test_federation_bad) ... ok
test_federation_route (test_advanced.AdvancedTests.test_federation_route) ... ok
test_finite (test_advanced.AdvancedTests.test_finite) ... ok
test_finite_budget (test_advanced.AdvancedTests.test_finite_budget) ... ok
test_fusion (test_advanced.AdvancedTests.test_fusion) ... ok
test_fusion_shape (test_advanced.AdvancedTests.test_fusion_shape) ... ok
test_fusion_weights (test_advanced.AdvancedTests.test_fusion_weights) ... ok
test_grammar (test_advanced.AdvancedTests.test_grammar) ... ok
test_grammar_bad (test_advanced.AdvancedTests.test_grammar_bad) ... ok
test_grammar_min (test_advanced.AdvancedTests.test_grammar_min) ... ok
test_instability (test_advanced.AdvancedTests.test_instability) ... ok
test_stability (test_advanced.AdvancedTests.test_stability) ... ok
test_stability_shape (test_advanced.AdvancedTests.test_stability_shape) ... ok
test_wire (test_advanced.AdvancedTests.test_wire) ... ok
test_wire_bool_literal (test_advanced.AdvancedTests.test_wire_bool_literal) ... ok
test_wire_mismatch (test_advanced.AdvancedTests.test_wire_mismatch) ... ok
test_wire_no_authority (test_advanced.AdvancedTests.test_wire_no_authority) ... ok
test_wire_version (test_advanced.AdvancedTests.test_wire_version) ... ok
test_anomaly_bad_threshold (test_integrity.IntegrityTests.test_anomaly_bad_threshold) ... ok
test_anomaly_boundary (test_integrity.IntegrityTests.test_anomaly_boundary) ... ok
test_anomaly_outlier (test_integrity.IntegrityTests.test_anomaly_outlier) ... ok
test_attention_identity (test_integrity.IntegrityTests.test_attention_identity) ... ok
test_attention_mismatch (test_integrity.IntegrityTests.test_attention_mismatch) ... ok
test_attention_rotation (test_integrity.IntegrityTests.test_attention_rotation) ... ok
test_attention_shape (test_integrity.IntegrityTests.test_attention_shape) ... ok
test_consensus_distinct_keys (test_integrity.IntegrityTests.test_consensus_distinct_keys) ... ok
test_consensus_duplicate (test_integrity.IntegrityTests.test_consensus_duplicate) ... ok
test_consensus_evidence (test_integrity.IntegrityTests.test_consensus_evidence) ... ok
test_consensus_expired (test_integrity.IntegrityTests.test_consensus_expired) ... ok
test_consensus_replay (test_integrity.IntegrityTests.test_consensus_replay) ... ok
test_consensus_tamper (test_integrity.IntegrityTests.test_consensus_tamper) ... ok
test_consensus_valid (test_integrity.IntegrityTests.test_consensus_valid) ... ok
test_consensus_wrong_claim (test_integrity.IntegrityTests.test_consensus_wrong_claim) ... ok
test_entropy_constant (test_integrity.IntegrityTests.test_entropy_constant) ... ok
test_entropy_invalid (test_integrity.IntegrityTests.test_entropy_invalid) ... ok
test_entropy_uniform (test_integrity.IntegrityTests.test_entropy_uniform) ... ok
test_integrated (test_integrity.IntegrityTests.test_integrated) ... ok
test_integrated_bad_frame (test_integrity.IntegrityTests.test_integrated_bad_frame) ... ok
test_normalize (test_integrity.IntegrityTests.test_normalize) ... ok
test_normalize_idempotent (test_integrity.IntegrityTests.test_normalize_idempotent) ... ok
test_normalize_overflow (test_integrity.IntegrityTests.test_normalize_overflow) ... ok
test_normalize_sub (test_integrity.IntegrityTests.test_normalize_sub) ... ok
test_recover_all_distinct (test_integrity.IntegrityTests.test_recover_all_distinct) ... ok
test_recover_bad_pin (test_integrity.IntegrityTests.test_recover_bad_pin) ... ok
test_recover_clean (test_integrity.IntegrityTests.test_recover_clean) ... ok
test_recover_one_per_triple (test_integrity.IntegrityTests.test_recover_one_per_triple) ... ok
test_recover_truncated (test_integrity.IntegrityTests.test_recover_truncated) ... ok
test_recover_two_corrupt (test_integrity.IntegrityTests.test_recover_two_corrupt) ... ok
test_accept (test_neuralese.GatewayTests.test_accept) ... ok
test_bad_mac (test_neuralese.GatewayTests.test_bad_mac) ... ok
test_duplicate_sender (test_neuralese.GatewayTests.test_duplicate_sender) ... ok
test_expiry (test_neuralese.GatewayTests.test_expiry) ... ok
test_false_proposition_is_not_true (test_neuralese.GatewayTests.test_false_proposition_is_not_true) ... ok
test_ledger_tamper (test_neuralese.GatewayTests.test_ledger_tamper) ... ok
test_missing_evidence (test_neuralese.GatewayTests.test_missing_evidence) ... ok
test_policy (test_neuralese.GatewayTests.test_policy) ... ok
test_quorum (test_neuralese.GatewayTests.test_quorum) ... ok
test_restart_replay (test_neuralese.GatewayTests.test_restart_replay) ... ok
test_tamper_evidence (test_neuralese.GatewayTests.test_tamper_evidence) ... ok
test_wrong_proposition (test_neuralese.GatewayTests.test_wrong_proposition) ... ok
test_alignment (test_neuralese.NeuralTests.test_alignment) ... ok
test_alignment_nan (test_neuralese.NeuralTests.test_alignment_nan) ... ok
test_alignment_rank (test_neuralese.NeuralTests.test_alignment_rank) ... ok
test_codebook (test_neuralese.NeuralTests.test_codebook) ... ok
test_codebook_invalid (test_neuralese.NeuralTests.test_codebook_invalid) ... ok
test_compression (test_neuralese.NeuralTests.test_compression) ... ok
test_embedding_deterministic (test_neuralese.NeuralTests.test_embedding_deterministic) ... ok
test_embedding_invalid (test_neuralese.NeuralTests.test_embedding_invalid) ... ok
test_embedding_shape (test_neuralese.NeuralTests.test_embedding_shape) ... ok
test_evidence (test_neuralese.NeuralTests.test_evidence) ... ok
test_evidence_type (test_neuralese.NeuralTests.test_evidence_type) ... ok
test_evidence_wrong_expression (test_neuralese.NeuralTests.test_evidence_wrong_expression) ... ok
test_false_evidence (test_neuralese.NeuralTests.test_false_evidence) ... ok
test_independent_operations (test_neuralese.NeuralTests.test_independent_operations) ... ok
test_independent_overflow (test_neuralese.NeuralTests.test_independent_overflow) ... ok
test_noncanonical (test_neuralese.NeuralTests.test_noncanonical) ... ok
test_oversized (test_neuralese.NeuralTests.test_oversized) ... ok
test_quant_bad_code (test_neuralese.NeuralTests.test_quant_bad_code) ... ok
test_quant_error (test_neuralese.NeuralTests.test_quant_error) ... ok
test_quant_nan (test_neuralese.NeuralTests.test_quant_nan) ... ok
test_quant_zero (test_neuralese.NeuralTests.test_quant_zero) ... ok
test_random_differential (test_neuralese.NeuralTests.test_random_differential) ... ok
test_signed_limits (test_neuralese.NeuralTests.test_signed_limits) ... ok
test_truncated (test_neuralese.NeuralTests.test_truncated) ... ok
test_varint_bound (test_neuralese.NeuralTests.test_varint_bound) ... ok
test_alignment (test_protocol.ProtocolTests.test_alignment) ... ok
test_expired (test_protocol.ProtocolTests.test_expired) ... ok
test_future (test_protocol.ProtocolTests.test_future) ... ok
test_ledger (test_protocol.ProtocolTests.test_ledger) ... ok
test_nan (test_protocol.ProtocolTests.test_nan) ... ok
test_nonce (test_protocol.ProtocolTests.test_nonce) ... ok
test_policy (test_protocol.ProtocolTests.test_policy) ... ok
test_replay (test_protocol.ProtocolTests.test_replay) ... ok
test_route (test_protocol.ProtocolTests.test_route) ... ok
test_schema (test_protocol.ProtocolTests.test_schema) ... ok
test_signed_mismatch (test_protocol.ProtocolTests.test_signed_mismatch) ... ok
test_tamper (test_protocol.ProtocolTests.test_tamper) ... ok
test_ttl (test_protocol.ProtocolTests.test_ttl) ... ok
test_unknown (test_protocol.ProtocolTests.test_unknown) ... ok
test_valid (test_protocol.ProtocolTests.test_valid) ... ok
test_vector (test_protocol.ProtocolTests.test_vector) ... ok
test_confidence (test_reasoning.GatewayTests.test_confidence) ... ok
test_evidence (test_reasoning.GatewayTests.test_evidence) ... ok
test_evidence_reference (test_reasoning.GatewayTests.test_evidence_reference) ... ok
test_expired (test_reasoning.GatewayTests.test_expired) ... ok
test_false_is_not_invalid (test_reasoning.GatewayTests.test_false_is_not_invalid) ... ok
test_format (test_reasoning.GatewayTests.test_format) ... ok
test_future (test_reasoning.GatewayTests.test_future) ... ok
test_grammar (test_reasoning.GatewayTests.test_grammar) ... ok
test_ledger (test_reasoning.GatewayTests.test_ledger) ... ok
test_no_alias (test_reasoning.GatewayTests.test_no_alias) ... ok
test_ok (test_reasoning.GatewayTests.test_ok) ... ok
test_policy (test_reasoning.GatewayTests.test_policy) ... ok
test_replay (test_reasoning.GatewayTests.test_replay) ... ok
test_route (test_reasoning.GatewayTests.test_route) ... ok
test_schema (test_reasoning.GatewayTests.test_schema) ... ok
test_signed_mismatch (test_reasoning.GatewayTests.test_signed_mismatch) ... ok
test_tamper (test_reasoning.GatewayTests.test_tamper) ... ok
test_time (test_reasoning.GatewayTests.test_time) ... ok
test_unknown (test_reasoning.GatewayTests.test_unknown) ... ok
test_arity (test_reasoning.GrammarTests.test_arity) ... ok
test_bool_range (test_reasoning.GrammarTests.test_bool_range) ... ok
test_boolean_literal (test_reasoning.GrammarTests.test_boolean_literal) ... ok
test_depth (test_reasoning.GrammarTests.test_depth) ... ok
test_evaluate (test_reasoning.GrammarTests.test_evaluate) ... ok
test_false (test_reasoning.GrammarTests.test_false) ... ok
test_length (test_reasoning.GrammarTests.test_length) ... ok
test_literal_bound (test_reasoning.GrammarTests.test_literal_bound) ... ok
test_logic (test_reasoning.GrammarTests.test_logic) ... ok
test_mul (test_reasoning.GrammarTests.test_mul) ... ok
test_overflow (test_reasoning.GrammarTests.test_overflow) ... ok
test_roundtrip (test_reasoning.GrammarTests.test_roundtrip) ... ok
test_sub (test_reasoning.GrammarTests.test_sub) ... ok
test_token_bool (test_reasoning.GrammarTests.test_token_bool) ... ok
test_tokens (test_reasoning.GrammarTests.test_tokens) ... ok
test_trailing (test_reasoning.GrammarTests.test_trailing) ... ok
test_truncated (test_reasoning.GrammarTests.test_truncated) ... ok
test_type (test_reasoning.GrammarTests.test_type) ... ok
test_unknown (test_reasoning.GrammarTests.test_unknown) ... ok
test_bad_dimension (test_robustness.RobustnessTests.test_bad_dimension) ... ok
test_boolean_rejected (test_robustness.RobustnessTests.test_boolean_rejected) ... ok
test_budget (test_robustness.RobustnessTests.test_budget) ... ok
test_certified (test_robustness.RobustnessTests.test_certified) ... ok
test_duplicate_center (test_robustness.RobustnessTests.test_duplicate_center) ... ok
test_exhaustive_agrees (test_robustness.RobustnessTests.test_exhaustive_agrees) ... ok
test_exhaustive_witness (test_robustness.RobustnessTests.test_exhaustive_witness) ... ok
test_float_rejected (test_robustness.RobustnessTests.test_float_rejected) ... ok
test_negative_coordinates (test_robustness.RobustnessTests.test_negative_coordinates) ... ok
test_radius_rejected (test_robustness.RobustnessTests.test_radius_rejected) ... ok
test_tie_boundary (test_robustness.RobustnessTests.test_tie_boundary) ... ok
test_wire_bad_encoding (test_robustness.RobustnessTests.test_wire_bad_encoding) ... ok
test_wire_budget (test_robustness.RobustnessTests.test_wire_budget) ... ok
test_wire_deep (test_robustness.RobustnessTests.test_wire_deep) ... ok
test_wire_duplicate (test_robustness.RobustnessTests.test_wire_duplicate) ... ok
test_wire_mismatch (test_robustness.RobustnessTests.test_wire_mismatch) ... ok
test_wire_no_authority (test_robustness.RobustnessTests.test_wire_no_authority) ... ok
test_wire_nonfinite (test_robustness.RobustnessTests.test_wire_nonfinite) ... ok
test_wire_round_trip (test_robustness.RobustnessTests.test_wire_round_trip) ... ok
test_wire_whitespace (test_robustness.RobustnessTests.test_wire_whitespace) ... ok

----------------------------------------------------------------------
Ran 172 tests in 0.230s

OK
````


## v0.5.0/BENCHMARK-v0.5.0.json

````json
{
  "canonical_bytes": 126,
  "encoded_bytes": 378,
  "executionAuthorized": false,
  "normalization_checks": 2209,
  "same_bit_double_rejected": 1008,
  "single_bit_recovered": 3024,
  "synthetic_attention_rmse": 1.4126451181135155e-16
}
````


## v0.5.0/README-v0.5.0.md

````text
# JS-NIP-001 v0.5.0 — JShackleford research extension
Offline additive extension to v0.4.1, modules JS-034–040. No inherited files changed.

`integrity.py`: exact nearest-center anomaly score; repetition-3 transport with an independently trusted SHA-256 pin; empirical Shannon symbol entropy; shared-basis attention comparison; commutative normalization verified for concrete bounded expressions; authenticated distinct-sender evidence quorum; integrated local pipeline. All outputs lack external execution authority.

Run `python -m unittest discover -v` and `python benchmark_v5.py` from this directory after installing requirements. Verify `sha256sum -c SHA256SUMS-v0.5.0`.

Limits: repetition triples triple wire size; only guaranteed to correct one corrupted byte per aligned triple, not insertion/deletion errors. Digest must arrive through a trusted channel. Entropy is descriptive; anomaly thresholds are externally selected, not calibrated. Attention results are synthetic and assume shared feature basis. Normalization is restricted to existing grammar, not learned grammar generation or formal proof. Consensus relies on pre-provisioned distinct symmetric keys, local caller-supplied time and in-memory replay tracking (not restart-safe); quorum is not independent scientific truth or distributed fault tolerance. No production, network, GitHub or database changes. No real model interoperability claim.
````


## v0.6.0/federation.py

````python
"""JS-041–070: bounded offline research primitives, not production infrastructure."""
import hashlib
import hmac
import math
import struct
import secrets
from collections import Counter
import numpy as np
from grammar import encode, decode, evaluate, OPS
from neuralese import compress, decompress, independent_evaluate
from robustness import canonical_wire, strict_import, certify_symbol
from integrity import normalize
from protocol import canonical, sign


def sha(raw):
    if type(raw) is not bytes: raise ValueError('bytes required')
    return hashlib.sha256(raw).hexdigest()


def require_digest(value):
    if type(value) is not str or len(value)!=64 or any(c not in '0123456789abcdef' for c in value):
        raise ValueError('invalid digest')
    return value

# 041: bounded causal scaled dot-product attention, a transformer primitive.
def causal_attention(q,k,v):
    q,k,v = (np.asarray(a,dtype=float) for a in (q,k,v))
    if any(a.ndim!=2 or not a.size or max(a.shape)>256 or not np.isfinite(a).all() or np.max(np.abs(a))>1e6 for a in (q,k,v)):
        raise ValueError('matrix bounds')
    if q.shape!=k.shape or len(v)!=len(k): raise ValueError('shape')
    scores=q@k.T / math.sqrt(q.shape[1])
    scores=np.where(np.tri(len(q),dtype=bool),scores,-np.inf)
    w=np.exp(scores-scores.max(axis=1,keepdims=True))
    return (w/w.sum(axis=1,keepdims=True))@v

# 042: bounded content-addressed semantic memory; local, volatile.
class SemanticMemory:
    def __init__(self, capacity=128):
        if type(capacity) is not int or not 1<=capacity<=1024: raise ValueError('capacity')
        self.capacity=capacity; self._items={}
    def put(self,expr):
        raw=canonical_wire(expr); strict_import(raw); key=sha(raw)
        if key not in self._items and len(self._items)>=self.capacity: raise ValueError('memory full')
        self._items[key]=raw; return key
    def get(self,key):
        raw=self._items[require_digest(key)]
        if sha(raw)!=key: raise ValueError('memory corruption')
        return strict_import(raw)

# 043: exact typed result alignment, not equivalence of arbitrary functions.
def reasoning_alignment(a,b):
    x,y=(strict_import(canonical_wire(e)) for e in (a,b))
    return type(x['result']) is type(y['result']) and x['result']==y['result']

# 044: exact deduplicated corpus compression.
def pack_corpus(expressions):
    if type(expressions) is not list or not 1<=len(expressions)<=1024: raise ValueError('corpus size')
    records={}; order=[]
    for expr in expressions:
        strict_import(canonical_wire(expr)); data=compress(expr); key=sha(data)
        records[key]=data.hex(); order.append(key)
    return {'records':records,'order':order}


def unpack_corpus(pack):
    if type(pack) is not dict or set(pack)!={'records','order'}: raise ValueError('schema')
    records,order=pack['records'],pack['order']
    if type(records) is not dict or type(order) is not list or not 1<=len(order)<=1024 or not 1<=len(records)<=len(order): raise ValueError('size')
    if any(type(k) is not str for k in order) or set(order)!=set(records): raise ValueError('references')
    out={}
    for key,value in records.items():
        require_digest(key)
        if type(value) is not str or not 2<=len(value)<=1280: raise ValueError('record size')
        data=bytes.fromhex(value)
        if data.hex()!=value or sha(data)!=key: raise ValueError('record integrity')
        out[key]=decompress(data); strict_import(canonical_wire(out[key]))
    return [decode(encode(out[k])) for k in order]

# 045: fully parenthesized human-readable rendering.
def interpret(expr):
    encode(expr)
    ops={'ADD':'+','SUB':'-','MUL':'*','EQ':'=','LT':'<','AND':'AND'}
    def visit(e):
        if e[0]=='INT': return str(e[1])
        if e[0]=='BOOL': return 'TRUE' if e[1] else 'FALSE'
        if e[0]=='NOT': return '(NOT '+visit(e[1])+')'
        return '('+visit(e[1])+' '+ops[e[0]]+' '+visit(e[2])+')'
    return visit(expr)

# 046: postorder computational proof trace for a closed expression.
def proof_trace(expr):
    strict_import(canonical_wire(expr)); steps=[]
    def visit(e):
        children=[visit(x) for x in e[1:]] if e[0] not in ('INT','BOOL') else []
        i=len(steps); steps.append({'op':e[0],'children':children,'literal':e[1] if not children else None,'result':evaluate(e)})
        return i
    visit(expr); return steps

# 047: independently check local inference steps and the exact target tree.
def verify_trace(expr,steps):
    try:
        target=encode(expr)
        if type(steps) is not list or not 1<=len(steps)<=128: return False
        nodes=[]; values=[]
        for i,s in enumerate(steps):
            if type(s) is not dict or set(s)!={'op','children','literal','result'}: return False
            op,children,lit,res=(s[k] for k in ('op','children','literal','result'))
            if type(op) is not str or op not in OPS or type(children) is not list: return False
            if op in ('INT','BOOL'):
                if children: return False
                node=[op,lit]
            else:
                if lit is not None or len(children)!=len(OPS[op][1]) or any(type(j) is not int or not 0<=j<i for j in children): return False
                node=[op,*[nodes[j] for j in children]]
            # encode bounds the expanded tree before evaluation.
            tokens=encode(node); val=independent_evaluate(tokens)
            if type(res) is not type(val) or res!=val: return False
            nodes.append(node); values.append(val)
        # Every step must be reachable from root; no extraneous evidence.
        reachable=set(); pending=[len(steps)-1]
        while pending:
            j=pending.pop()
            if j not in reachable: reachable.add(j); pending.extend(steps[j]['children'])
        return len(reachable)==len(steps) and encode(nodes[-1])==target
    except (ValueError,TypeError,KeyError,RecursionError,OverflowError): return False

# 048: canonical normalized semantic snapshot (syntactic normalization only).
def semantic_snapshot(expr):
    return sha(canonical_wire(normalize(expr)['expression']))

# 049: differential corpus interoperability test.
def interoperability(expressions):
    packed=pack_corpus(expressions); restored=unpack_corpus(packed)
    return {'cases':len(expressions),'passed':sum(encode(a)==encode(b) and verify_trace(b,proof_trace(a)) for a,b in zip(expressions,restored))}

# 050: local research operating facade.
def local_engine(expr):
    validated=strict_import(canonical_wire(expr)); trace=proof_trace(expr)
    if not verify_trace(expr,trace): raise ValueError('proof mismatch')
    return {**validated,'human':interpret(expr),'snapshot':semantic_snapshot(expr),'proof':trace,'executionAuthorized':False}

# 051: version selection, ordered by local preference; never silently downgrade.
def negotiate(preferred, remote, allowed):
    for seq in (preferred,remote,allowed):
        if type(seq) not in (list,tuple) or len(seq)>32 or any(type(x) is not str or not 1<=len(x)<=64 for x in seq): raise ValueError('version list')
    return next((x for x in preferred if x in remote and x in allowed),None)

# 052: length-delimited compact frame, with no trailing bytes.
MAGIC=b'JNP6'
def pack_frame(expr):
    strict_import(canonical_wire(expr)); data=compress(expr)
    return MAGIC+struct.pack('>H',len(data))+data

def unpack_frame(raw):
    if type(raw) is not bytes or not 7<=len(raw)<=646 or raw[:4]!=MAGIC or int.from_bytes(raw[4:6],'big')!=len(raw)-6: raise ValueError('frame')
    expr=decompress(raw[6:]); strict_import(canonical_wire(expr)); return expr

# 053: chunk bounded frame into numbered integrity records.
def chunk_frame(raw,size=32):
    if type(raw) is not bytes or not 1<=len(raw)<=646 or type(size) is not int or not 1<=size<=646: raise ValueError('chunk bounds')
    parts=[raw[i:i+size] for i in range(0,len(raw),size)]
    return [{'index':i,'total':len(parts),'data':p,'sha256':sha(p)} for i,p in enumerate(parts)]

# 054: reassemble, rejecting missing/duplicate chunks and wrong pinned hash.
def assemble(chunks,expected):
    require_digest(expected)
    if type(chunks) is not list or not 1<=len(chunks)<=646: raise ValueError('chunks')
    parts={}; length=0
    for c in chunks:
        if type(c) is not dict or set(c)!={'index','total','data','sha256'}: raise ValueError('chunk schema')
        i=c['index']; p=c['data']
        if type(i) is not int or not 0<=i<len(chunks) or i in parts or type(c['total']) is not int or c['total']!=len(chunks) or type(p) is not bytes or not 1<=len(p)<=646 or sha(p)!=c['sha256']: raise ValueError('chunk integrity')
        length+=len(p)
        if length>646: raise ValueError('length')
        parts[i]=p
    raw=b''.join(parts[i] for i in range(len(parts)))
    if not hmac.compare_digest(sha(raw),expected): raise ValueError('frame digest')
    return raw

# 055: exhaustive single-bit perturbation generator for a bounded payload.
def bit_flips(raw):
    if type(raw) is not bytes or not 1<=len(raw)<=646: raise ValueError('size')
    for i in range(len(raw)):
        for b in range(8): yield raw[:i]+bytes([raw[i]^(1<<b)])+raw[i+1:]

# 056: exact Hamming distance.
def bit_distance(a,b):
    if type(a) is not bytes or type(b) is not bytes or len(a)!=len(b) or len(a)>646: raise ValueError('shape')
    return sum((x^y).bit_count() for x,y in zip(a,b))

# 057: pin integer symbol codebook identity including order and dimensions.
def codebook_digest(centers):
    from robustness import _inputs
    if type(centers) not in (list,tuple) or not centers: raise ValueError('codebook')
    _,c=_inputs(centers[0],centers,0)
    return sha(canonical(c))

# 058: exact symbol robustness plus pinned codebook identity.
def certified_decode(point,centers,radius,expected):
    if codebook_digest(centers)!=require_digest(expected): raise ValueError('codebook mismatch')
    r=certify_symbol(point,centers,radius)
    return r['symbol'] if r['certified'] else None

# 059: Brier score for binary forecasts (not a calibration guarantee).
def brier(probabilities, outcomes):
    if type(probabilities) not in (list,tuple) or type(outcomes) not in (list,tuple) or not 1<=len(probabilities)==len(outcomes)<=4096: raise ValueError('size')
    if any(type(p) not in (int,float) or not 0<=p<=1 for p in probabilities) or any(type(y) is not int or y not in (0,1) for y in outcomes): raise ValueError('values')
    return math.fsum((p-y)**2 for p,y in zip(probabilities,outcomes))/len(outcomes)

# 060: confidence-based abstention, probabilities supplied externally.
def abstain(probabilities,threshold):
    if type(probabilities) not in (list,tuple) or not 2<=len(probabilities)<=128 or any(type(p) not in (int,float) or not 0<=p<=1 for p in probabilities) or not math.isclose(math.fsum(probabilities),1,abs_tol=1e-12,rel_tol=0) or type(threshold) not in (int,float) or not 0.5<=threshold<=1: raise ValueError('probabilities')
    best=max(probabilities)
    return probabilities.index(best) if best>=threshold and probabilities.count(best)==1 else None

# 061: create evidence manifest for bounded in-memory blobs.
def manifest(blobs):
    if type(blobs) is not dict or not 1<=len(blobs)<=128 or any(type(k) is not str or not 1<=len(k)<=128 or type(v) is not bytes or len(v)>65536 for k,v in blobs.items()): raise ValueError('manifest input')
    return {k:{'sha256':sha(v),'length':len(v)} for k,v in sorted(blobs.items())}

# 062: verify against an independently trusted manifest digest.
def verify_manifest(blobs,claimed,expected):
    try:
        actual=manifest(blobs)
        return canonical(actual)==canonical(claimed) and sha(canonical(actual))==require_digest(expected)
    except (ValueError,TypeError,OverflowError,RecursionError): return False

# 063: immutable-by-convention explicit allowlist for local session context.
def policy_allows(grants,sender,receiver,purpose):
    if any(type(x) is not str or not 1<=len(x)<=128 for x in (sender,receiver,purpose)): return False
    return (sender,receiver,purpose) in grants

# 064: authenticated frame binding session, route, counter and purpose.
def signed_frame(expr,key,sender,receiver,session,sequence):
    if type(key) is not bytes or len(key)!=32 or any(type(x) is not str or not 1<=len(x)<=128 for x in (sender,receiver,session)) or type(sequence) is not int or not 0<=sequence<2**63: raise ValueError('context')
    raw=pack_frame(expr)
    body={'version':'JNP6','sender':sender,'receiver':receiver,'session':session,'sequence':sequence,'purpose':'VERIFY','frame':raw.hex()}
    return {**body,'mac':sign(body,key)}

# 065: local strict sequence gate; new session IDs must be fresh, state volatile.
class SessionGate:
    def __init__(self,sender,receiver,key):
        if type(key) is not bytes or len(key)!=32 or any(type(x) is not str or not 1<=len(x)<=128 for x in (sender,receiver)): raise ValueError('session')
        self.sender=sender; self.receiver=receiver; self._key=key; self.session=secrets.token_hex(16); self.next=0
    def accept(self,p):
        fields={'version','sender','receiver','session','sequence','purpose','frame','mac'}
        if type(p) is not dict or set(p)!=fields: raise ValueError('schema')
        if any(type(p[k]) is not str or not 1<=len(p[k])<=1292 for k in fields-{'sequence'}): raise ValueError('field')
        if p['version']!='JNP6' or p['session']!=self.session or p['sender']!=self.sender or p['receiver']!=self.receiver or p['purpose']!='VERIFY' or type(p['sequence']) is not int or p['sequence']!=self.next or self.next>=2**63: raise ValueError('context/replay')
        if not hmac.compare_digest(require_digest(p['mac']),sign({k:v for k,v in p.items() if k!='mac'},self._key)): raise ValueError('authentication')
        raw=bytes.fromhex(p['frame'])
        if raw.hex()!=p['frame']: raise ValueError('noncanonical frame')
        result=local_engine(unpack_frame(raw)); self.next+=1; return result

# 066: ordered transcript checkpoint, domain separated.
def checkpoint(packets):
    if type(packets) is not list or len(packets)>1024: raise ValueError('transcript size')
    tip=sha(b'JNP6 transcript v1')
    for p in packets:
        raw=canonical(p)
        if len(raw)>4096: raise ValueError('packet size')
        tip=sha(bytes.fromhex(tip)+hashlib.sha256(raw).digest())
    return {'count':len(packets),'tip':tip}

# 067: pinned transcript verification (does not authenticate packets).
def verify_checkpoint(packets,pinned):
    try: return canonical(checkpoint(packets))==canonical(pinned)
    except (ValueError,TypeError,RecursionError,OverflowError): return False

# 068: actual byte accounting, not a throughput claim.
def transport_metrics(expr):
    raw=canonical_wire(expr); frame=pack_frame(expr)
    return {'canonical_bytes':len(raw),'frame_bytes':len(frame),'reduction':1-len(frame)/len(raw)}

# 069: local authenticated end-to-end processing with transport verification.
def exchange(expr,gate,key):
    p=signed_frame(expr,key,gate.sender,gate.receiver,gate.session,gate.next)
    raw=bytes.fromhex(p['frame']); restored=assemble(list(reversed(chunk_frame(raw))),sha(raw))
    if restored!=raw: raise ValueError('transport disagreement')
    result=gate.accept(p)
    return {'result':result,'checkpoint':checkpoint([p]),'metrics':transport_metrics(expr),'executionAuthorized':False}

# 070: deterministic human-readable summary of verified local expression.
def research_report(expr):
    r=local_engine(expr)
    return {'status':'VERIFIED_LOCAL_EXPRESSION','expression':r['human'],'result':r['result'],'snapshot':r['snapshot'],'metrics':transport_metrics(expr),'executionAuthorized':False}
````


## v0.6.0/test_federation.py

````python
import unittest
import copy
import numpy as np
from federation import *

E=['EQ',['ADD',['INT',2],['INT',3]],['INT',5]]
F=['INT',1]
K=b'k'*32

class Modules(unittest.TestCase):
    def test_041(self):
        self.assertTrue(np.allclose(causal_attention([[0],[0]],[[0],[0]],[[2],[8]]),[[2],[5]]))
        with self.assertRaises(ValueError): causal_attention([[float('nan')]],[[0]],[[0]])
    def test_042(self):
        m=SemanticMemory(1); key=m.put(E); self.assertTrue(m.get(key)['result']); self.assertEqual(m.put(E),key)
        with self.assertRaises(ValueError): m.put(F)
        m._items[key]=b'x'
        with self.assertRaises(ValueError): m.get(key)
    def test_043(self):
        self.assertFalse(reasoning_alignment(E,F)); self.assertTrue(reasoning_alignment(E,['BOOL',1]))
    def test_044(self):
        p=pack_corpus([E,F,E]); self.assertEqual(len(p['records']),2); self.assertEqual(unpack_corpus(p),[E,F,E])
        p['records'][p['order'][0]]='00'
        with self.assertRaises(ValueError): unpack_corpus(p)
    def test_045(self): self.assertEqual(interpret(E),'((2 + 3) = 5)')
    def test_046(self): self.assertEqual(proof_trace(E)[-1]['result'],True)
    def test_047(self):
        t=proof_trace(E); self.assertTrue(verify_trace(E,t)); t[-1]['result']=1; self.assertFalse(verify_trace(E,t))
    def test_048(self):
        self.assertEqual(semantic_snapshot(['ADD',['INT',1],['INT',2]]),semantic_snapshot(['ADD',['INT',2],['INT',1]]))
    def test_049(self): self.assertEqual(interoperability([E,F]),{'cases':2,'passed':2})
    def test_050(self): self.assertFalse(local_engine(E)['executionAuthorized'])
    def test_051(self):
        self.assertEqual(negotiate(['2','1'],['1'],['2']),None); self.assertEqual(negotiate(['2','1'],['1','2'],['1','2']),'2')
    def test_052(self):
        self.assertEqual(unpack_frame(pack_frame(E)),E)
        with self.assertRaises(ValueError): unpack_frame(pack_frame(E)+b'x')
    def test_053(self): self.assertEqual(len(chunk_frame(b'abcde',2)),3)
    def test_054(self):
        r=pack_frame(E); c=chunk_frame(r,2); self.assertEqual(assemble(c[::-1],sha(r)),r)
        with self.assertRaises(ValueError): assemble(c[:-1]+[c[0]],sha(r))
    def test_055(self): self.assertEqual(len(set(bit_flips(b'ab'))),16)
    def test_056(self): self.assertEqual(bit_distance(b'\0',b'\xff'),8)
    def test_057(self): self.assertNotEqual(codebook_digest([[0],[1]]),codebook_digest([[1],[0]]))
    def test_058(self):
        c=[[0],[10]]; d=codebook_digest(c); self.assertEqual(certified_decode([0],c,4,d),0); self.assertIsNone(certified_decode([0],c,5,d))
    def test_059(self):
        self.assertEqual(brier([0,1],[0,1]),0); self.assertEqual(brier([0,1],[1,0]),1)
        with self.assertRaises(ValueError): brier([float('nan')],[1])
    def test_060(self): self.assertEqual(abstain([.9,.1],.8),0); self.assertIsNone(abstain([.5,.5],.5))
    def test_061(self): self.assertEqual(manifest({'a':b'x'})['a']['length'],1)
    def test_062(self):
        b={'a':b'x'}; m=manifest(b); d=sha(canonical(m)); self.assertTrue(verify_manifest(b,m,d)); self.assertFalse(verify_manifest({'a':b'y'},m,d))
    def test_063(self): self.assertTrue(policy_allows({('a','b','VERIFY')},'a','b','VERIFY')); self.assertFalse(policy_allows(set(),'a','b','VERIFY'))
    def test_064(self): self.assertEqual(signed_frame(E,K,'a','b','s',0)['purpose'],'VERIFY')
    def test_065(self):
        g=SessionGate('a','b',K); p=signed_frame(E,K,'a','b',g.session,0); self.assertTrue(g.accept(p)['result'])
        with self.assertRaises(ValueError): g.accept(p)
        with self.assertRaises(ValueError): SessionGate('a','b',K).accept(p)
    def test_066(self): self.assertNotEqual(checkpoint([{'a':1},{'a':2}]),checkpoint([{'a':2},{'a':1}]))
    def test_067(self): self.assertTrue(verify_checkpoint([],checkpoint([]))); self.assertFalse(verify_checkpoint([{}],checkpoint([])))
    def test_068(self): self.assertEqual(transport_metrics(E)['frame_bytes'],len(pack_frame(E)))
    def test_069(self):
        g=SessionGate('a','b',K); r=exchange(E,g,K); self.assertTrue(r['result']['result']); self.assertEqual(g.next,1)
    def test_070(self): self.assertEqual(research_report(E)['status'],'VERIFIED_LOCAL_EXPRESSION')
    def test_proof_wrong_tree(self): self.assertFalse(verify_trace(['BOOL',1],proof_trace(E)))
    def test_proof_extraneous(self): self.assertFalse(verify_trace(E,[proof_trace(F)[0]]+proof_trace(E)))
    def test_proof_cycle(self):
        t=proof_trace(E); t[-1]['children']=[len(t)-1,0]; self.assertFalse(verify_trace(E,t))
    def test_wrong_mac_no_consumption(self):
        g=SessionGate('a','b',K); p=signed_frame(E,b'z'*32,'a','b',g.session,0)
        with self.assertRaises(ValueError): g.accept(p)
        self.assertEqual(g.next,0)
    def test_wrong_sequence(self):
        g=SessionGate('a','b',K)
        with self.assertRaises(ValueError): g.accept(signed_frame(E,K,'a','b',g.session,1))
    def test_wrong_route(self):
        g=SessionGate('a','b',K)
        with self.assertRaises(ValueError): g.accept(signed_frame(E,K,'a','c',g.session,0))
    def test_bad_chunk_pin(self):
        with self.assertRaises(ValueError): assemble(chunk_frame(b'abc'),sha(b'abd'))
    def test_bad_codebook(self):
        with self.assertRaises(ValueError): certified_decode([0],[[0],[10]],0,sha(b'x'))
    def test_corrupt_frame(self):
        r=pack_frame(E)
        for changed in bit_flips(r):
            with self.assertRaises(ValueError): assemble(chunk_frame(changed),sha(r))
    def test_bounds(self):
        with self.assertRaises(ValueError): pack_corpus([])
        with self.assertRaises(ValueError): causal_attention(np.zeros((257,1)),np.zeros((257,1)),np.zeros((257,1)))
````


## v0.6.0/TEST-RESULTS-v0.6.0.txt

````text
test_adapter (test_advanced.AdvancedTests.test_adapter) ... ok
test_adapter_reject (test_advanced.AdvancedTests.test_adapter_reject) ... ok
test_adapter_shape (test_advanced.AdvancedTests.test_adapter_shape) ... ok
test_attention (test_advanced.AdvancedTests.test_attention) ... ok
test_attention_bad (test_advanced.AdvancedTests.test_attention_bad) ... ok
test_attention_nonfinite (test_advanced.AdvancedTests.test_attention_nonfinite) ... ok
test_bandit (test_advanced.AdvancedTests.test_bandit) ... ok
test_bandit_budget (test_advanced.AdvancedTests.test_bandit_budget) ... ok
test_bandit_unexplored (test_advanced.AdvancedTests.test_bandit_unexplored) ... ok
test_bayes (test_advanced.AdvancedTests.test_bayes) ... ok
test_bayes_range (test_advanced.AdvancedTests.test_bayes_range) ... ok
test_bayes_zero (test_advanced.AdvancedTests.test_bayes_zero) ... ok
test_federation (test_advanced.AdvancedTests.test_federation) ... ok
test_federation_bad (test_advanced.AdvancedTests.test_federation_bad) ... ok
test_federation_route (test_advanced.AdvancedTests.test_federation_route) ... ok
test_finite (test_advanced.AdvancedTests.test_finite) ... ok
test_finite_budget (test_advanced.AdvancedTests.test_finite_budget) ... ok
test_fusion (test_advanced.AdvancedTests.test_fusion) ... ok
test_fusion_shape (test_advanced.AdvancedTests.test_fusion_shape) ... ok
test_fusion_weights (test_advanced.AdvancedTests.test_fusion_weights) ... ok
test_grammar (test_advanced.AdvancedTests.test_grammar) ... ok
test_grammar_bad (test_advanced.AdvancedTests.test_grammar_bad) ... ok
test_grammar_min (test_advanced.AdvancedTests.test_grammar_min) ... ok
test_instability (test_advanced.AdvancedTests.test_instability) ... ok
test_stability (test_advanced.AdvancedTests.test_stability) ... ok
test_stability_shape (test_advanced.AdvancedTests.test_stability_shape) ... ok
test_wire (test_advanced.AdvancedTests.test_wire) ... ok
test_wire_bool_literal (test_advanced.AdvancedTests.test_wire_bool_literal) ... ok
test_wire_mismatch (test_advanced.AdvancedTests.test_wire_mismatch) ... ok
test_wire_no_authority (test_advanced.AdvancedTests.test_wire_no_authority) ... ok
test_wire_version (test_advanced.AdvancedTests.test_wire_version) ... ok
test_041 (test_federation.Modules.test_041) ... ok
test_042 (test_federation.Modules.test_042) ... ok
test_043 (test_federation.Modules.test_043) ... ok
test_044 (test_federation.Modules.test_044) ... ok
test_045 (test_federation.Modules.test_045) ... ok
test_046 (test_federation.Modules.test_046) ... ok
test_047 (test_federation.Modules.test_047) ... ok
test_048 (test_federation.Modules.test_048) ... ok
test_049 (test_federation.Modules.test_049) ... ok
test_050 (test_federation.Modules.test_050) ... ok
test_051 (test_federation.Modules.test_051) ... ok
test_052 (test_federation.Modules.test_052) ... ok
test_053 (test_federation.Modules.test_053) ... ok
test_054 (test_federation.Modules.test_054) ... ok
test_055 (test_federation.Modules.test_055) ... ok
test_056 (test_federation.Modules.test_056) ... ok
test_057 (test_federation.Modules.test_057) ... ok
test_058 (test_federation.Modules.test_058) ... ok
test_059 (test_federation.Modules.test_059) ... ok
test_060 (test_federation.Modules.test_060) ... ok
test_061 (test_federation.Modules.test_061) ... ok
test_062 (test_federation.Modules.test_062) ... ok
test_063 (test_federation.Modules.test_063) ... ok
test_064 (test_federation.Modules.test_064) ... ok
test_065 (test_federation.Modules.test_065) ... ok
test_066 (test_federation.Modules.test_066) ... ok
test_067 (test_federation.Modules.test_067) ... ok
test_068 (test_federation.Modules.test_068) ... ok
test_069 (test_federation.Modules.test_069) ... ok
test_070 (test_federation.Modules.test_070) ... ok
test_bad_chunk_pin (test_federation.Modules.test_bad_chunk_pin) ... ok
test_bad_codebook (test_federation.Modules.test_bad_codebook) ... ok
test_bounds (test_federation.Modules.test_bounds) ... ok
test_corrupt_frame (test_federation.Modules.test_corrupt_frame) ... ok
test_proof_cycle (test_federation.Modules.test_proof_cycle) ... ok
test_proof_extraneous (test_federation.Modules.test_proof_extraneous) ... ok
test_proof_wrong_tree (test_federation.Modules.test_proof_wrong_tree) ... ok
test_wrong_mac_no_consumption (test_federation.Modules.test_wrong_mac_no_consumption) ... ok
test_wrong_route (test_federation.Modules.test_wrong_route) ... ok
test_wrong_sequence (test_federation.Modules.test_wrong_sequence) ... ok
test_anomaly_bad_threshold (test_integrity.IntegrityTests.test_anomaly_bad_threshold) ... ok
test_anomaly_boundary (test_integrity.IntegrityTests.test_anomaly_boundary) ... ok
test_anomaly_outlier (test_integrity.IntegrityTests.test_anomaly_outlier) ... ok
test_attention_identity (test_integrity.IntegrityTests.test_attention_identity) ... ok
test_attention_mismatch (test_integrity.IntegrityTests.test_attention_mismatch) ... ok
test_attention_rotation (test_integrity.IntegrityTests.test_attention_rotation) ... ok
test_attention_shape (test_integrity.IntegrityTests.test_attention_shape) ... ok
test_consensus_distinct_keys (test_integrity.IntegrityTests.test_consensus_distinct_keys) ... ok
test_consensus_duplicate (test_integrity.IntegrityTests.test_consensus_duplicate) ... ok
test_consensus_evidence (test_integrity.IntegrityTests.test_consensus_evidence) ... ok
test_consensus_expired (test_integrity.IntegrityTests.test_consensus_expired) ... ok
test_consensus_replay (test_integrity.IntegrityTests.test_consensus_replay) ... ok
test_consensus_tamper (test_integrity.IntegrityTests.test_consensus_tamper) ... ok
test_consensus_valid (test_integrity.IntegrityTests.test_consensus_valid) ... ok
test_consensus_wrong_claim (test_integrity.IntegrityTests.test_consensus_wrong_claim) ... ok
test_entropy_constant (test_integrity.IntegrityTests.test_entropy_constant) ... ok
test_entropy_invalid (test_integrity.IntegrityTests.test_entropy_invalid) ... ok
test_entropy_uniform (test_integrity.IntegrityTests.test_entropy_uniform) ... ok
test_integrated (test_integrity.IntegrityTests.test_integrated) ... ok
test_integrated_bad_frame (test_integrity.IntegrityTests.test_integrated_bad_frame) ... ok
test_normalize (test_integrity.IntegrityTests.test_normalize) ... ok
test_normalize_idempotent (test_integrity.IntegrityTests.test_normalize_idempotent) ... ok
test_normalize_overflow (test_integrity.IntegrityTests.test_normalize_overflow) ... ok
test_normalize_sub (test_integrity.IntegrityTests.test_normalize_sub) ... ok
test_recover_all_distinct (test_integrity.IntegrityTests.test_recover_all_distinct) ... ok
test_recover_bad_pin (test_integrity.IntegrityTests.test_recover_bad_pin) ... ok
test_recover_clean (test_integrity.IntegrityTests.test_recover_clean) ... ok
test_recover_one_per_triple (test_integrity.IntegrityTests.test_recover_one_per_triple) ... ok
test_recover_truncated (test_integrity.IntegrityTests.test_recover_truncated) ... ok
test_recover_two_corrupt (test_integrity.IntegrityTests.test_recover_two_corrupt) ... ok
test_accept (test_neuralese.GatewayTests.test_accept) ... ok
test_bad_mac (test_neuralese.GatewayTests.test_bad_mac) ... ok
test_duplicate_sender (test_neuralese.GatewayTests.test_duplicate_sender) ... ok
test_expiry (test_neuralese.GatewayTests.test_expiry) ... ok
test_false_proposition_is_not_true (test_neuralese.GatewayTests.test_false_proposition_is_not_true) ... ok
test_ledger_tamper (test_neuralese.GatewayTests.test_ledger_tamper) ... ok
test_missing_evidence (test_neuralese.GatewayTests.test_missing_evidence) ... ok
test_policy (test_neuralese.GatewayTests.test_policy) ... ok
test_quorum (test_neuralese.GatewayTests.test_quorum) ... ok
test_restart_replay (test_neuralese.GatewayTests.test_restart_replay) ... ok
test_tamper_evidence (test_neuralese.GatewayTests.test_tamper_evidence) ... ok
test_wrong_proposition (test_neuralese.GatewayTests.test_wrong_proposition) ... ok
test_alignment (test_neuralese.NeuralTests.test_alignment) ... ok
test_alignment_nan (test_neuralese.NeuralTests.test_alignment_nan) ... ok
test_alignment_rank (test_neuralese.NeuralTests.test_alignment_rank) ... ok
test_codebook (test_neuralese.NeuralTests.test_codebook) ... ok
test_codebook_invalid (test_neuralese.NeuralTests.test_codebook_invalid) ... ok
test_compression (test_neuralese.NeuralTests.test_compression) ... ok
test_embedding_deterministic (test_neuralese.NeuralTests.test_embedding_deterministic) ... ok
test_embedding_invalid (test_neuralese.NeuralTests.test_embedding_invalid) ... ok
test_embedding_shape (test_neuralese.NeuralTests.test_embedding_shape) ... ok
test_evidence (test_neuralese.NeuralTests.test_evidence) ... ok
test_evidence_type (test_neuralese.NeuralTests.test_evidence_type) ... ok
test_evidence_wrong_expression (test_neuralese.NeuralTests.test_evidence_wrong_expression) ... ok
test_false_evidence (test_neuralese.NeuralTests.test_false_evidence) ... ok
test_independent_operations (test_neuralese.NeuralTests.test_independent_operations) ... ok
test_independent_overflow (test_neuralese.NeuralTests.test_independent_overflow) ... ok
test_noncanonical (test_neuralese.NeuralTests.test_noncanonical) ... ok
test_oversized (test_neuralese.NeuralTests.test_oversized) ... ok
test_quant_bad_code (test_neuralese.NeuralTests.test_quant_bad_code) ... ok
test_quant_error (test_neuralese.NeuralTests.test_quant_error) ... ok
test_quant_nan (test_neuralese.NeuralTests.test_quant_nan) ... ok
test_quant_zero (test_neuralese.NeuralTests.test_quant_zero) ... ok
test_random_differential (test_neuralese.NeuralTests.test_random_differential) ... ok
test_signed_limits (test_neuralese.NeuralTests.test_signed_limits) ... ok
test_truncated (test_neuralese.NeuralTests.test_truncated) ... ok
test_varint_bound (test_neuralese.NeuralTests.test_varint_bound) ... ok
test_alignment (test_protocol.ProtocolTests.test_alignment) ... ok
test_expired (test_protocol.ProtocolTests.test_expired) ... ok
test_future (test_protocol.ProtocolTests.test_future) ... ok
test_ledger (test_protocol.ProtocolTests.test_ledger) ... ok
test_nan (test_protocol.ProtocolTests.test_nan) ... ok
test_nonce (test_protocol.ProtocolTests.test_nonce) ... ok
test_policy (test_protocol.ProtocolTests.test_policy) ... ok
test_replay (test_protocol.ProtocolTests.test_replay) ... ok
test_route (test_protocol.ProtocolTests.test_route) ... ok
test_schema (test_protocol.ProtocolTests.test_schema) ... ok
test_signed_mismatch (test_protocol.ProtocolTests.test_signed_mismatch) ... ok
test_tamper (test_protocol.ProtocolTests.test_tamper) ... ok
test_ttl (test_protocol.ProtocolTests.test_ttl) ... ok
test_unknown (test_protocol.ProtocolTests.test_unknown) ... ok
test_valid (test_protocol.ProtocolTests.test_valid) ... ok
test_vector (test_protocol.ProtocolTests.test_vector) ... ok
test_confidence (test_reasoning.GatewayTests.test_confidence) ... ok
test_evidence (test_reasoning.GatewayTests.test_evidence) ... ok
test_evidence_reference (test_reasoning.GatewayTests.test_evidence_reference) ... ok
test_expired (test_reasoning.GatewayTests.test_expired) ... ok
test_false_is_not_invalid (test_reasoning.GatewayTests.test_false_is_not_invalid) ... ok
test_format (test_reasoning.GatewayTests.test_format) ... ok
test_future (test_reasoning.GatewayTests.test_future) ... ok
test_grammar (test_reasoning.GatewayTests.test_grammar) ... ok
test_ledger (test_reasoning.GatewayTests.test_ledger) ... ok
test_no_alias (test_reasoning.GatewayTests.test_no_alias) ... ok
test_ok (test_reasoning.GatewayTests.test_ok) ... ok
test_policy (test_reasoning.GatewayTests.test_policy) ... ok
test_replay (test_reasoning.GatewayTests.test_replay) ... ok
test_route (test_reasoning.GatewayTests.test_route) ... ok
test_schema (test_reasoning.GatewayTests.test_schema) ... ok
test_signed_mismatch (test_reasoning.GatewayTests.test_signed_mismatch) ... ok
test_tamper (test_reasoning.GatewayTests.test_tamper) ... ok
test_time (test_reasoning.GatewayTests.test_time) ... ok
test_unknown (test_reasoning.GatewayTests.test_unknown) ... ok
test_arity (test_reasoning.GrammarTests.test_arity) ... ok
test_bool_range (test_reasoning.GrammarTests.test_bool_range) ... ok
test_boolean_literal (test_reasoning.GrammarTests.test_boolean_literal) ... ok
test_depth (test_reasoning.GrammarTests.test_depth) ... ok
test_evaluate (test_reasoning.GrammarTests.test_evaluate) ... ok
test_false (test_reasoning.GrammarTests.test_false) ... ok
test_length (test_reasoning.GrammarTests.test_length) ... ok
test_literal_bound (test_reasoning.GrammarTests.test_literal_bound) ... ok
test_logic (test_reasoning.GrammarTests.test_logic) ... ok
test_mul (test_reasoning.GrammarTests.test_mul) ... ok
test_overflow (test_reasoning.GrammarTests.test_overflow) ... ok
test_roundtrip (test_reasoning.GrammarTests.test_roundtrip) ... ok
test_sub (test_reasoning.GrammarTests.test_sub) ... ok
test_token_bool (test_reasoning.GrammarTests.test_token_bool) ... ok
test_tokens (test_reasoning.GrammarTests.test_tokens) ... ok
test_trailing (test_reasoning.GrammarTests.test_trailing) ... ok
test_truncated (test_reasoning.GrammarTests.test_truncated) ... ok
test_type (test_reasoning.GrammarTests.test_type) ... ok
test_unknown (test_reasoning.GrammarTests.test_unknown) ... ok
test_bad_dimension (test_robustness.RobustnessTests.test_bad_dimension) ... ok
test_boolean_rejected (test_robustness.RobustnessTests.test_boolean_rejected) ... ok
test_budget (test_robustness.RobustnessTests.test_budget) ... ok
test_certified (test_robustness.RobustnessTests.test_certified) ... ok
test_duplicate_center (test_robustness.RobustnessTests.test_duplicate_center) ... ok
test_exhaustive_agrees (test_robustness.RobustnessTests.test_exhaustive_agrees) ... ok
test_exhaustive_witness (test_robustness.RobustnessTests.test_exhaustive_witness) ... ok
test_float_rejected (test_robustness.RobustnessTests.test_float_rejected) ... ok
test_negative_coordinates (test_robustness.RobustnessTests.test_negative_coordinates) ... ok
test_radius_rejected (test_robustness.RobustnessTests.test_radius_rejected) ... ok
test_tie_boundary (test_robustness.RobustnessTests.test_tie_boundary) ... ok
test_wire_bad_encoding (test_robustness.RobustnessTests.test_wire_bad_encoding) ... ok
test_wire_budget (test_robustness.RobustnessTests.test_wire_budget) ... ok
test_wire_deep (test_robustness.RobustnessTests.test_wire_deep) ... ok
test_wire_duplicate (test_robustness.RobustnessTests.test_wire_duplicate) ... ok
test_wire_mismatch (test_robustness.RobustnessTests.test_wire_mismatch) ... ok
test_wire_no_authority (test_robustness.RobustnessTests.test_wire_no_authority) ... ok
test_wire_nonfinite (test_robustness.RobustnessTests.test_wire_nonfinite) ... ok
test_wire_round_trip (test_robustness.RobustnessTests.test_wire_round_trip) ... ok
test_wire_whitespace (test_robustness.RobustnessTests.test_wire_whitespace) ... ok

----------------------------------------------------------------------
Ran 212 tests in 0.218s

OK
````


## v0.6.0/BENCHMARK-v0.6.0.json

````json
{
  "finite_proof_transport_cases": 8405,
  "canonical_json_bytes": 888388,
  "compact_frame_bytes": 92455,
  "payload_reduction_percent": 89.59294812626915,
  "single_bit_corruption_cases": 112,
  "single_bit_rejections": 112,
  "example_report": {
    "status": "VERIFIED_LOCAL_EXPRESSION",
    "expression": "((2 + 3) = 5)",
    "result": true,
    "snapshot": "ecb9bad19b686606963040a6d9f587d966e65d38a308b15605ab89a73e10b70d",
    "metrics": {
      "canonical_bytes": 126,
      "frame_bytes": 14,
      "reduction": 0.8888888888888888
    },
    "executionAuthorized": false
  },
  "external_execution": false
}
````


## v0.6.0/benchmark_v6.py

````python
from federation import *
from itertools import product
import json

def run():
    cases=0; canonical_bytes=0; frame_bytes=0; rejected=0; flips=0
    for a,b in product(range(-20,21),repeat=2):
        for op in ('ADD','SUB','MUL','EQ','LT'):
            e=[op,['INT',a],['INT',b]]
            expected={'ADD':a+b,'SUB':a-b,'MUL':a*b,'EQ':a==b,'LT':a<b}[op]
            r=local_engine(e)
            assert type(r['result']) is type(expected) and r['result']==expected
            assert unpack_frame(pack_frame(e))==e
            m=transport_metrics(e); canonical_bytes+=m['canonical_bytes']; frame_bytes+=m['frame_bytes']; cases+=1
    e=['EQ',['ADD',['INT',2],['INT',3]],['INT',5]]
    raw=pack_frame(e)
    for changed in bit_flips(raw):
        flips+=1
        try: assemble(chunk_frame(changed),sha(raw))
        except ValueError: rejected+=1
    assert rejected==flips
    return {'finite_proof_transport_cases':cases,'canonical_json_bytes':canonical_bytes,'compact_frame_bytes':frame_bytes,'payload_reduction_percent':100*(1-frame_bytes/canonical_bytes),'single_bit_corruption_cases':flips,'single_bit_rejections':rejected,'example_report':research_report(e),'external_execution':False}
if __name__=='__main__': print(json.dumps(run(),indent=2))
````


## v0.6.0/SHA256SUMS-v0.6.0

````text
f482233618ef07a13ee4a32cdf2265ad9a3c661f316fc2baa6d80eaa0aae806a  ALIGNMENT-RESULTS.json
217f1830136a84ea29255636ea5ff9d1f228e02b84235d74a3a2cccd83a2a9ef  BENCHMARK-v0.3.0.json
1b7fb57146ebd597c28c16e78a3a97bc935f658b05eafe07e9c2d0548c50370e  BENCHMARK-v0.4.0.json
70a664afe907ab5c0aa8a77f887ce638522ae701807454101d86e4e3e97a60d2  BENCHMARK-v0.4.1.json
dab8b76e1c9a8e10d6198ec2050a8a301aabeb8d5a1ab1c89b9f3aa7d8e8bed3  BENCHMARK-v0.5.0.json
65451a3677da0062c7c33e31d4a5559228cf7bfff81bd21c99b197e985fc676c  BENCHMARK-v0.6.0.json
e9265dce45cad0369be88392ba82c6966a6feda461d34851947f4cb1ce23195c  DEMO-RESULTS.json
893d3651e316640e0f82f88fccb79c3e84371eda185c9403df22553bcfdbf213  README-v0.3.0.md
6d241473d043dc9acb0a19d05fc8cbead9cf1a6d7e341fd7223e192de0f7af39  README-v0.4.0.md
8b197d34ea850a5e94e711cd621139e085c4b34a13eadb620a5afda729e86c45  README-v0.4.1.md
0a50a06df670928b82c8d971d3bf564aa20bdfea3d94b2b77733b2dfd3c1b5b0  README-v0.5.0.md
d9952e80e2825aa045944d8065325fdd9064f33db91827a37292eea6e3444324  README-v0.6.0.md
669df9f4b8748b5634a21f7cbfa3d5c9ec9f2c9dc4b3f4de1d02166888a53ddc  README.md
92eb5c71f390fb83ad5990afd3d279ee4a38cb9e8f1ecabf83efc20ebe4580f6  SHA256SUMS
703e4bcff17414d2c7f97cc228d1483a35b152d2d884b6a1b562353c408a9a9f  SHA256SUMS-v0.3.0
662d38a64d9513f393d1e652a53d4e08755a8f07d607b38a47e6978dd08368fd  SHA256SUMS-v0.4.0
3ad532cc14b5f675887a28923277931f17b0474677809a93414e2983b2567f04  SHA256SUMS-v0.4.1
263d5859b3ea5527f7913d597cb83816a8b0691f2053781cf3811ac96fb76797  SHA256SUMS-v0.5.0
55c1ca5980197162e83f5b31df8ec6ab11724213b34ebfb8d176efb6530b94d1  TEST-RESULTS-v0.3.0.txt
664f6653ac63d66c4c3dd0b2ce56b846372e07b8feb40c30dce8aca6ef760020  TEST-RESULTS-v0.4.0.txt
4ca44906a9b2f424f62e847fee6a34b8a70925ce564f4c63f8fa589a889d5feb  TEST-RESULTS-v0.4.1.txt
b49c9793f00bef87fbec8ef927369b11e37a593c5df743cf7a2ac725c66e613f  TEST-RESULTS-v0.5.0.txt
89fa9515ef90c973a668bcba1715c639d14aeab15347f2959874fa4f5c1c4eef  TEST-RESULTS-v0.6.0.txt
83d0bd0525518f8881e0a4ed7fd1b9285d17f543550b26117489cc72fab70c38  TEST-RESULTS.txt
c27ba1bd2a9688984d8cc4e0c21e02335bfad8090e96ee463e75e32e44bf5179  advanced.py
7cd7660bb5fc73b644bcbcea541bc4f080985c078aa5d9a82713b6fb72f00767  alignment.py
1a27f542b0e0cba6edd7f12c5ad15d325f25c75c3c8ebd473b42c0e9f0489bc6  benchmark_v3.py
c5abb047f278ef0a89c2d5300f8ca6b6995b04744ad056bf60f1d3bdfce1f92d  benchmark_v4.py
6b86e738ebc36d9f3b42d78630a157fc5c1d84ca12002745ca5bcdc1ee098e42  benchmark_v5.py
76d57f10384215b04ca3aea47ce0402bad19721cf012d8f71c05ffec3402df14  benchmark_v6.py
9962f78b983b4b0c9401e568d35a24f1f99f11b7947710fa8204d9afe0e424ed  demo.py
8807b2f5f894397276cf17015fee18b9741e03b6363191817be71a3d9923f326  federation.py
52ed686958da4889267a226e556c50ba7ce5a49785d4f9148a5b469480d75647  grammar.py
ca9e40b8fd9615c0f0f490ffb018065a61978a82a04bb5c93f9a1bdc0d62c299  integrity.py
4558d2d881eaf828f833d59622b935d98ab3a4f6f0c8c7eaec7c86bf5d1c79df  neuralese.py
cb40b0495674a91c3b0ae0a96bdce8bfefcc0dfbb8bcde78c2d570dfb5f3d4a4  protocol.py
c790d25f65297a96bdbd3d55b5aa3655d30ea4c30604cebda9069f62b7c1f758  reasoning.py
a83a2a4ed7ab2e022b9b8a83cfa2b8cf52cc243006c597e8b96f90a8365590ac  requirements.txt
b9a1a6d03874c2d84c1f039f74dbcb92c2ba2a777a8060bddf5ffb34c3b7ba11  robustness.py
67c8c0914036a78b4a4a450d6606e16a67c34a20f5339f2cf08a6c39f9e643db  test_advanced.py
a96fa283c6260ffa3c131118b3c407e737ddfcaacfda14147d6555173e3ab93f  test_federation.py
999d8b1c42bd2c1e60039c39d7dffd075ff26093a0a1363c4a0e8c1605c08592  test_integrity.py
fa5b0787bae8a970a02280e7f0e9f913cf4b1b8827cb2505dbcf4fe83088f5a3  test_neuralese.py
ea0ee839bc6c0781a4930bda56ebc19b6b7a33acd6af72454e469f89ff29b87e  test_protocol.py
e36ac29d3781fc3e10ae287dbcd265f17cf3e6d67495b09b297c25533af0e3e1  test_reasoning.py
2b529f42360212a564bc7d7ae1650e8e1b4781b7e7806310e4a447818cbe624e  test_robustness.py
````


## v0.6.0/README-v0.6.0.md

````text
# JS-NIP-001 v0.6.0 — modules 041–070
Research attribution: JShackleford. OMEGATRON Ω offline research.

All inherited source and artifacts remain byte-for-byte unchanged. No network or database integration was added. The new module is federation.py: 30 bounded local research primitives; test_federation.py contains 40 new unit tests. Run `python -m unittest discover -v`, `python benchmark_v6.py`, and `sha256sum -c SHA256SUMS-v0.6.0` from this directory (NumPy dependency as before).

041 causal attention; 042 volatile content-addressed memory; 043 typed result comparison; 044 corpus deduplication; 045 interpretation; 046 computational proof trace; 047 trace verification; 048 normalized snapshot; 049 corpus interoperability; 050 local engine; 051 allowlisted version negotiation; 052 compact frame; 053 chunking; 054 pinned-hash assembly; 055 bit perturbations; 056 Hamming distance; 057 codebook identity; 058 certified symbol assignment; 059 Brier score; 060 abstention; 061 evidence manifest; 062 pinned manifest verification; 063 route allowlist helper; 064 HMAC frame; 065 local session sequence gate; 066 transcript checkpoint; 067 pinned checkpoint verification; 068 payload accounting; 069 local authenticated exchange; 070 research report.

Limitations: attention is a primitive, not a trained transformer; proof traces verify closed expressions with shared grammar assumptions, not general theorems. Compact frame size excludes HMAC envelope, chunk metadata and proof overhead. Digests need independently trusted pins; HMAC requires pre-shared trusted keys. Session state is volatile, single-threaded, and fresh sessions use random identifiers; no persistent distributed replay, key management, database isolation, real model interoperability or production deployment is claimed. The policy helper and experimental attention/codebook modules are not integrated into every exchange. No MySQL/TiDB changes or GitHub push.
````
