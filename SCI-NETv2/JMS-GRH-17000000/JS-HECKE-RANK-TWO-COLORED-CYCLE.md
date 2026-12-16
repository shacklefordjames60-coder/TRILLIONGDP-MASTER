# JShackleford CMIE: the rank-two odd-offset window is a colored cycle

This continues the rank-two small-degree checkpoint (JS-SDC-001) and is separate from the higher-rank joint chart. It generalizes that checkpoint's n=P cycle to a family of exact counts between the two cube cutoffs. It does not address the combined Hecke bound.

Let P≥5, even N≥2, q=P^N and S=(q−1)/(P−1). In the rank-two diagonal Levi model at cutoff h=0, count integer arrays y in [0,n]^N satisfying
```
(q−1)y_i + 2 sum_s P^((s−i) mod N)y_s ≤ n S
```
at every letter i. Set n=m(P+1)−(2b+1), with 1≤m≤floor((P−1)/2) and 0≤b<m. Then the set of arrays is exactly
```
0≤y_i≤m, and if y_i=m then y_(i−1)≤m−b−1
```
with periodic indexing.

Indeed the self term gives (q+1)y_i≤n S. Since n−(m+1)(P−1)=2m−P−2b<0, one has y_i≤m. At a letter with y_i≤m−1 the maximum left-hand side is ((P+1)m−(P−1))S≤nS, since 2b+1≤2m−1≤P−2. At a letter with y_i=m the inequality becomes a bound on the cyclic weighted average, namely at most m−b−1/2. Write p=y_(i−1). The predecessor has weight P^(N−1)/S and the total of all other normalized weights is strictly less than 1/P. All entries lie in [0,m], so the distance between the weighted average and p is less than m/P<1/2. Because p is an integer, the condition is exactly p≤m−b−1.

Write L for a value below m and H for m. On an L-to-L edge one can color its current vertex in m ways; on L-to-H there are m−b ways; H-to-L has one; H-to-H has zero. Thus the dimension is
```
trace( [[m,m−b],[1,0]]^N ).
```
This formula uses the color of each current vertex once and respects the wrap-around edge. Equivalently C_0=2, C_1=m and C_k=m C_(k−1)+(m−b) C_(k−2). For m=1,b=0 it reduces to the original independent-set cycle at n=P. Binary powering gives an exact count in logarithmically many transfer steps. For example m=2,b=1,N=4 gives 34.

The classification and transfer count agreed on 256,326 full arrays over 117 parameter choices. This gives a faster exact rank-two count near these odd offsets. The even offsets have an integer threshold and may depend on letters beyond the predecessor; no classification is claimed for those offsets. No independent RH proof or certification follows.
