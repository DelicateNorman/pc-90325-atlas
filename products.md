# 11. Checking every pair

For the pair $m,n$ form a list $F$ of bilinear expressions with a threshold term. It consists, in order, of all $g_i$, the exceptional residuals $r_m,r_n$ (just one if equal), then $a_j$ for a supplied sublist of regular indices. Under the joint positivity hypothesis every entry of $F$ is strictly positive.

For a nonempty edge list we verify the polynomial identity
$$
 s\left(4\sum_{\{j,k\}\in E_{mn}}a_j a_k-c_{mn}r_m r_n\right)
        =\sum_{p,q} w_{pq} F_p F_q
$$
with $s$ a positive integer and the listed weights positive integers. This proves (5). For an empty list we require a **nonempty** positive combination of the products $F_p F_q$ identically equal to zero. Thus the joint positivity hypothesis in this case is impossible.

The identities hold formally. Collect $y^2$, the products $yb_i\delta_j$ and the terms of bidegree $(2,2)$ in $b,\delta$ as in §5. No numerical tolerances occur. Strict separation lets us use the free threshold $y$; setting it equal to a maximum could make the exclusion test invalid.

## Finite result

The group calculation uses 47 cells with 6 binary comparisons, giving 53 charts on 30 of the 33 types. It checks 3,483 linear and 100 quadratic regular terms, and 184 exceptional terms in 98 blocks. The 184 diagonal and 301 cross tests include 85 exclusions. The allocation uses 554 edges in total. The file **groups.json.xz** and the verifier **extension.py** specify the calculation. The three types outside this list are 185, 189 and 199.
