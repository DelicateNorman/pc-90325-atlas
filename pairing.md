# 10. A product allocation lemma

In a block $D$, take every unordered pair $m,n\in D$, allowing equality. Put $c_{mm}=1$ and $c_{mn}=2$ if $m\ne n$. For each pair we either exclude joint positivity of $r_m,r_n$, or give a list $E_{mn}$ of unordered pairs of distinct regular indices with
$$
 j+k=m+n \quad(\{j,k\}\in E_{mn})
$$
as exponent vectors and, **when both residuals are positive**,
$$
         c_{mn}r_m r_n\le 4\sum_{\{j,k\}\in E_{mn}}a_j a_k.   \tag{5}
$$
Require that no edge is repeated within or across these lists. Form a graph on the regular indices used, with all the listed pairs as edges, and check that it is bipartite. These vertices constitute $S_D$. Write $U,W$ for the sums of $a_j t^j$ on its two sides.

**Proof of (4).** Square its left side. Each term comes from a positive pair and so uses (5), multiplied by $t^{m+n}$. By matching exponents, the resulting products are exactly of the form $4(a_j t^j)(a_k t^k)$. No one product indexed by an edge is charged twice. By bipartiteness their sum is at most $4UW$, even if an endpoint occurs in many edges. Since $4UW\le(U+W)^2$ and both sides of (4) are nonnegative, (4) follows.

Different edges can have the same exponent sum; it is their distinct endpoint pairs that count. No strict positivity of the cycle parameters is required. With one exceptional coefficient and one edge, (5) reduces to the familiar sufficient discriminant condition $r_m^2\le4a_j a_k$.
