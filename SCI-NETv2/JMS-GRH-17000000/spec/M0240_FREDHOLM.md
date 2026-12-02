# M0.240 — Fredholm determinants and trace-tail certificates
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For positive trace-class T with eigenvalues lambda_j >= 0 and sum S finite,
D(z)=prod_j(1-z lambda_j) is entire, with zeros at reciprocal nonzero
eigenvalues and multiplicities. On |z|<=R, set s_N=sum_(j>N) lambda_j.
The product expansion bounds |D-D_N| by prod_(j<=N)(1+R lambda_j)
times (exp(R s_N)-1). If R s_N<1, exp(x)-1<=x/(1-x) yields an exact
rational bound. For 0<=z<1/||T||, the tail product lies between
max(0,1-z s_N) and 1, by the finite product inequality and convergence.
For |z| ||T||<1 the analytic logarithm normalized at zero is
log D(z) = -sum_m z^m tr(T^m)/m.
For the geometric diagonal model lambda_j=c q^j, j>=0, c>0, 0<q<1,
tr(T^m)=c^m/(1-q^m) and s_N=c q^N/(1-q). For x=zc in [0,1), the
absolute log-series remainder after M terms is at most
x^(M+1)/[(M+1)(1-q^(M+1))(1-x)]. The reference implementation uses exact
rational arithmetic for these bounds; it does not evaluate zeta.
For a general positive trace-class T and orthogonal projection P, Q=I-P,
write h=tr(PTP), t=tr(QTQ). The off-diagonal block QTP factors as
(Q T^(1/2))(T^(1/2) P), hence ||QTP||_1<=sqrt(ht) by Schatten Holder.
Thus ||T-PTP||_1<=t+2sqrt(ht). Small omitted trace controls both the
omitted diagonal block and cross-block coupling. Strong convergence of
projections gives t->0 for trace-class T, hence trace-norm convergence.
Standard reference: https://doi.org/10.1098/rspa.2014.0597 .
No proof of correspondence between the model and Xi or any L-function.
Reference budgets: rational numerator/denominator <=10^6, orders 1..128.
Baseline 487 tests (485 ordinary passes, two expected failures).
Initial new run had six TypeErrors from math.prod keyword-only start.
Corrected source and test calls; 8/8 focused passed; expanded 495 tests,
493 ordinary passes, two expected failures, zero unexpected failures.
Isolated legacy migration replay: 495/495 ordinary passes.
Original historical source remains unchanged. No production workload,
Lean replay, independent certification or certified artifacts.
