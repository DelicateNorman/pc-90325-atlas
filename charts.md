# 4. Changing the polynomial tests

Within a cell substitute the cycle sums for the arc weights. The sum $Z$ of tree weights is independent of the root: balanced rates give the uniform stationary law. Equivalently check equality coefficient by coefficient, as we do. For each retained arc column sum the weights of trees using it and take the row differences of §2. Call the matrix of polynomials $N$. Then $A=N/Z$. Both numerator and denominator have degree five.

We can work directly or make one of two local changes.

**Compare two cycle variables.** Cover $t_i\ge t_j$ by substituting $t_i=u_i+u_j,\ t_j=u_j$, all variables nonnegative. Include the other chart with $i,j$ interchanged. Together they cover the orthant. Reexpand both $N$ and $Z$. In the first chart, for example, the new ray at $j$ is $\chi_i+\chi_j$. A coefficient of $u_j$ can now combine contributions from both original variables.

**Change the denominator.** Multiply both polynomials by
$$
                 L(t)=\sum_{j\in B} t_j
$$
for some nonempty $B\subseteq S$. This leaves the ratio unchanged for positive parameters. The new degree-six coefficient at exponent $\gamma$ sums the old coefficients at $\gamma-e_j$ over $j\in B$, treating missing entries as zero.

If $L=0$ but $q$ is positive, approach the parameter point by adding $\epsilon>0$ to every coordinate. The original ratio is continuous there since $Z>0$, and for fixed $\delta$ the hull in (1) is closed and independent of $q$. Thus the new test is sufficient on the wall as well. This argument concerns the row differences, before centering by the original $\pi$. We never divide by a vanishing multiplier or require a stationary response at a disconnected support.
