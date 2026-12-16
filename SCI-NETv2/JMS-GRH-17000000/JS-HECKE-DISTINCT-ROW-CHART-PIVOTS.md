# JShackleford CMIE: distinct-row leading pivots for the Hecke chart

The [weighted chart rank test](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/7c5d640d6387a6ef28fe6402e6c94a8163d2aa86/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-WEIGHTED-CHART-RANK.md) prevented all cross-column carries. A single monomial order now allows many such carries and counts independent columns without elimination.

Use the same chart in block rank d with opposite-parity gaps d_s, D=max d_s, earlier degrees A_s and distinguished degree M. Choose distinct rows l_s in {2,...,d} for the selected letters. In the target polynomial ring put weight one on each x_(s,l_s) and zero on other variables, ordering first by weight and then by a monomial-order tie break. The leading term of the substituted x_(s,1) is then −x_(s,l_s) v_(l_s)^(P^(D−d_s)). Taking powers or products preserves the leading term, of coefficient ±1 in all characteristics. Different leading monomials give independent image columns.

Fix the exponents on the rows other than 1 and l_s in each selected x_s. Write b_s for the remaining degree in these two rows. For each s the original row-1 exponent m_s ranges from 0 to b_s and adds onto the x_(s,l_s) exponent in the leading term, making that exponent b_s. Its contribution to the v_(l_s) exponent is m_s P^(D−d_s), and the original y_(l_s) exponent contributes a multiple of P^D. Since the rows l_s are distinct, these two contributions for one s do not affect any other selected row. In particular the box m_s<P^(d_s) gives distinct leading terms, independently of the sum over s. This alone improves the earlier weighted budget.

## Counting all leading pivots

For each s, write m_s=r_s+P^(d_s)c_s, with 0≤r_s<P^(d_s) and r_s≤b_s. Fix the residues r_s. Then 0≤c_s≤t_s=floor((b_s−r_s)/P^(d_s)). Write E_s for the original y_(l_s) exponent plus c_s, as observed in the leading term. Given a vector E and the exponents e_l on unassigned rows l≥2, it can arise exactly when
```
sum_s max(0,E_s−t_s) + sum_(l unassigned, l>=2) e_l ≤ M.
```
Indeed the least original y degree used at each assigned row is max(0,E_s−t_s); leftover degree goes to y_1. Thus for fixed exponents outside the two chosen rows and fixed residues, the exact number of distinct leading monomials is the coefficient of z^M in
```
(1−z)^(-(d−|J|)) * product_s (t_s+1+z/(1−z)).
```
Each assigned row has t_s+1 possible values of cost zero and one value at each positive cost. Unassigned rows contribute arbitrary exponents and y_1 supplies slack. Sum over residues and outside-row exponents. Distinct choices there cannot share a leading term because the corresponding x exponents and v residues are visible. The count gives a lower bound on rank; this method does not assert it always equals rank.

## Exact checks

In the previous characteristic-two rank-three exercise (gaps 1,3, A=(3,3), M=1), direct enumeration gave 270 distinct leading pivots out of 300 columns, matching the earlier exact chart rank and improving the weighted certificate of 210. With A=(4,8) and M=1, the weighted certificate gives 1,020 and the independent box gives 1,188, while the leading-term count certifies 1,740 out of 2,025 columns. Both satisfy the chart interpolation range at q=256. These are chart checks, not genuine sectors confirmed to meet the forbidden-projection trigger. Next: derive an admissible-scale estimate for this leading count, compare it with the total sector budget, and test whether the resulting loss is sufficient. No uniform Hecke bound or independent RH proof follows.
