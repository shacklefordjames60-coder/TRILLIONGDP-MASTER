import subprocess,unittest
from fractions import Fraction as Q
from pathlib import Path
ROOT=Path(__file__).resolve().parent
class TestWindow(unittest.TestCase):
    def test_exact_nonzero_start(self):
        # 2*3^k and 5*7^k, starting at k=10. Boundary majorant 11*13^k.
        data='2 2 1 10\n2 0 2 0 3 0 3 0\n5 0 5 0 7 0 7 0\n11 0 13 0\n'
        result=subprocess.check_output([str(ROOT/'accumulate_window')],input=data,text=True)
        def val(m,e):return Q(int(m,2))*Q(2)**int(e)
        for k,line in enumerate(result.splitlines(),10):
            m,e,n,f,b,g=line.split();expected=2*3**k+5*7**k
            self.assertEqual(val(m,e),expected);self.assertEqual(val(n,f),expected);self.assertEqual(val(b,g),11*13**k)
    def test_zero_node(self):
        data='0 1 1 10\n1 0 1 0 0 0 0 0\n1 0 2 0\n'
        result=subprocess.check_output([str(ROOT/'accumulate_window')],input=data,text=True).split()
        self.assertEqual(int(result[0],2),0);self.assertEqual(int(result[2],2),0)
    def test_million_plus_start(self):
        data='2 1 1 1137902\n3 0 3 0 1 1 1 1\n5 0 1 1\n'
        result=subprocess.check_output([str(ROOT/'accumulate_window')],input=data,text=True)
        for k,line in enumerate(result.splitlines(),1137902):
            a,e,b,f,c,g=line.split()
            # Divide by 2^k without constructing giant fractions.
            self.assertEqual(Q(int(a,2))*Q(2)**(int(e)-k),3)
            self.assertEqual(Q(int(b,2))*Q(2)**(int(f)-k),3)
            self.assertEqual(Q(int(c,2))*Q(2)**(int(g)-k),5)
    def test_reject_above_cap(self):
        r=subprocess.run([str(ROOT/'accumulate_window')],input='0 1 1 2000001\n',text=True,capture_output=True)
        self.assertNotEqual(r.returncode,0)
    def test_bad_start(self):
        r=subprocess.run([str(ROOT/'accumulate_window')],input='0 1 1 -1\n',text=True,capture_output=True)
        self.assertNotEqual(r.returncode,0)
if __name__=='__main__':unittest.main()
