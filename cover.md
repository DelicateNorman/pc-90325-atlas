# 3. Covering every positive flow

Set $q_e=\pi_a W_e$ for tail $a$. This circulation is positive; inflow equals outflow at every vertex. Tail scaling preserves the tree law separately at every root. We change only the weights in that law at $\lambda=0$, keeping the specified drive. Write $\chi_j$ for the incidence vector of simple directed cycle $j$. A cell $S$ represents
$$
                   q=\sum_{j\in S}t_j\chi_j,\qquad t_j\ge0.
$$
All cycles suffice: a nonzero nonnegative circulation has a positive cycle by following positive arcs. Subtract its minimum arc weight around the cycle and repeat; the support strictly shrinks.

## Checking a much smaller list of cells

Maintain two sets of cycle indices: allowed residual cycles $F$ and already chosen pivots $J$. Start with all cycles and no pivots. The residual is a nonnegative circulation on the still allowed arcs, and $F$ consists of all simple cycles there. Stop successfully if some listed cell contains $F\cup J$.

Otherwise find **one** $i\in F$ for which **every** $e$ in cycle $i$ gives a successful child, with
$$
             F'=\{j\in F:e\notin j\},\qquad J'=J\cup\{i\}.
$$
Reject if no such pivot exists. Each recursion removes at least $i$ from $F$. To see sufficiency, subtract the largest possible nonnegative multiple of $\chi_i$ from the residual. At least one arc $e$ of $i$ is then zero. Delete it and use the corresponding child. This works even when the multiple is zero or several arcs tie. At a successful stop, ordinary cycle decomposition of the residual completes the representation.

Thus success certifies a cover. No claim of disjointness, independence of rays, or uniqueness of cycle parameters is needed.
