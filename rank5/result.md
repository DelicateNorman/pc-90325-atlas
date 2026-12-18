# Markov response at cycle rank five

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Supplement to [PC-90325](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325), 18 December 2026

## 1. The result

Let $G$ be a finite loopless strongly connected directed graph with $n$ states and $m$ arcs. Put $\beta=m-n+1$, counting reverse and parallel arcs separately. Perturb each positive jump rate by $W_e\exp(\lambda d_e)$, with one prescribed real drive $d$. Write $\pi$ for the stationary law at zero and $x$ for the derivative there of its componentwise logarithm.

**Theorem.** If $\beta\le5$ and the underlying undirected graph contains no subdivision of $K_{3,3}$, the fixed-drive assertion of PC-90325 holds. In particular this includes **all planar networks of cycle rank at most five**, with no restriction on the number of states.

More precisely, any failure at $\beta\le5$ must be a directed subdivision of one of the 18 explicit types in §4. We do not assert that any of these fail. The conclusion we prove is
$$
 x=\sum_\alpha\theta_\alpha(I-\mathbf1\pi^\top)M^\alpha d,
 \qquad \theta_\alpha\ge0,\quad\sum_\alpha\theta_\alpha=1 .
$$
A family selects a spanning tree directed into each root. Rows of $M^\alpha$ are their arc indicators. We use families **exposed** by one arc score vector, each tree uniquely maximizing the score sum at its root. Such a family is uniquely constructable: changing any choices strictly decreases the total score over roots, hence changes the aggregate arc counts. Weights can depend on $W,d$ but must work across all roots.

This extends the [six-state theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/b81bff7c5ec0adec1a79547e5c2955ea5217daf4/proof.pdf), called S below. We use S and its [base note](https://github.com/DelicateNorman/steady-response-hull/blob/b786eef184a90d185c74a68d498f55d5844aeb3a/proof.pdf), called B, including their finite calculations.
