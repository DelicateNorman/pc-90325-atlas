# Seven tests for fixed-drive response

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Result

Take a finite strongly connected loopless jump network with positive rates, allowing parallel and opposite arcs. Fix any real perturbation of log rates. A family chooses an in-tree at every root. It is unique if its total arc counts determine it, and exposed if one additive arc score makes its trees strict maximizers at their roots. Summing comparisons shows that exposed implies unique.

We prove [Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) with exposed families on **every all-merge orientation of $K_{3,n}$**, of arbitrary size and at arbitrary positive rates. For three hubs, each peripheral has just one exit to a hub and one entrance from each of the other two. No restriction on the stationary currents or the shares is needed here. The law can depend on the perturbation.

We also prove it on three mixed seven-vertex graphs that **do not** always admit one law for every perturbation simultaneously. This gives mixed examples of unbounded size with that distinction.

More generally, the universal fixed-perturbation question on graphs with vertex cover at most three reduces exactly to seven explicit orientations on seven vertices. A failure must involve one of these orientations as a subgraph. We extend the result to subdivisions and to blocks in §3. We do not decide the seven tests or unrestricted C.

\newpage

# 2. Definitions and the tests

Write $W_e\exp(\lambda d_e)$ for the perturbed rates and $\pi$ for the stationary distribution at zero. The directed tree formula gives the stationary log response
$$
            x=(I-\mathbf1\pi^\top)P d ,
$$
where $P$ is the matrix of rooted arc probabilities. At root $r$ each vertex other than $r$ chooses one outgoing arc leading eventually to $r$. Weight each such tree by the product of its rates at zero and normalize at $r$.

Write **C** for the property that, for every $W,d$, one can replace $P$ here by a mixture of the indicator matrices of unique families. Write **E** for the same property with exposed families. These are graph properties. One distribution must work at all roots; it can depend on both inputs. Centering is equivalent to working modulo constant vectors.

**Encoding.** Orient $K_{3,4}$ with hubs $0,1,2$. Write one digit per peripheral: the sum of $1,2,4$ respectively for hubs sending an arc to it. All remaining incident arcs point toward hubs. A strong orientation uses digits 1 through 6. Sort and take the least string under all hub permutations. Each string represents one graph: degrees distinguish the two parts.

The list left by our reduction is
$$
       \mathcal L=\{1126,1136,1234,1255,1256,1356,1366\}.
$$
No case here is claimed necessary individually. These are remaining tests, not counterexamples.

\newpage

# 3. Block formulation

Forget directions and collapse multiplicities to form the simple graph. Work in each block separately, counting bridges as blocks. Degrees, paths, and the arcs over a block are local to that block.

Call vertices of degree at least three **terminals**. In a block with terminals, join two distinct terminals in a simple graph $J$ if a path connects them with all internal vertices of degree two. Direct adjacency counts. We care about blocks where some set $H$ of at most three terminals meets every edge of $J$. A **copy** of a test uses seven distinct terminals and directed paths for its twelve arcs, internally disjoint with all internal vertices of degree two. Extra arcs are allowed. For an ordinary vertex cover of size three, a direct subgraph statement holds as well (§7).

**Theorem.** Fix any subset $S$ of $\mathcal L$. Allow blocks of either kind:

1. the simple block has cycle rank at most five or at most six terminals;
2. $J$ has a cover as above and every test in $\mathcal L$ occurring as a copy belongs to $S$.

Then the following are equivalent:

- C holds for every network so allowed;
- E holds for every network so allowed;
- C holds on the orientations in $S$.

In particular take $S$ empty for an unconditional positive result, or for a given graph take $S$ to list just the tests seen in its blocks of the second kind. The equivalence is about the **whole class**. For a single network, passing its tests suffices. We do not assume C passes to all subgraphs.

\newpage

# 4. A directed reduction

We use our [rank-five theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/5bb7485f1569a57744ebf2a74fc63eb66e635fdf/five/proof.pdf) (**F**), Theorems 1–2. In particular blocks of the first kind satisfy E, and any failure of E has directed arc cycle rank $m-n+1\ge6$. We recall the minimality argument from F, §§11–13 and the [base paper](https://github.com/DelicateNorman/pc-90325-atlas/blob/5bb7485f1569a57744ebf2a74fc63eb66e635fdf/base/proof.pdf), §§1–5, because **directions matter** in this application.

Suppose a strong block fails E. Allow three operations, keeping strong networks:

1. take a strongly connected subgraph, allowing omitted vertices, arcs and parallel copies;
2. contract any strongly connected set of vertices, keeping external arc identities and discarding internal arcs;
3. suppress a directed series vertex with just one entrance and one exit and distinct neighbors, replacing the two arcs by the shortcut.

Among failures obtainable by these operations minimize vertices, then arcs. Rates and drives are free. Call the result $D$. We claim
$$
       D \text{ is a simple orientation},\quad
       \delta\ge3,\qquad n\ge7,\qquad n+5\le m\le2n-2, \tag{1}
$$
where $\delta$ is the minimum undirected degree. Minimality is over descendants, not just graphs of some cover number. We must not use arbitrary undirected contractions to track the directions of a putative obstruction.

Multiplying rates at each tail by the corresponding stationary mass gives a positive circulation $q$. This preserves all rooted probabilities, since all nonroot tails occur once. For tail-minus-head incidence $B$ and the map $T$ copying vertex entries to the tails of arcs, stationarity and its derivative read
$$
                Bq=0,\qquad B\,\mathrm{diag}(d+Tx)q=0 .
$$
These equations determine $[x]$ modulo constants by irreducibility.

\newpage

# 5. Why the density bound applies

Fix a separating drive $d$ and zero-sum functional $u$ on $D$ with $u^\top x$ above all exposed values, and maximize over positive circulations of sum one. Pinned responses remain bounded by $2(n-1)\|d\|_\infty$ by the tree formula. Take a convergent subsequence of flows and pinned responses.

If the limit flow has proper support, choose a nontrivial component there. It is strong by circulation, and its internal response is the restriction of the limiting response by §4. If spanning, use minimality and penalize missing arcs. Otherwise, for each prelimit flow contract this vertex set in the original $D$.

In detail, for internal values $b$ extend by zero, add $b_i$ to the external drive at tail $i$, solve on the quotient with the prelimit external flow, pull back and add the extended $b$. This affine map on classes recovers the prelimit response for $b$ its restriction, by summing the equations on the contracted set. For $b$ the limiting restriction, the result is in the exposed hull. Indeed mix over exposed internal trees by minimality; for each internal family apply E on the quotient with the modified drive. Expand at the internal root or the tail of the sole external exit. Prioritize the number of supported internal arcs, then quotient score, then internal score. This exposes the expansion. The tree bound gives a common Lipschitz bound on these maps, contradicting separation in the limit.

Thus there is a positive maximizer. The stacked matrix in §4 has kernel dimension one: otherwise move the flow at fixed $x$ to a first zero and use the same argument. Thus $m\le2n-1$. At equality delete one row per block and append normalization. This square system is invertible. It stays solvable with positive flow for $x+\epsilon u$ at small positive $\epsilon$, impossible. Hence $m\le2n-2$.

\newpage

# 6. Simple orientations and models

The parallel, opposite and series arguments of F, §§11–12 only use §4's operations:

- Collapse parallel arcs, averaging the drive proportionally to flow. Lift by sampling one representative per bundle for all roots and penalizing the others.
- Subtract the common flow on an opposite pair. Tree weights are affine in that common flow. Constant terms vanish unless the balanced remaining support is spanning and strong. Linear terms use a marked internal arc and are exactly expansions from the pair contraction, with the internal arc forced toward the internal root or the tail of the exit, as in §5. The balanced tree masses are root-independent, also coefficient by coefficient, so the two parts mix.
- A degree-two vertex in the resulting orientation is a series vertex. For $a\to z\to b$ retain the first drive on the shortcut. Other-root trees lift with $z\to b$ forced. At $z$ use the reduced tree at $a$ and insert $a\to z$. This gives the needed difference $x_z-x_a=d_{az}-d_{zb}$ and preserves comparisons.

These exclude all three reductions by minimality. Combining the two arc bounds gives (1).

**Model invariant.** Each vertex of $D$ is represented by a disjoint connected set in the original block, and each surviving arc by a directed original arc crossing the corresponding sets. Inside each set, every entry point can reach every exit point by a directed walk, possibly empty. This holds initially on singletons. It survives deletions and strong contractions, since directed paths in the contracted network portion lift by the invariant. For series suppression merge the series set with its predecessor, keeping the outgoing crossing as the shortcut. All surviving entries are into the predecessor set, and can also reach the new exit via the former incoming arc. Thus the invariant holds throughout.

\newpage

# 7. Why the graph must be smaller than eight

First consider an ordinary vertex cover of size at most three. At most three model sets meet the cover. The rest are singletons, mutually nonadjacent. Since $n\ge7$ and the minimum degree is at least three, there must be exactly three sets meeting the cover, and every remaining vertex is adjacent to all three. Consequently
$$
                 3(n-3)\le m\le 2n-2 .
$$
This gives $n=7$, $m=12$, and no edges among the three sets meeting the cover. Each of the four other vertices has all three original cover vertices as neighbors, one per model set since there is exactly one cover vertex in each. All directions are present on the original vertices. Thus $D$ is a directed subgraph.

For §3's second kind of block, take the cover $H$ of $J$. Each component off $H$ in the original simple block contains **at most one** terminal. Otherwise two consecutive terminals along a path there are adjacent in $J$. Each model set contains a terminal: a connected set of vertices of degree two has at most two distinct external neighbors. Thus model sets missing $H$ belong to different components off $H$. They again form an independent set. The identical count gives $K_{3,4}$ with one member of $H$ per hub set and one terminal per peripheral set.

The degree count alone would give only an undirected minor. The next step recovers directions without treating an arbitrary undirected contraction as a valid operation on tree families.

\newpage

# 8. Restoring the paths

Call the designated member of $H$ in each hub set its center and the unique terminal in each peripheral set its center. In either kind of set, a walk connecting crossings for two **distinct** neighbors must pass through its center:

- In a hub set, if neither endpoint already is the center, the endpoints lie off $H$ in different components, since they are linked to distinct peripheral sets. Only the center in that hub set can connect them.
- In a peripheral set, the paths from its central terminal run through degree-two vertices up to the next terminals. Each of the three distinct hub neighbors needs a separate arm. More explicitly, a connected portion of the set avoiding the center lies in a chain of degree-two vertices. It can have a crossing only at its outer end, since the inner end leads to the center inside the set. It cannot carry crossings to two hubs.

For each directed crossing, use a crossing in the opposite role at each end. They exist by strong connectivity and use distinct neighbors at that end because $D$ is a simple orientation. By §6 there is a directed walk to the given crossing from the previous one, and from it to the next. By the center property we obtain a directed path from the tail center to the head center along the given crossing.

Its interior contains no other terminal: until reaching the hub center the path stays in the component off $H$ of the incident peripheral, which contains just its peripheral center. The same applies in reverse when the hub is the tail. Take paths simple by deleting repeated segments. Their interiors cannot meet, since a chain of degree-two vertices determines its unordered terminal pair, and no pair repeats. This is the required copy.

\newpage

# 9. Fifteen orientations

We count 906 labelled strong orientations, in the classes below. The last column is both the number of unique and the number of exposed families.

| Code | Labelled | Totals | Unique |
|:--|--:|--:|--:|
| 1116 | 12 | 3050 | 72 |
| 1124 | 36 | 9639 | 70 |
| 1125 | 72 | 2782 | 52 |
| 1126 | 72 | 8065 | 82 |
| 1136 | 72 | 3927 | 76 |
| 1166 | 18 | 9197 | 124 |
| 1234 | 72 | 8918 | 82 |
| 1235 | 144 | 2595 | 51 |
| 1255 | 72 | 3875 | 76 |
| 1256 | 72 | 9923 | 101 |
| 1336 | 72 | 1694 | 52 |
| 1356 | 72 | 5362 | 82 |
| 1366 | 72 | 4488 | 82 |
| 1666 | 12 | 2390 | 72 |
| 3356 | 36 | 3493 | 70 |

Enumerate all $6^4$ strings and check reachability from every vertex. At each root enumerate all choices of a successor at each other vertex, retaining exactly those leading to the root. In lexicographic arc order (tail first) omit the first arc per tail, retaining five chords. The remaining choices and the root determine the whole tree. Totals on the five chords also determine full totals since each tail occurs six times.

\newpage

# 10. From counting to proof

Accumulate multiplicities of the five totals by adding one root at a time, encoding them in base seven. Count the totals of multiplicity one. For the listed score vectors on chords, extended by zeros, check all tree comparisons and distinctness of the resulting families. The numbers match exactly, proving equality of the two family sets since exposure implies uniqueness. No assumption about the general converse is needed.

Five codes already have E from previous results, in fact with a common law across drives:

- 1124 consists of splits and is covered by [the three-hub theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/5bb7485f1569a57744ebf2a74fc63eb66e635fdf/hubs/proof.pdf).
- 1116, 1166, 1666 are aligned mixed orientations, with each split entered from and each merge exiting to the same hub. Apply [the mixed theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/5bb7485f1569a57744ebf2a74fc63eb66e635fdf/aligned/proof.pdf).
- 3356 consists of merges. Two of the three exit groups are singletons. Apply part 2 of [the circulating current theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/5bb7485f1569a57744ebf2a74fc63eb66e635fdf/current/proof.pdf), with **no** rate condition.

The three additional cases proved next are **1125, 1235 and 1336**. In the three-hub paper, §§10–11, each of them has explicit rates refuting the common-law strengthening. Thus our new positive conclusions must allow different laws for different perturbations. Unlike that earlier negative test, the new computation does not work just with a specified rate assignment.

The other seven codes are precisely $\mathcal L$.

\newpage

# 11. Polynomial targets

Fix one of these three additional graphs. Subtract the reference drive at each tail from the drives at that tail. All trees at a root lose the same amount, so the representation problem is unchanged. Write $d'$ for the five remaining drives. For a score family let $V_i$ be the $6\times5$ matrix of its chord indicators after subtracting root row zero and omitting that row.

Write $q$ as a nonnegative combination of directed simple cycles with coefficients $t_j$. Indeed subtract the least flow on a positive cycle repeatedly, decreasing the support at each step. There are six cycles on each graph here; lengths four and six suffice by bipartiteness and simplicity.

Expand each tree product in the $t_j$. For each monomial $t^\nu$ its total coefficient over trees at a root is $k_\nu$, independent of the root by balance. Equivalently, the tree sums are equal for positive cycle weights by uniform stationarity, hence identically equal; we check this too. Let $H_\nu$ be the coefficient-weighted sum of chord indicators, differenced by root exactly as for $V_i$.

The target is
$$
        \frac{\sum_\nu t^\nu H_\nu d'}{\sum_\nu t^\nu k_\nu}.
$$
It suffices to put $H_\nu d'/k_\nu$ in the hull of the $V_i d'$ for each nonzero term, or to treat some terms together with the same normalization by their combined mass. The outer averaging uses nonnegative masses $t^\nu k_\nu$, **not** separate weights chosen at different roots.

\newpage

# 12. Two exact identities

Use the linear and quadratic tests of [Titov](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md), §5. For a term with mass $k$ and matrix $H$, put $D_i=kV_i-H$. The certificates have one of the following forms with nonempty lists of positive integer weights:
$$
 \sum_i a_i D_i=0,\qquad\text{or}\qquad
 \sum_{i,j} b_{ij}(u^\top D_i d')(u^\top D_j d')=0 .
$$
The second equality is a polynomial identity in six coordinates of $u$ and five of $d'$. If the required inclusion failed for a drive, strict separation would give $u$ making every factor positive, contradicting either test. We never infer a matrix mixture from the second test.

The program **verify.py** expands all products by picking a containing cycle for each arc in a tree. It checks the quadratic identities by collecting unordered pairs of root indices and unordered pairs of chord indices. These pairs index all possible monomials in the two independent vectors.

| Code | Terms | Set aside | Linear | Quadratic |
|:--|--:|--:|--:|--:|
| 1125 | 253 | 0 | 244 | 9 |
| 1235 | 263 | 0 | 249 | 14 |
| 1336 | 253 | 126 | 117 | 10 |

Thus 1125 and 1235 are done. For 1336 the terms set aside are a whole constant coefficient in one variable, not a choice of terms based on signs at a particular drive.

\newpage

# 13. The missing edge of 1336

Use the ordered masks $(3,3,5,2)$ on vertices $3,4,5,6$. In tail-first notation the arcs are
$$
        03,\ 04,\ 05,\ 13,\ 14,\ 16,\ 25,\ 32,\ 42,\ 51,\ 60,\ 62.
$$
The cycle $1\to6\to2\to5\to1$ is the only directed simple cycle containing arc $62$. This is also clear since $2\to5\to1$ is forced and 6 has just one entrance. Call its coefficient $\tau$.

The 126 terms with no $\tau$ give exactly the tree sums and indicator numerators at the flow obtained by setting $\tau=0$. This is a nonnegative circulation supported on at most eleven arcs, since $62$ disappears. If the mass is zero there is nothing to represent; the uncentered numerators are also zero. Otherwise at least one spanning tree exists. Since every positive arc lies on a directed cycle, the support is strongly connected. Its directed cycle rank is at most $11-7+1=5$.

Apply F, Theorem 1 to that support, with the original drive after the tail shifts of §11. Exposed families lift by penalizing unused arcs, since support trees exist at every root. This represents the whole group of terms at once, with the correct differences even when some of the original reference arcs have disappeared. These additional families need not be found by a search in this step. The other 127 terms pass §12. This proves E for 1336.

\newpage

# 14. Conclusion and examples

If C holds on $S$, so does E there by §9. A failure on any block of the second kind would give $D$ from §§4–8. This is impossible: all fifteen orientations either pass by §§10–13 or, if they occur, belong to $S$. Blocks of the first kind pass by F. At a cut vertex the root-side tree combines with a tree on the other side rooted at the cut. Tree weights factor and independent local families combine by adding their scores. Each side's mean drive sums agree up to a side constant; these add to one constant at all roots. Thus E holds on the whole class. It implies C, which in turn gives C on $S$ since every member of $S$ belongs to the class. This proves §3. $\square$

For ordinary vertex cover at most three one can instead use §7 directly on the whole graph. In particular, with no arcs between peripherals and each peripheral having one distinct successor, a strong $K_{3,4}$ subgraph using all three cover vertices as hubs must be 3356. This proves the all-merge result, allowing even missing routes, extra arcs among hubs and parallel copies subject to that successor restriction. If there are fewer than four peripherals, the counting argument already rules out the obstruction.

For another example use the masks $1$ repeated $k\ge2$ times, 2 once and 5 once. The only strong four-subset type is 1125, since omitting 2 or 5 misses a hub in the union. This proves E without a size bound. The common-law obstruction in the three-hub paper applies because the split of mask 1 and the merge of mask 5 have different distinguished hubs. This distinction persists at arbitrary size.

\newpage

# 15. Applying the criterion

The optional **recognize.py** takes the vertex count and directed arcs. After checking strong connectivity it splits the underlying simple graph into blocks by depth-first search. For each block apply §3's first test, else follow degree-two chains from every terminal to form $J$, recording also which directed connections are possible along a whole chain. Search for a cover by taking an uncovered edge and branching on its two endpoints, with a budget of three vertices.

With a cover of size below three no copy is possible. With a cover of size three every $K_{3,4}$ in $J$ has exactly these three hubs: its only cover of size three is the side of size three, since otherwise at least four vertices are needed. Thus each terminal outside the cover gives a list of possible digits obtained by checking the three path directions. Different terminal pairs use disjoint chain interiors; multiple allowed directions for one pair give alternatives.

Starting with the empty string, process one terminal at a time. Keep each existing string and also append any one available digit to strings of length below four, sorting after each extension and coalescing equal strings. Use only strings from before the current terminal for extensions. This enumerates the possible four-subsets with their orientations without looping over all subsets. Canonicalize and intersect with $\mathcal L$.

With no uncovered block and no such tests left, §3 proves E. Otherwise the program names the tests on covered blocks and reports separately if a block is outside the criterion. Neither outcome asserts failure.

The checks compare all 906 strong orientations with and without subdivisions, and 48 further cases against explicit embeddings. They include parallel channels, opposite arcs and hub connections, plus separate checks on chains of blocks, bridges and invalid inputs.

\newpage

# 16. Reproduction and scope

Run **python3 -B threecover/verify.py** from the repository root. Python 3.10 or later, standard library only. This verifies the new finite steps in §§9–13 using **data.json**. For earlier proof dependencies, in particular the calculations used by F, see the guide. The computer-assisted arguments are not formalizations.

**Cross-checks.** A second program enumerates all twelve-edge orientations and counts all twelve arc totals by joining two partial inventories. It finds the same 1144 singletons across the fifteen representatives. It compares directed Laplacian cofactors, doubling one arc at a time, to all 769 polynomial coefficient records for the three mixed graphs. An independent evaluation checks each quadratic identity on the products of units and sums of two distinct units in each vector: $21\cdot15=315$ points per identity suffice by polarization. Negative controls reject 1323 changes. Some inputs and routines are shared.

**References.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement, in tail-first notation. [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), [treewidth two](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L444-L452) and [binary cuts](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L528-L551). Our tests concern the full fixed-drive property on the indicated graphs. We do not give a uniform score for every bipartite binary cut. See §§4, 10 and 12 for our earlier work and Titov's tests.

Equal contributions. Software and licenses in the guide.
