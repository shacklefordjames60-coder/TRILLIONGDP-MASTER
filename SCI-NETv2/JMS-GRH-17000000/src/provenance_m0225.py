"""Pinned third-party proof metadata checks; never a mathematical proof checker."""
import hashlib
import json
from types import MappingProxyType

UPSTREAM = '72fead102f663d5c7a407964a13dc0cf9d977207'
PINS = MappingProxyType({
    'src/Statements.lean': '1cd1bce93344065936b2b392b23306254e0785ef',
    'src/Main.lean': 'a5d8389131c985a0b54ce5b0e778ee5c8126a997',
    'lean-toolchain': 'a6aff065db2882c535684f8c5bcd4f16e9a23915',
    'lake-manifest.json': '4fb97032cff9044f1ad40f17668f4fcb8ec6d2c7',
    'comparator.json': '41af22dfbc5566ecd62268b4fed5548c30a8f529',
})
THEOREMS = ('riemannHypothesis', 'riemannZeta_eq_zero_re',
            'LFunction_ne_zero_of_half_lt_re', 'LFunction_eq_zero_re',
            'LFunction_eq_zero_re_of_isPrimitive')
AXIOMS = frozenset(('propext', 'Quot.sound', 'Classical.choice'))


def git_blob(data):
    if type(data) is not bytes:
        raise TypeError('Exact bytes required')
    return hashlib.sha1(b'blob '+str(len(data)).encode('ascii')+b'\0'+data).hexdigest()


def verify_metadata(commit, files):
    """Check pinned metadata only; caller supplies bytes from a trusted retrieval."""
    if type(commit) is not str or type(files) is not dict:
        raise TypeError('Exact revision and file mapping required')
    if commit != UPSTREAM or set(files) != set(PINS):
        raise ValueError('Revision or file set mismatch')
    digests = {}
    for name, expected in PINS.items():
        data = files[name]
        if git_blob(data) != expected:
            raise ValueError('Blob mismatch: '+name)
        digests[name] = hashlib.sha256(data).hexdigest()
    conf = json.loads(files['comparator.json'])
    if (tuple(conf['theorem_names']) != THEOREMS or
            frozenset(conf['permitted_axioms']) != AXIOMS or
            len(conf['permitted_axioms']) != len(AXIOMS) or
            conf['challenge_module'] != 'Challenge' or
            conf['solution_module'] != 'Main'):
        raise ValueError('Comparator scope mismatch')
    deps = json.loads(files['lake-manifest.json'])['packages']
    revisions = {p['name']: p['rev'] for p in deps}
    if len(revisions) != len(deps) or revisions.get('mathlib') != '56a005855ea17e0b0958f73ec801ae140b0a1679':
        raise ValueError('Dependency revision mismatch')
    if files['lean-toolchain'] != b'leanprover/lean4:v4.35.0\n':
        raise ValueError('Toolchain mismatch')
    return dict(classification='PINNED_METADATA_MATCH', sha256=digests,
                dependency_revisions=revisions, theorem_names=THEOREMS,
                permitted_axioms=sorted(AXIOMS), local_lean_build=False,
                local_kernel_verification=False, independent_gate_approved=False,
                universal_grh_verified=False, project_certified=False,
                authorization='DISABLED')
