# 9. Grouping before separation

A coefficient test can be too strong: a single term need not be separately representable. We give a second way to prove (1), this time keeping interactions between monomials.

In a final chart suppose (1) fails. There are a drive $\delta$, a separator $b$ and a real threshold $y$ such that
$$
        \max_i b^\top V_i\delta < y < b^\top A\delta.
$$
For each monomial index $m$ write $t^m$ for its value. Define
$$
   r_m=b^\top H_m\delta-h_m y,\qquad
   g_i=y-b^\top V_i\delta.
$$
Then $g_i>0$ for every stored score, and
$$
                     \sum_m r_m t^m>0.                       \tag{3}
$$
We need only charts with positive denominator. The second stage uses no multipliers, so every positive circulation qualifies.

## Regular and exceptional terms

Call an index regular if supplied with a certificate from §5. This implies $r_m<0$ since $h_m>0$ and the inequality defining $y$ is strict. Write $a_m=-r_m>0$ for such indices.

Partition the remaining indices into nonempty blocks. Each block $D$ will be assigned a set $S_D$ of regular indices with
$$
     \sum_{m\in D:r_m>0} r_m t^m\ \le\
                       \sum_{j\in S_D} a_j t^j.               \tag{4}
$$
The sets $S_D$ for different blocks must be disjoint. Summing (4) then contradicts (3), since every parameter is nonnegative. The test will establish (4) without knowing in advance which exceptional residuals are positive.
