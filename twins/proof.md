# Markov response at vertex cover three

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Theorem

For any finite strongly connected loopless network with a vertex cover of size at most three, [Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) holds with **exposed** tree families at all positive rates and for every fixed drive. One distribution works at all roots, and can depend on the drive. Parallel channels and opposite arcs are allowed.

This includes every strong orientation of $K_{3,n}$, without limits on size or cycle rank. The last three seven-state tests of [Directional certificates](https://github.com/DelicateNorman/pc-90325-atlas/blob/bcb06c64537caf98875e42c44d8d39a3ad80b389/fields/proof.pdf), called **D** here, are
$$
               1126,\qquad1136,\qquad1366.
$$
We prove all three. The repeated peripheral vertices give a common coordinate system. In the first case, differentiating with respect to just one coordinate suffices. In the last, we also use a scalar multiple of the undifferentiated response pair.

Section 9 extends the theorem to blocks and subdivisions. The unrestricted conjecture remains open here.

\newpage

# 2. What is being mixed?

Let a drive $d$ change the rate on arc $e$ from $W_e$ to $W_e\exp(\lambda d_e)$. At $\lambda=0$ write $\pi$ for the stationary probabilities. The response is the derivative of $\log\pi$ entrywise. We work modulo adding a constant to all entries; the representative with $\pi$-mean zero is the actual response.

At root $r$ use spanning in-trees: one outgoing arc per nonroot, with paths leading to $r$. Give a tree probability proportional to the product of its rates. By differentiating the tree formula the response modulo constants is the vector of expected tree drive sums.

A family chooses a tree for every root. It is **unique** when no other family has the same total arc counts. It is **exposed** when one additive arc score gives the chosen tree as strict winner at each root. Summing scores shows exposed implies unique. C asks for the response as an average of the drive-sum vectors of unique families modulo constants. Using exposed families gives the stronger assertion E.

Replace rates by balanced flows $q_e=\pi_{\mathrm{tail}(e)}W_e$. Each rooted law is unchanged, since all nonroot tails occur once. Conversely a positive balanced flow may itself serve as rates. With tail-positive incidence $A$ and tail copying $T$, stationarity and its derivative give
$$
            Aq=0,\qquad A\,\mathrm{diag}(q)(d+Tx)=0.
$$
These determine the response $x$ modulo constants by irreducibility. We may rescale all flows by the same factor.

\newpage

# 3. Two equal masks

For hubs $0,1,2$, label each peripheral by adding $1,2,4$ respectively for hubs pointing into it. The other edges point out. A code is the least sorted list under permuting hubs. Here are our representatives in tail-first arc notation:
$$
\begin{array}{c|rrrrrr}
1126&03&04&13&25&26&32\\
    &41&42&50&51&60&61\\[2pt]
1136&03&04&05&13&16&26\\
    &32&41&42&51&52&60\\[2pt]
1366&03&04&05&13&14&25\\
    &26&32&42&51&60&61
\end{array}
$$
Use the following flow tables. Rows indicate the two equal-mask vertices. The first two columns after the code name the arcs; the next two give their flows.
$$
\begin{array}{c|cc|cc}
          &e&f&q_e&q_f\\
1126&50&51&r&bs\\
    &60&61&1-r&b(1-s)\\
1136&41&42&r&bs\\
    &51&52&1-r&b(1-s)\\
1366&03&13&r&bs\\
    &04&14&1-r&b(1-s)
\end{array}
$$
Scale the first column of flows to sum to one; $b>0$ is then the second column sum. Swapping the two peripheral vertices replaces $r,s$ by $1-r,1-s$. We can therefore assume $1>r\ge s>0$. A graph relabelling carries drives, roots and families together, preserving exposure and E.

\newpage

# 4. All positive flows

Write
$$
 L=1+u+v,\quad r=(u+v)/L,\quad s=u/L.
$$
Thus $u=s/(1-r)>0$, $v=(r-s)/(1-r)\ge0$. Use $a,c>0$ in addition to $u,v,b$. Here are the remaining choices, with $q_{ij}$ written in the scaling of §3.

- **1126.** Vertex 0 receives one. Send $a/(1+a)$ to 4 and the rest to 3. Vertex 4 sends fraction $c/(1+c)$ to 1 and the rest to 2. Vertex 1 sends all to 3. Vertex 3 sends all to 2, which supplies the two row sums of the table.
- **1136.** Vertex 1 receives one. Send $a/(1+a)$ to 3 and the rest to 6. Set $q_{03}=c$. The two row sums come from 0. Vertices 3, 2 and 6 forward everything to 2, 6 and 0 respectively.
- **1366.** Vertex 1 sends $b$ in all. Split this amount in proportions $a:c:1$ to define $q_{05},q_{25},q_{61}$ respectively: the first two feed 1 via 5. Set $q_{60}=1+q_{05}$ and $q_{26}=q_{60}+q_{61}$. Both row sums go to 2.

These prescriptions balance every vertex, with all fractions and free amounts recoverable from the flows. To use polynomials multiply every flow by $L$ times $(1+a)(1+c)$, $1+a$ or $1+a+c$ respectively. Only $v$ can vanish; then both table fractions coincide.

\newpage

# 5. The polynomial response

At every tail subtract the drive of its first arc from all drives there. For each root this changes all tree sums of drives by the same amount. Use lexicographic arc order. There remain five free drives; write $d$ also for their vector.

For each exposed family let $V$ be its matrix of indicators of these five arcs, with row zero subtracted from every row and then omitted. It has six rows. In the same coordinates write the actual response as
$$
                         H(t)d/Z(t),\qquad t=(u,v,b,a,c).
$$
The data give polynomials $Z,H$ with integer coefficients and $Z>0$. We verify this formula **without assuming** any cancellation of denominators: insert $H$ with a zero initial row into §2's second equation, multiplying the free drive term by $Z$. Check the resulting polynomial identities for every unit drive. Also check balance, positivity of flows, and positive mass coefficients including a surviving term at $v=0$.

To obtain the polynomials, pin the response at vertex 2 for 1126 and 1366, or at 0 for 1136. The remaining graph is acyclic. For total flow $q_j$ through $j$ use
$$
 q_j x_j=\sum_{i\to j}q_{ij}(x_i+d_{ij})
                       -\sum_{j\to k}q_{jk}d_{jk}.
$$
Solve in topological order, difference at zero, clear denominators and remove common factors. The verifier needs only the final identities. In particular $Z$ need not be a tree sum.

\newpage

# 6. A first-order operator

Suppose E fails on one of the three graphs. Fix a drive $d$ and separating vector $p$. Write $X(q)$ for the six response differences. We can choose $d,p$ such that, at some positive flow,
$$
          f=p^\top X(q)>\max_V p^\top Vd=:M.
$$
We can maximize this scalar over positive balanced flows, with attainment. The argument of D §§3–4 uses only that a proper strong spanning subgraph has arc rank at most five and any smaller strong component or nontrivial contraction has at most six vertices. Both hold here too (seven vertices and twelve arcs). Section 7 recalls the argument.

Choose the ordering of the twins at the maximum. Permute the drive and functional with the graph, adjusting reference drives as in §5. These changes respect maximization: use the zero-sum extension of the functional and note that a tail shift adds the same flow-independent scalar to both sides.

In the resulting chart $f=p^\top Hd/Z$. For a first-order operator
$$
           P=\alpha(t) I+\sum_j w_j(t)\partial_j,
           \qquad (z,B)=P(Z,H),
$$
we have at that point
$$
                        p^\top B d=f z.
$$
Indeed $f$ has zero derivatives in every coordinate. Even at $v=0$ we can move a little in both directions: the polynomial flows stay balanced and strictly positive by continuity, and $Z$ stays positive. The equations of §5 continue to hold. For the scalar part use the definition of $f$ itself.

Thus it suffices to have $z>0$ and $Bd/z$ in the hull of the $Vd$, which would give $f\le M$.

\newpage

# 7. Why a maximum is attained

For this step work in flows rather than the chart. Normalize them to sum one. The tree formula bounds all absolute root differences by $12\|d\|_\infty$. Pass to a subsequence of a maximizing sequence with both flows and pinned responses converging.

At a boundary limit the positive support includes a nontrivial strong component $U$, by balance. The equations of §2 pass to the limit and give the internal response there. If spanning, [rank five](https://github.com/DelicateNorman/pc-90325-atlas/blob/bcb06c64537caf98875e42c44d8d39a3ad80b389/five/proof.pdf) gives E on the smaller support. Penalizing omitted arcs lifts its families, contradicting strict separation.

Otherwise contract $U$ at each **prelimit** flow. For input values on $U$, extend them by zero to $y$, add $Ty$ to the external drive, solve on the quotient, pull back and add $y$. Modulo constants this affine construction only depends on the input modulo constants by the tail-shift rule. For the actual restriction it recovers the prelimit response: sum the equations over $U$ to get the collapsed row.

Use instead the limiting restriction. Mix over internal exposed families by E on the support component. For each such input apply E on the quotient to its modified drive. Expand with the internal tree rooted at the internal root or at the tail of the exit. At external roots the added drive at the chosen exit is exactly the drive sum of that internal tree. Prioritize the number of internal support arcs, quotient score and internal score in that order; finite comparisons realize this by a single score. This yields the desired mixture by affinity. These outputs approach the original responses modulo constants, since the same tree bound gives uniform continuity in the quotient drive, independent of its rates. Closedness contradicts the separation. A positive maximizer follows.

\newpage

# 8. The three certificates

Use these operators on $Z,H$ in §5:
$$
\begin{aligned}
 P_{1126}&=\partial_u,\\
 P_{1136}&=v(\partial_u-\partial_v)+b\partial_b,\\
 P_{1366}&=(v+ub)\big[(4+3v)I-b\partial_b\\
          &\hspace{48mm}{}-v(1+v)\partial_v-uv\partial_u\big].
\end{aligned}
$$
The factor $v+ub$ changes which terms are combined. For each nonzero coefficient $(k,F)$ of $P(Z,H)$ we check $k>0$ and
$$
                   Fd/k\in\operatorname{conv}\{Vd\}
                   \quad\text{for every }d.
$$
Such pairs form a cone with zero, by mass-weighted averaging. Besides $(1,V)$ use additional pairs $(l,G)$, $l>0$, certified by [Titov's quadratic test](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md), §5. With $D_i=lV_i-G$, check the polynomial identity
$$
                 \sum_{i,j} c_{ij}(p^\top D_i d)(p^\top D_j d)=0
$$
for nonnegative integers $c_{ij}$ not all zero. Indeed, if the desired inclusion failed for this additional pair, strict separation would make all factors positive for some $p,d$. Each $(k,F)$ is a nonnegative combination of the basic and additional pairs. At least one nonzero term has exponent zero in $v$. Summing with the nonnegative monomials gives positive $z$ and the inclusion of §6. This proves E on all three graphs, subject to the exact checks of §10.

\newpage

# 9. From three graphs to the theorem

[Seven tests](https://github.com/DelicateNorman/pc-90325-atlas/blob/bcb06c64537caf98875e42c44d8d39a3ad80b389/threecover/proof.pdf), §§9–13, gives E on eight of the fifteen strong orientations of $K_{3,4}$ up to isomorphism. D covers four others and §8 covers the rest. This permits a direct undirected minor argument.

Forget directions and multiplicities. Work in each block separately, including bridges. Call vertices of block degree at least three terminals. Form $J$ on them by joining distinct terminals linked by a path with only degree-two internal vertices. **E holds if in each block at least one condition holds:**

1. cycle rank at most five, or at most six terminals;
2. $J$ has a vertex cover $S$ of size at most three.

The first condition and gluing at cut vertices follow from the rank-five paper, §§11–13. There a failure in a block forces a minor with a failing strong simple orientation on $n\ge7$ vertices, minimum degree at least three and at most $2n-2$ edges.

Under condition 2 each connected branch set of that minor contains a terminal: a connected set of degree-two vertices has at most two external neighbors. Every component off $S$ contains at most one terminal, since consecutive terminals on a path avoiding $S$ would give an uncovered edge. Thus the branch sets missing $S$ are independent. At most three meet $S$, so each of the others must have all three as neighbors. Then $3(n-3)\le2n-2$, forcing $n=7$ and precisely $K_{3,4}$, impossible.

In §1 the original cover also gives a cover of $J$ of no larger size. Keep its terminals. Each degree-two member on a link can be replaced by an endpoint of that link, since its chain is forced in both directions. $\square$

\newpage

# 10. Exact checks

Run **python3 -B twins/response.py** from the repository root. See the guide for earlier inputs. The columns below are the code, scores, terms in $(Z,H)$, additional pairs, nonzero output terms, and output terms surviving at $v=0$.

| Code | Scores | Input | Added | Output | Survive |
|--:|--:|--:|--:|--:|--:|
| 1126 | 82 | 472 | 23 | 323 | 142 |
| 1136 | 76 | 398 | 17 | 339 | 96 |
| 1366 | 82 | 420 | 48 | 591 | 110 |

The program checks §§4–5, verifies strict winners by enumerating all trees with zero scores on the reference arcs, and expands §8 over the integers. Completeness of the score lists is unnecessary. There are 88 identities with 6513 product weights and 1253 output terms with 5774 mixture weights.

**trees.py** independently enumerates six-arc subsets, checks all response entries by cross multiplying with the direct tree products, differentiates symbolically and checks the mixtures by matrix multiplication. It checks the identities on products of units and two-unit sums in both vector spaces (315 points per identity, sufficient by polarization). **controls.py** rejects 2618 corruptions or omissions and tests the criterion on all 906 labelled strong orientations and their subdivisions. These checks share data and some routines.

**Context.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement; [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), [binary cuts](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L528-L551). Our theorem includes bipartite graphs with one part of size three. We do not construct a universal cut score or a law independent of the drive.

Equal contributions. See the guide for code and licenses.
