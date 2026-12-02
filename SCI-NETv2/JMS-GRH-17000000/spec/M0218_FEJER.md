# M0.218 — Fejer localization and sliding-window energy
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All execution gates remain closed.

For a finite sequence a_n extended by zero, define F(theta)=sum a_n
exp(2pi i n theta), S_H(m)=sum_(j=1)^H a_(m+j).
Parseval gives sum_m |S_H(m)|^2=H integral |F|^2 Fejer_H,
where Fejer_H=|sum_(j=1)^H exp(2pi i j theta)|^2/H.
Expanding gives H sum |a_n|^2+2 Re sum_(1<=h<H)
(H-h) sum_n a_(n+h) conjugate(a_n).
For |theta|<=1/(2H), Fejer_H>=4H/pi^2 by sine bounds.
Thus local spectral mass <= pi^2/(4H^2) times window energy.
The rational reference uses the upper majorant 5/(2H^2).

For Abel coefficients a_n=mu(n) r^n, delta=1-r, the identities
extend by l2 convergence (finite-window convolution is bounded).
A sufficient bound is sum_m |S_H(m)|^2 <= C_eps H delta^(-1-eps)
uniformly for integers floor(1/(2 sqrt(delta)))<=H<=floor(1/(2delta))
when delta<=1/4. For delta<=u<=sqrt(delta), take H=floor(1/(2u)).
Then H>=1/(4u), and the local mass is <= pi^2 C_eps u delta^(-1-eps).
M0.217 yields RH. This uniform short-window bound is not proved.

A simpler equivalent target uses finite steps mu(1),...,mu(N)
with zero padding and window width N. The energy includes every
prefix M(j), 1<=j<=N. Thus an O_eps(N^(2+eps)) energy bound for
every eps>0 implies RH by M0.215. Under RH, all windows are differences
of two prefixes bounded by O_eps(N^(1/2+eps/2)); there are 2N-1
windows. Hence this full-width target is equivalent to RH.
It is not an independent proof of the required estimate.

Counterexample to short-scale sufficiency for general bounded sequences:
start with alternating signs and replace entries in the intervals
[2^k,2^k+floor(2^(3k/4))-1] by +1. Through N only O(N^(3/4))
entries change. The alternating sequence's zero-padded window energy
is O(N+H). By Young's convolution inequality the perturbation energy
is <=4 H^2 times the number of changed entries; the total energy
is <= twice baseline energy plus 8 H^2 times the count.
Therefore window energy is O(NH) uniformly 1<=H<=N^(1/4).
Yet M0.216's ramp bound gives B_k >> 2^(k/4) at large k.
This synthetic nonmultiplicative sequence shows why even square-root
mean-square cancellation on these short scales alone is insufficient.

Relevant context: Matomaki and Radziwill, Multiplicative functions
in short intervals, https://annals.math.princeton.edu/2016/183-3/p06 ;
higher uniformity in short intervals II, https://arxiv.org/abs/2411.05770 .
The results are not asserted to imply the required energy bounds.

Reference code uses exact rational real steps, max 512 steps and width
512 for finite window calculation. No production Mobius or Xi workload.
Observed baseline 309 tests, 307 passes, two expected failures.
Updated 317 tests, 315 passes, two expected failures, no unexpected.
Eight new tests. No Lean verification, independent acceptance,
universal RH/GRH proof or certified artifacts.
