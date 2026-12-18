# 6. The grouped test

Suppose the desired inclusion fails. Choose $b\in\mathbb R^{n-1}$ and a threshold $y$ with
$$
 \max_i b^\top V_i\delta< y < b^\top (N/Z)\delta.
$$
Write $g_i=y-b^\top V_i\delta>0$ and $r_m=b^\top H_m\delta-h_my$. Then $\sum_m r_mt^m>0$.

For each ordinary coefficient let $D_i=H_m-h_mV_i$. The program checks a nonempty positive integer combination of $D_i$ equal to zero, or of the products $(b^\top D_i\delta)(b^\top D_j\delta)$ identically zero, the latter test from Titov [5]. These give $r_m<0$: otherwise every factor would be strictly positive. Put $a_m=-r_m>0$ there.

Partition the remaining indices into blocks. For one block let $P$ be its set of strictly positive residuals. We bound
$$
        \left(\sum_{m\in P} r_mt^m\right)^2.
$$
Its unordered pairs have multiplicity $c_{mm}=1$ and $c_{mn}=2$ for $m\ne n$. Group pairs into buckets of common exponent sum (singleton buckets suffice except at ID 248). For every nonempty subset $J$ of pairs in one bucket, under positivity of all residuals appearing in $J$, prove
$$
     \sum_{(m,n)\in J} c_{mn}r_m r_n
                \le 4\sum_{\{j,k\}\in E_J} a_j a_k             \tag{1}
$$
or exclude the positivity hypothesis. Here each edge links distinct ordinary indices with $j+k=m+n$ in exponent notation. Use (1) only for the actual subset of pairs with both members in $P$. All those products have exactly the same monomial multiplier.
