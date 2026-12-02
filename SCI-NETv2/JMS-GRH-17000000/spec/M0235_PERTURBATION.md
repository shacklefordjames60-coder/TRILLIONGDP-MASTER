# M0.235 — Relative determinant perturbation certificates
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent project gates remain closed.

Let G be Hermitian positive definite of dimension k, E Hermitian, and
B=G^(-1/2) E G^(-1/2). If ||B||_2<=eta<1, equivalently
-eta G<=E<=eta G in Loewner order, G+E is positive definite and
(1-eta)^k<=det(G+E)/det(G)<=(1+eta)^k by the spectral theorem.
Both bounds are sharp with E=+-eta G.
Set t=tr(G^(-1)E), q=tr((G^(-1)E)^2)=||B||_F^2.
For |x|<=eta, x-log(1+x)=x^2 integral_0^1 u/(1+ux) du.
Thus t-q/[2(1-eta)]<=log(det(G+E)/det(G))<=t-q/[2(1+eta)].
Both endpoints are exact rational numbers for rational data; no matrix
square root or logarithm is needed. Congruence invariance follows from
similarity of G^(-1)E after basis changes. If t=0 and q>0 the determinant
strictly decreases. With 0<g<=lambda_min(G) and ||E||_2<=epsilon, one
may choose eta=epsilon/g if <1. Absolute error alone is insufficient
when G has no positive eigenvalue floor.
For a sequence of verified relative perturbations the logarithmic bounds
add by telescoping the determinant ratios. For a log determinant
comparison with a required positive margin, subtract the upper error
bound on the opposing quantity and add the lower error bound on the
supporting quantity. A strictly positive resulting lower bound certifies
the sign; overlap remains unresolved, not false.
Reference context: https://epubs.siam.org/doi/10.1137/070704770

Reference implementation verifies real rational symmetric matrices up to
6x6 by Sylvester's criterion and all principal minors for PSD. It solves
G X=E exactly and checks determinant ratio and trace-square consistency.
Eight new focused tests passed. Broader historical regression incomplete:
missing M0.225 provenance fixtures and nine M0.191 tests. No actual
theta-lift metric constants, Lean replay, independent approval or certified
artifacts. The theorem is elementary and no novelty claim is made.
