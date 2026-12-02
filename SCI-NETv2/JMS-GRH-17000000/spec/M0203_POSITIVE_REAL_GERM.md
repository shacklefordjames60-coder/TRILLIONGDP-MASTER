# M0.203 — Positive-real analytic germ and pole exclusion

Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

Let f(w)=xi(1/2+w), w=(1+z)/(1-z), and G(z)=f'(w)/f(w).
At z=0, f(1) is nonzero by the Euler product at s=3/2.
The Taylor germ G=sum a_n z^n exists without RH; its coefficients are real.
Set c_0=a_0, c_n=a_n/2 for n>0 and c_(-n)=c_n.
Classical Caratheodory-Toeplitz positivity at every finite dimension
is equivalent to a holomorphic extension of G with nonnegative real part
throughout the unit disk. Reference: Herglotz's representation and
Caratheodory's approximation, https://arxiv.org/abs/2311.15568 .

In fact, positivity of every 2-by-2 principal submatrix using indices
0,n gives |a_n|<=2a_0. If this bound holds for every n>=1, the Taylor
series converges throughout the disk. The identity
G(z) f(w(z))=f'(w(z)) then extends throughout the disk by analyticity.
An interior zero of f(w(z)) of multiplicity m would make the left
side vanish to order at least m while the right side vanishes to
order m-1; this is impossible. Hence there are no right-half-plane
zeros. Reflection symmetry then implies RH. Conversely RH gives
Re f'/f>=0 in the right half-plane, and the Caratheodory theorem
implies the same coefficient bounds and all-order Toeplitz PSD.
See Sondow and Dumitrescu https://arxiv.org/abs/1005.1104 .

More generally any subexponential coefficient growth
limsup |a_n|^(1/n)<=1 suffices by Cauchy-Hadamard. It is equivalent
to RH for this meromorphic germ. A hypothetical right-half-plane
zero maps to an interior pole and implies radius strictly below one.
No uniform coefficient bound has been proved for actual xi.

For direct derivative-based research, put F_j=f^(j)(1)/j!,
H_k=[u^k]f'(1+u)/f(1+u). Then
H_k=((k+1)F_(k+1)-sum_(j=1)^k F_j H_(k-j))/F_0.
Since u=2z/(1-z), a_0=H_0 and
a_n=sum_(k=1)^n 2^k binom(n-1,k-1) H_k.
These identities only require local derivatives at a known nonzero point.

Implementation supports synthetic polynomial Cayley germs and exact
real symmetric Toeplitz PSD checks on at most 65 coefficients. It is
not an actual xi derivative evaluator. Finite PSD or coefficient bounds
do not establish infinite conditions. All eight new tests passed;
two historical expected failures remain. No Lean build, independent
acceptance, certified artifacts, or workload authorization.
