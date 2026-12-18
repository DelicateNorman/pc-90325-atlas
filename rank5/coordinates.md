# 5. Cycle charts and matrices

We recall the method of S, §§2–6, in the dimensions needed here. Subtract each tail's first outgoing drive (lexicographic arc order) from all its outgoing drives. All tree sums at a given root receive a common translation, identical for target and families. Four free arc columns remain. Take differences of each other root with root zero. This kills precisely the constants, so it suffices to reproduce the resulting expectation on each reduced drive $\delta\in\mathbb R^4$.

The directed tree formula identifies this expectation with the response modulo the translation and common constants. For a list of four-dimensional integer scores (reference scores zero), verify strict tree winners at every root. Their reduced matrices $V_i$ have $n-1$ rows.

Expand the balanced flow in nonnegative coordinates on simple directed cycles. Each cell uses a subset of the cycles. Check coverage by the pivot recursion of S, §3: select a residual cycle, subtract its largest feasible multiple and recurse for **every** possible newly zero arc of that cycle. Delete that arc and every residual cycle using it. It suffices to reach a cell containing all pivots and all remaining cycles; the residual always decomposes into cycles there. Zero multiples are allowed.

In such a cell, replace each arc weight in each tree product by the sum of the corresponding cycle parameters. With balanced weights all roots have the same partition polynomial $Z$; the program checks this exactly. Sum weighted indicators for each free arc and take row differences to get $N$. With monomial index $m$,
$$
      (Z,N)=\sum_m (h_m,H_m)t^m,\qquad h_m>0.
$$
We seek $(N/Z)\delta$ in the convex hull of the $V_i\delta$. The denominator is positive on the flows at issue. Charts may also compare $t_i$ and $t_j$, substituting $t_i=u_i+u_j,\ t_j=u_j$ in one half and interchanging indices in the other.
