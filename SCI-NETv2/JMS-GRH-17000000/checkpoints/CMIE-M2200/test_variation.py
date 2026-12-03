import unittest,json,hashlib,sys
from pathlib import Path
from fractions import Fraction as Q
from variation import bounds,height_allowed,rows,probe_excess,safe_probe
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)

class Variation(unittest.TestCase):
    def test_input_digest(self):
        self.assertEqual(hashlib.sha256(Path('fresh-320.json').read_bytes()).hexdigest(),'ab9d838dde2c1ef1aca0377aa6459158b9c185172ae89a47115431d62800dc9c')
    def test_rows_replay(self):
        r=rows(json.loads(Path('fresh-320.json').read_text()))
        self.assertEqual(r,json.loads(Path('rows-results.json').read_text()))
        self.assertEqual(len(r),160);self.assertEqual(sum(x['positive'] for x in r),12880)
        self.assertTrue(all(x['variation_equals_mass'] for x in r))
    def test_positive_spectrum(self):
        data={'scale':32,'scaled_power_sums':[[str(2**(k+1)*Q(1,3)**(k+1))]*2 for k in range(10)]}
        self.assertTrue(all(x['variation_equals_mass'] for x in rows(data)))
    def test_negative_spectrum(self):
        a,b=Q(1,2),Q(1,4);c,d=Q(1),Q(0);h=[]
        for k in range(12):
            c,d=c*a-d*b,c*b+d*a;h.append([str(2**(k+1)*2*c)]*2)
        r=rows({'scale':32,'scaled_power_sums':h})
        self.assertTrue(any(x['negative'] for x in r))
        self.assertEqual(sorted(Q(x['variation_lower']) for x in r),[Q(x['variation_lower']) for x in r])
    def test_geometry(self):
        self.assertEqual(bounds(104),Q(14601601,14601600))
        self.assertTrue(height_allowed(104,bounds(104)))
        self.assertFalse(height_allowed(105,bounds(104)))
    def test_probe_transition(self):
        self.assertTrue(all(safe_probe(104,m) for m in range(1,104)))
        self.assertFalse(safe_probe(104,104))
        self.assertLess(probe_excess(105,Q(1,2),104),0)
        self.assertGreater(probe_excess(105,Q(1,2),105),0)
    def test_probe_direct(self):
        for a,b,m in [(105,Q(1,2),105),(107,-Q(1,3),150),(12,Q(1,4),50)]:
            a,b=Q(a),Q(b);d=(a*a+b*b)**2;x,y=16*(a*a-b*b)/d,-32*a*b/d
            z,w=Q(-2,m*m+1),Q(2*m,m*m+1)
            self.assertEqual((1+x*z-y*w)**2+(x*w+y*z)**2-1,probe_excess(a,b,m))
    def test_domain(self):
        with self.assertRaises(ValueError):bounds(4)
        with self.assertRaises(ValueError):rows({'scale':16})
        with self.assertRaises(ValueError):probe_excess(105,1,1)

if __name__=='__main__':unittest.main()
