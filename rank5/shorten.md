# 2. Reducing an actual failure

It suffices to track failure for the smaller exposed hull, modulo constants. By B we need only $\beta=5$. For balanced flows $q_{ij}=\pi_iW_{ij}$ the tree law at each root is unchanged from $W$, since each nonroot tail contributes once. The response class is determined by
$$
             Bq=0,\qquad B\,\mathrm{diag}(q)(d+T^\top x)=0,
$$
with $B$ now denoting tail-minus-head incidence in equations, $T$ the tail indicator. See B, §1. We explain why the reductions there actually preserve a necessary **subdivision type** at rank five.

Parallel channels are impossible in a failure: merge with summed flows and a flow-weighted mean drive. This strictly lowers $\beta$, so the merged problem holds. Lift by sampling one channel per bundle, shared across roots, and penalizing unused channels in the score.

For opposite arcs subtract the smaller flow $t$ on both. As in B, §5 the tree partition sum and drive numerator are affine in $t$. The constant terms vanish unless the remaining support spans and is strong, when it has smaller rank. The coefficient of $t$ comes from contracting the two vertices with the forced internal family. The quotient loses at least two arcs and one vertex, so has smaller rank. The gluing in B, §2 applies; the two partition coefficients are root-independent. Thus this case also holds.

Now a degree-two vertex has $a\to z\to b$, $a\ne b$. Suppression keeps the common flow on a new arc $a\to b$, with drive $d_{az}$. The equations give $x_z=x_a+d_{az}-d_{zb}$. Lift the old rooted trees by inserting $z\to b$ and routing any use of the new arc through $z$. For root $z$ use the tree at $a$ plus $a\to z$. Putting the new score on $a\to z$ and zero on $z\to b$ preserves the optima by these bijections. Hence failure persists under suppression, which preserves $\beta$.
