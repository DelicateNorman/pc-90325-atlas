# 2. What must be mixed

Let $W_e>0$ be the rate from the tail to the head of arc $e$. Under rates $W_e\exp(\lambda d_e)$ write $\pi(\lambda)$ for the stationary law, $\pi=\pi(0)$, and $x=(\log\pi)'(0)$ componentwise. At root $r$ choose a spanning tree directed into $r$ with probability proportional to the product of its rates. If $P_{re}$ is its inclusion probability for arc $e$, differentiation of the directed tree formula gives
$$
             x=(I-\mathbf 1\pi^\top)P d .
$$
A family chooses one tree per root; write $M$ for its incidence matrix. We use only families **exposed** by one assignment of scores to arcs: at each root its tree uniquely maximizes the sum of scores. They are uniquely constructable because changing the family strictly decreases the sum over roots, impossible with identical aggregate arc counts.

## Two different subtractions

At each tail subtract the drive on its lexicographically first outgoing arc from every outgoing drive. Each root's tree sum changes by the same amount across all its trees since each nonroot tail occurs once. This translates $P d$ and every $M d$ by the same vector. Retain the four remaining arc columns in lexicographic order, with reduced drive $\delta\in\mathbb R^4$.

Next subtract row zero from rows one through five, dropping row zero. This map has precisely the constants as kernel, like centering by $\pi$. Denote the resulting matrices by $A$ (from $P$) and $V_i$ (from exposed choices). Thus the target is
$$
                 A\delta\ \in\ \operatorname{conv}_i V_i\delta.       \tag{1}
$$
One law must work at all roots. It can depend on $\delta$. The certificate supplies four integer scores per family, with zero reference scores; we check uniqueness at every root. We need no assertion that the list is exhaustive.
