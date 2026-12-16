# JShackleford CMIE: a weighted coefficient count for the joint Hecke restriction

This builds on the [opposite-parity chart](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/75ee7fc8edd095896ebb86b72fa0aac23f9d2805/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-OPPOSITE-PARITY-INCIDENCE-FRAMES.md) and its [admissible degree window](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/2d7446fc6ceac19004a229b340c68714df782bca/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-ADMISSIBLE-FRAME-DEGREE-WINDOW.md). It gives a rank lower bound even where the whole sector is not eliminated.

Let x_s have degree A_s and y have degree M in the selected rank-d block, gaps d_s and D=max_s d_s. Use the chart y_1=1, y_l=v_l^(P^D), x_{s,1}=−sum_(l>1) x_{s,l} v_l^(P^(D−d_s)). A monomial has exponent m_s on x_{s,1}. Select all monomials satisfying
```
sum_s m_s P^(D−d_s) < P^D.
```
The chart is injective on their span, even if the full degrees A_s do not satisfy this inequality.

To prove it, group an input in this span by its y monomials. Within any such coefficient, substitution of x_{s,1} gives v exponents less than P^D in each coordinate because of the weighted budget on every monomial. The quotient of each v exponent by P^D therefore recovers the exponents of the original y monomial (the omitted exponent y_1 is recovered from homogeneity). Distinct y terms cannot cancel. Each coefficient is itself injected by the x substitution. Indeed, over the rational function field in the uneliminated x variables, the P^{d_s}-th powers of the images of x_{s,1} are independent linear forms in v_l^(P^D). The matrix of these forms has full row rank, as is seen by specializing distinct columns to a coordinate matrix; there are at most d−1 selected letters. Algebraic independence of those powers implies algebraic independence of the images. Hence each coefficient vanishes if its image does.

For a forbidden chart the dimension removed is therefore at least
```
binom(M+d−1,d−1) *
sum_(0≤m_s≤A_s; sum_s m_s P^(D−d_s)<P^D)
   product_s binom(A_s−m_s+d−2,d−2)
```
times the dimensions of the unselected coefficient spaces. The compatible subspace is in the chart kernel, so this count subtracts directly from the unrestricted sector dimension. The sum can be computed without matrix assembly by truncated convolution of the one-letter weight polynomials, or bounded below with any box of m values contained in the weighted region. This is a rank lower bound, not a claim that all other monomials are dependent.

## Exact exercise

In characteristic two with q=256, rank 3, gaps 1 and 3, degrees A_s=(3,3), M=1, the full dimension is 300. The 4m_1+m_2<8 test selects 210 independent columns, versus 48 when only m_1=m_2=0 is used. Independent sparse expansion and binary elimination of the entire polynomial chart gave rank 270. The chart degrees meet the interpolation test (8+12+3<256). This is a model check of the rank certificate, not an actual exceptional-prime defect case. Next: quantify this bound at the actual sector scales and look for additional independent columns when the weighted region is too narrow. No uniform Hecke bound or independent RH proof follows.
