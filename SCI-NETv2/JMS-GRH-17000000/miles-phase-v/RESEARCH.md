# JMS-GRH-17000000 — Phase V
Attribution: JShackleford. Modules JS-QGR-001 / JS-FRL-001 / JS-SQD-001.
Status: FINITE_ARITHMETIC_VERIFIED / GLOBAL_QUADRATURE_LOWER_BOUND_OPEN.
This is a proof reduction, not an independent RH proof or a new zero exclusion.

For R(x)=sum_{n<=x} Lambda(n)(x/n-1)-x(log x-1-gamma), R''=-1/x between prime powers and R' jumps upward by Lambda(n)/n. Consequently R(x)+x^2/(2a) is convex on [a,b]. For a=j^4,b=(j+1)^4,j>=6, the endpoint interpolation error is at most (b-a)^2/(8a)<3.272 sqrt(x). A uniform one-sided R(j^4)<=C*j^2 suffices for RH via Phase IV Landau criterion. Conversely RH implies R(x)=O(sqrt(x)) by the absolutely convergent smoothed explicit formula.

For integer N, the divisor identity gives sum Lambda(n) floor(N/n)=log(N!). Define L=sum Lambda(n)(1-{N/n}) and S=log(N!)-N log N+N. Then R(N)=gamma*N-L+S and 1<=S<=1+log N. With Lbig restricted to primes p>sqrt(N), the omitted loss is <=pi(sqrt(N))*log N=O(sqrt(N)) unconditionally. Set N=j^4,r=j^2, M=N*(H_(r-1)-log r), Q=Lbig-M. The main integral follows by grouping primes on (N/(k+1),N/k] with weight k+1-N/p. The harmonic tail is 0<gamma*N-M<r. Thus RH is equivalent to existence of fixed C with Q(j^4)>=-C*j^2 for every j>=6. That bound is not proved.

Exact Abel identity: with Etheta(t)=theta(t)-t and h(v)=Etheta(N/v), Q(N)=sum_{k=1}^{r-1}h(k)-integral_1^r h(v)dv. Bounding the terms separately even with RH-size pointwise estimates yields O(N^(3/4) log^2 N), insufficient. Correlated cancellation is required.

Executed finite checks: two sieves agree on 28,546 primes through 331,776; 28,706 prime-power events; 164,160 divisor identities; 162,458 Legendre exponent checks; 19 quartic coordinates and 18 continuous intervals. R(j^4)/j^2 < 0.053 and Q(j^4)/j^2 > -0.7 for j=6..24. R(x)/sqrt(x)<3.33 throughout [1296,331776]. New verifier replay byte-identical; parent Phase IV 3/3 manifest checks and replay passed. No all-scale extrapolation. Local package SHA256: 43a625ae2c5784e135b630be53484da80414374798f8d5730165a51281f466ea.

References: https://arxiv.org/abs/2612.03144 ; https://nasqret.github.io/riemann-rev/book/explicit-formula.html
