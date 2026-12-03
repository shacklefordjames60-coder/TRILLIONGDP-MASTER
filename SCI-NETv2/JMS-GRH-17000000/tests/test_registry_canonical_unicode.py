import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from registry_m0159 import RegistryError, canonical_bytes, digest


class CanonicalUnicodeTests(unittest.TestCase):
    scalar = chr(0x1F600)
    surrogate_pair = chr(0xD83D) + chr(0xDE00)

    def test_valid_scalar_wire_bytes_unchanged(self):
        self.assertEqual(canonical_bytes({'emoji': self.scalar}),
                         b'{"emoji":"\\ud83d\\ude00"}')
        self.assertEqual(json.loads(canonical_bytes(self.scalar)), self.scalar)

    def test_reject_surrogates_as_values(self):
        for value in (self.surrogate_pair, chr(0xD800), chr(0xDFFF)):
            with self.subTest(value=repr(value)), self.assertRaises(RegistryError):
                digest('entry', {'nested': [value]})

    def test_reject_surrogates_as_keys(self):
        with self.assertRaises(RegistryError):
            canonical_bytes({'nested': [{self.surrogate_pair: 1}]})

    def test_no_unicode_normalization(self):
        self.assertNotEqual(canonical_bytes(chr(0xE9)),
                            canonical_bytes('e' + chr(0x301)))
