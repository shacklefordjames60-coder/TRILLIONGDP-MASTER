# M0.231 — Mixed-modulus arithmetic lattice indices
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent gates remain closed.

For integer C and positive common modulus m, Smith invariants d_i give
index of ker(C mod m) = product_i m/gcd(m,d_i). For m=p^k this is
p^(sum_i max(0,k-v_p(d_i))). Unimodular changes preserve the index.
For heterogeneous row moduli m_i, D=diag(m_i), B=[C|D], let g be the
GCD of all maximal minors of B. The image of C in Z^r/D Z^r has size
product(m_i)/g, since its cokernel is Z^r/B Z^(n+r). B has full row
rank and g equals its column-lattice index by Smith normal form.
CRT on domain coordinates modulo lcm(m_i) gives a product of images
at distinct primes, so the global index is the product of local indices.
Dependent rows at a single prime must be evaluated jointly, not multiplied.
For a full-rank sublattice with integer basis matrix H relative to an
ambient lattice basis, index=abs(det H). Its Gram determinant grows by
index^2, hence the log Gram correction is 2 log(index). This does not
bound the denominator of an unspecified theta-lift lattice.

Reference: https://flintlib.org/doc/algorithms/linear-algebra/hermite-smith.html
External context: https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
Reference implementation uses exact minors, bounded to 5 rows, 6 columns,
entries and moduli <=10^9 in magnitude (moduli positive). It is not a
scalable Smith implementation or an extraction of the actual theta-lift
constraint matrices. The external arithmetic estimate on the index is
still not independently established here.

Observed baseline 415 tests, 413 passes, two expected failures, no unexpected.
Expanded 423 tests, 421 passes, two expected failures, no unexpected.
Eight new synthetic tests; no local Lean replay or production arithmetic
workload, independent certification or certified artifacts.
