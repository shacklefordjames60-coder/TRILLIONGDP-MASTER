"""Metadata fixtures, not proof verification; local snapshot required."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from provenance_m0225 import git_blob, verify_metadata, PINS, UPSTREAM, THEOREMS, AXIOMS

class ProvenanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1]/'upstream_m0225'/'grh-compact'
        cls.files={p:(root/p).read_bytes() for p in PINS}

    def test_known_blob(self):
        self.assertEqual(git_blob(b''),'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391')

    def test_all_pins(self):
        self.assertEqual({p:git_blob(b) for p,b in self.files.items()},dict(PINS))

    def test_scope(self):
        r=verify_metadata(UPSTREAM,self.files)
        self.assertEqual(r['theorem_names'],THEOREMS)
        self.assertEqual(set(r['permitted_axioms']),AXIOMS)
        self.assertEqual(len(r['dependency_revisions']),9)

    def test_wrong_revision(self):
        with self.assertRaises(ValueError): verify_metadata('main',self.files)

    def test_missing_and_extra(self):
        for p in PINS:
            f=dict(self.files); del f[p]
            with self.assertRaises(ValueError): verify_metadata(UPSTREAM,f)
        f=dict(self.files); f['extra']=b''
        with self.assertRaises(ValueError): verify_metadata(UPSTREAM,f)

    def test_every_file_tampering(self):
        for p in PINS:
            f=dict(self.files); f[p]+=b' '
            with self.assertRaises(ValueError): verify_metadata(UPSTREAM,f)

    def test_invalid_type(self):
        with self.assertRaises(TypeError): git_blob('not bytes')
        with self.assertRaises(TypeError): verify_metadata(True,self.files)

    def test_no_promotion(self):
        r=verify_metadata(UPSTREAM,self.files)
        for k in ('local_lean_build','local_kernel_verification','independent_gate_approved','universal_grh_verified','project_certified'):
            self.assertFalse(r[k])
        self.assertEqual(r['authorization'],'DISABLED')
