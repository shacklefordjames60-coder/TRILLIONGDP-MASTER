import unittest
from fractions import Fraction as Q
from quadratic import square,differences,energies,report


def real_data(xs,n):
    return {'scale':32,'scaled_power_sums':[[str(sum(x**(k+1) for x in xs)*2**(k+1))]*2 for k in range(n)]}


class Tests(unittest.TestCase):
    def test_square_crossing(self):
        self.assertEqual(square(-3,2),(0,9))
        self.assertEqual(square(-3,-2),(4,9))
    def test_one_node(self):
        e,s=energies(real_data([Q(1,2)],3),64)
        self.assertEqual([Q(a,s) for a,b in e],[Q(1,4),Q(1,8),Q(3,32)])
        self.assertTrue(all(a==b for a,b in e))
    def test_complete_monotonicity(self):
        r=report(real_data([Q(1,4),Q(3,4)],12),128)
        self.assertEqual(r['all_differences_positive'],78)
        self.assertEqual(r['decreasing'],11)
    def test_reversed(self):
        with self.assertRaises(ValueError): energies({'scale':32,'scaled_power_sums':[['2','1']]})
    def test_difference_bounds(self):
        self.assertEqual(differences([(1,2),(3,4)])[1],[(-3,-1)])

if __name__=='__main__': unittest.main()
