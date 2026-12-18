# 13. The support reduction

For completeness we recall how the structural exclusion in §7 applies. Our earlier proof [3], included as **base/proof.pdf**, is used for the bounds $n\le5$ or $m-n+1\le4$ and the graph reductions. Its finite calculation, **base/prove.py**, is required separately. Assume a failure of (1) with the full exposed list at some $n\le6$, minimizing first $n$ and then $m$. By [3] it is one of the 200 types.

Let $B$ be tail minus head incidence, $T$ the tail indicator (both vertices by arcs), $Q=\operatorname{diag}(q)$, $L=TQB^\top$. Stationarity and its derivative give
$$
                   Bq=0,\qquad L^\top x=-BQd.
$$
Pin one component of $x$ to zero. Fix the drive and a zero-sum separator $u$ with $u^\top x$ strictly above the values on all exposed families. Maximize $u^\top x$ over positive circulations of sum one. Responses are bounded by the oscillation bound $2(n-1)\|d\|_\infty$ from the tree formula.

As in [3, §§2–4], take a converging subsequence of flows and responses. On a proper limiting support each nontrivial component is strong and its internal response is the limiting restriction, by the equations above. If spanning, minimality in arcs suffices, penalizing absent arcs in the score. Otherwise contract such a component in the original network. At each prelimit quotient flow, add internal response values to the respective exit slopes. The map from internal values to the glued response is affine and uniformly Lipschitz by the same tree bound. Minimality on the component and quotient gives a mixture at the limiting internal values, by [3, §2]. It approaches the limiting response, contradicting strict separation by closedness. Thus the maximum occurs at a positive flow.
