# 5. Exact witnesses

Use the polynomials in a final chart, including any common multiplier. Each occurring monomial $m$ has a positive integer denominator coefficient $h_m$ and an integer matrix coefficient $H_m$ upstairs. Indeed every numerator term comes from a tree product counted in the denominator at that root; taking differences can cancel but cannot introduce new monomials.

It suffices to prove (1) with $A$ replaced by each $H_m/h_m$. For fixed parameters with positive denominator, mix those representations with weights
$$
                  \frac{h_m\,m}{\sum_\ell h_\ell\,\ell}.
$$
These are nonnegative and sum to one. Their weighted average gives exactly (1), with walls covered by §4.

## Testing one coefficient

Write $D_i=H_m-h_m V_i$. A nonempty list of positive integer weights $w$ certifies either
$$
                  \sum_i w_i D_i=0
$$
or, following Titov [5, §5], the identity in commuting variables
$$
        \sum_{i,j}w_{ij}\,(b^\top D_i\delta)(b^\top D_j\delta)=0.   \tag{2}
$$
Only listed terms occur. The first gives an immediate mixture by normalizing. For the second, suppose that for some fixed $\delta$ the target is outside the hull. Strict separation of a point from a compact convex hull gives $b\in\mathbb R^5$ making **every** $b^\top D_i\delta$ positive. This contradicts (2). We do not need to extract one set of weights valid for all $\delta$.

The primary verifier collects the integer coefficient at every unordered pair of row indices and unordered pair of column indices, including repetitions. It requires all coefficients to vanish exactly. In particular, a small optimization residual is never a certificate.
