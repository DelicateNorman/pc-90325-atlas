# Tree families with three branching vertices

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Results

In a finite loopless strongly connected directed graph an in-tree at $r$ chooses one outgoing arc at every other vertex, leading eventually to $r$. A family chooses one such tree at **every** root. It is **unique** when its vector of total arc counts determines the family. It is **exposed** when one real arc score makes each chosen tree the sole maximizer at its root. Summing comparisons proves exposed implies unique.

**Theorem 1.** If at most three vertices have more than one distinct successor, every unique family is exposed. The number of vertices and of labelled parallel channels is unrestricted.

**Theorem 2.** Orient $K_{3,n}$ with hubs $0,1,2$ so each of the $n$ peripherals has a single exit to a hub and both other hubs point into it. Let $m_i>0$ count peripherals exiting to $i$. The number of unique families is
$$
                     7(n+1)2^{n-4}m_0m_1m_2 .
$$

**Theorem 3.** On this orientation, if the flows between hubs match in both directions after eliminating peripherals, one probability law on exposed families matches all rooted tree arc marginals. In §§11–15 we prove this on more general networks allowing arbitrarily many hubs.

Theorem 1 uses an integer calculation. We count exposed families directly and then apply Theorem 1. Theorem 3 needs neither earlier theorem nor a computation.

\newpage

# 2. Relation to the open question

For rates $W_e\exp(\lambda d_e)$ with $W_e>0$, weight trees at each root by the product of their rates at zero and normalize. Let $P$ be the resulting matrix of arc probabilities with one row per root. With $\pi$ the stationary law at zero, the directed tree formula gives the stationary log response
$$
                x=(I-\mathbf1\pi^\top)P d.
$$
[Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks whether this equals a mixture of the same expressions with $P$ replaced by the indicator matrices of unique families, for each fixed drive. On the graphs of Theorem 1, restricting the mixture to exposed families is equivalent, without any hypothesis on rates. This equivalence alone does not give existence.

Theorem 3 gives existence for its class, with one law working simultaneously for every drive. This is stronger: a common law must match $P$, since matching all drives fixes each column up to a constant and both versions vanish at the tail root.

**Context.** We use the distinction in [FormalChem](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L850-L861) between the fixed-drive question and the open implication from uniqueness to strict dominance in general. Their size-five computation and the known detailed-balance result address different hypotheses. [Titov](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md) proves a universal common law through two branching vertices. We do not extend that uniform threshold to three.

Our [three-hub paper](https://github.com/DelicateNorman/pc-90325-atlas/blob/0be2f885139c55dc8f2ac8eddf393f71a6092fbc/hubs/proof.pdf), §§12–13, reduced the all-merge question of Theorem 2 to two copies of each type for a universal exposed law. That nine-state test remains undecided at unrestricted rates.

\newpage

# 3. A root in a basin

For Theorem 1, first collapse parallel channels. A unique family cannot use two labels of the same arc: exchange them at two roots. Its projection must be unique, since an alternative with the same totals lifts using the same label on every occurrence. Lift exposing scores by penalizing unused labels. At two vertices the simple case is forced. Otherwise take three hubs including every branching vertex.

Follow the sole exits of all nonhubs. Each reaches a first hub; a cycle outside the hubs contradicts strong connectivity. Call the vertices reaching $i$, including $i$, its basin. Retain every outgoing hub arc as a **label** $e$, with source $u(e)$ and target $i(e)$ the basin of its head. Its route consists of this arc and the forced steps until $i(e)$. A hub tree becomes an in-tree on three hubs using these labels, and conversely: every nonhub exit is forced. Return labels with $u(e)=i(e)$ cannot appear in a hub tree.

For a nonhub $r$ in basin $i$, let $D_r$ consist of labels whose routes visit $r$. These sets are nested or disjoint: a route visiting both vertices orders them along one chain of forced exits.

**Bijection.** A tree at $r$ is exactly a pair consisting of a mark $e\in D_r$ and a tree at hub $u(e)$. From the hub tree remove the exit of $r$ and insert $e$. All paths then reach $r$. Conversely, follow the path from $i$ to $r$ and mark the arc out of the last hub. Delete it and restore the exit of $r$: now $r$ leads to $i$ and then to that last hub. These operations are inverse.

In particular with zero scores off the hubs, if the best tree score at $u$ is $\phi_u$, the quantity compared at $r$ is
$$
                    w_e=s_e+\phi_{u(e)},\qquad e\in D_r. \tag{1}
$$

\newpage

# 4. What uniqueness forces

Fix a unique family. In the encoding of §3 call the hub trees its bases (including the base in each marked pair). Totals on outgoing hub arcs are exactly base counts plus mark counts; the other arc counts are fixed.

**Bases.** All bases with the same root coincide: otherwise exchange two of them, keeping all marks. Among labels with the same source and target, at most one can occur in bases: otherwise exchange two such occurrences. They cannot be in the same base, since their sources agree. Replacement in a base preserves its hub paths. Call labels used in bases **primary**. In a given basin there are at most two, one per outside hub. There is at least one, by the tree rooted at its hub.

**Comparisons.** Write $e>f$ if some $r$ marks $e$ and has $f\ne e$ available in $D_r$. We cannot have $e>f>e$: exchange the entire marked pairs at the two roots. Also $>$ is transitive. If $e>f$ at $r$ and $f>g$ at $t$, the sets meet at $f$. We must have $D_t$ strictly inside $D_r$, since the other inclusion gives $f>e$. Thus $e>g$.

**Same source.** No label can beat a primary of its own source. If it did, exchange the mark with an occurrence of that primary in a base. The required base root at the mark is unchanged and every new choice remains legal.

These exchanges use entire families. In particular the marked pair representation is still valid if a substituted base path uses the vertex of a mark: the inverse in §3 identifies the mark by the path from the target hub.

\newpage

# 5. One comparison per basin

Call $e>p$ a challenge if $p$ is primary and $e$ is not a return label. The previous section implies that the sources of $e$ and $p$ are different.

**Only one primary can be challenged in a basin.** Suppose $e>p$ and $f>q$ for its two primaries $p,q$. Then $e$ has the source of $q$, and $f$ the source of $p$. Change the two marks from $e,f$ to $p,q$, exchanging the two associated bases so their roots match. In the bases replace one occurrence of $q$ by $e$ and one of $p$ by $f$. These substitutions preserve projected paths, even if both occur in the same base. They also work when a replacement is the identity. Totals are restored, but the two marks have changed. This contradicts uniqueness.

If there are challenges, keep one with a maximal challenger $e$ in the strict order $>$ among the challengers. Denote the challenged primary by $p$. Keep both labels and every primary. Replace the root of this comparison by one new vertex receiving just $e,p$ and exiting to the target hub. Send all other kept labels of the basin directly to the hub. If there is no challenge use just the primaries as direct arcs.

<!-- compression -->

The only possible further direct arc in the comparison case is a primary of the challenger's source, if different from $e$. There are no parallel arcs in the compressed graph. It is strong because all hub trees survive, and each new vertex has entrances and an exit.

\newpage

# 6. Uniqueness survives compression

On the compressed graph choose the original hub bases, expanded with the new forced exits. At a new root take its retained mark $e$ with the base at $u(e)$, as in §3.

Suppose another compressed family has identical totals. Decode it into hub trees and marked pairs. Restore those bases on the full graph by the original labels, and use the new pairs at the original comparison roots. Either choice of mark at each new root is available at its original root. Keep the original trees at all omitted roots.

The counts of retained labels on the replaced roots are unchanged because these are exactly the compressed totals on the arcs leaving hubs. No discarded label occurred there, since every base label is primary. Nonhub exit totals are fixed. Distinct compressed families give distinct restored families by §3. This contradicts uniqueness.

## The finite calculation

Number the hubs modulo three. For each $i$ put $j=i+1$, $k=i-1$. Encode incoming labels in its basin by bits:

| Weight | Meaning |
|:--|:--|
| 1 | direct arc from $j$ |
| 2 | direct arc from $k$ |
| 4 | new vertex with entrances from both, exit to $i$ |

Exactly the codes 1 through 6 need be allowed. Take every triple, retain strong graphs, and identify permutations of the hubs with the corresponding permutation of bits 1 and 2. This covers §5, even though not every such graph needs to arise by compression. The code list and exposing scores are in **scores.json**.

\newpage

# 7. Checking every compressed family

The integer program **verify.py** runs from the supplied release without a solver. At each root take every subset of $N-1$ arcs for compressed size $N$. Require distinct nonroot tails and paths reaching the root.

Enumerate the Cartesian product of tree lists and count sums of codes, encoding arc $j$ by $N^j$ from zero. No arc occurs more than $N-1$ times in a family. Thus there is no carry and the singleton sums identify exactly the unique families. For each supplied score require a strict maximum at each root. Check equality of the set of winning sums with the singleton set.

| $N$ | Classes | Families | Totals | Unique |
|--:|--:|--:|--:|--:|
| 3 | 5 | 37 | 27 | 19 |
| 4 | 13 | 942 | 299 | 101 |
| 5 | 15 | 51,344 | 3,503 | 369 |
| 6 | 7 | 1,854,040 | 16,330 | 473 |
| All | 40 | 1,906,363 | 20,159 | 962 |

Thus the compressed family has a strict score $s$. Set the new vertices' exit scores to zero without affecting comparisons, since those exits are forced when present. Use the scores of the retained labels, and compute (1) with the compressed optimum scores $\phi$.

In particular, in each comparison basin $w_e>w_p$. When the challenger has a different primary $q$ of its source, $w_q>w_e$: substituting $e$ for $q$ at a hub root is legal, so $s_q>s_e$, and the source term is the same.

\newpage

# 8. Restoring a single score

Extend the adjusted values $w$ of §7. Within each basin deal first with non-return labels.

1. In a comparison basin place all discarded challengers strictly between $w_p$ and $w_e$, respecting $>$. They are all of the source of $e$. None beats $e$ by maximality, nor can one beat a primary of its own source. The strict order on retained labels is respected: a comparison contradicting it would challenge the other primary, or beat a primary of the same source.
2. Give every other discarded non-return label a sufficiently low value, respecting their order. None beats a primary, and by transitivity none beats a challenger. If the basin has no challenge, no comparison between its two primaries is possible.
3. Insert the return labels respecting the whole order. This is possible since it is transitive: for a label to insert, every already placed upper bound strictly exceeds every already placed lower bound. Return labels cannot occur in hub trees.

Give these labels raw scores $s_f=w_f-\phi_{u(f)}$, using the old $\phi$, and use zero for all forced exits. No step changes a hub optimum. Indeed a discarded challenger is strictly worse than $e$ on the same directed hub connection. Any projected tree using one of the low labels of step 2 can be made worse than the old optimum, since the choices are finite and the other usable scores are bounded above independently of the low cutoff. This also deals with connections absent from the compressed graph.

Thus (1) uses the correct $\phi$. Each original mark strictly wins its comparison and each base tree is the strict winner at its hub. By the bijection these are precisely the required simultaneous optima. This proves Theorem 1. $\square$

\newpage

# 9. Counting all-merge families

For Theorem 2, a channel from $j$ into $i$ means choosing one of the $m_i$ peripherals leading to $i$. Assume generic scores: any strict family permits arbitrarily small perturbations. Set forced scores to zero. Use the best channel on each ordered hub connection, and subtract the higher of the two resulting destination scores at each tail. Call the better destination preferred. The preferred score is zero; the other is minus a positive loss.

There are two cases for the preferred successors.

**Directed triangle.** Two possibilities. Every hub follows its preference except when root. At each target just one source is active, meaning it supplies a channel used in a hub tree. Its best channel must win the mark at its own peripheral: the adjusted score is zero, while the competitor is negative. Every other mark can be freely assigned by lowering the unused channel scores appropriately. Thus the local factor at $i$ is
$$
                         b_i=m_i 2^{m_i-1}.
$$

**Two-cycle.** Let $c$ be the endpoint with the smaller loss, $w$ its partner, $h$ the third hub. At root $h$ the cycle breaks at $c$. At the other roots all nonroots follow preferences. Thus $\phi_c=\phi_w=0$, $\phi_h$ is minus the loss at $c$. The projected family has just one switching hub $c$, using both destinations. The two others use constant destinations. Exactly one target receives two active sources, and the other targets each receive one.

To check the mark rule at a single-source target, at $h$ the route from $c$ beats that from $w$ by the strict loss comparison. At any other such target the active route has adjusted score zero and every competitor a negative score. This gives the same factor $b_i$.

\newpage

# 10. The double target

Write $m=m_i$ at the double target, and divide the counts below by the baseline factor $b_i$.

**If $h$ prefers $w$**, then $i=w$. The incoming channel from $c$ takes precedence: its adjusted score is zero and the one from $h$ is negative. For each of the $m^2$ choices of the two active channels the higher must win at its own peripheral and the other $m-1$ marks are free. The factor relative to baseline is $m$. There are two such projected families per double target (choose $c$).

**If $h$ prefers $c$**, then $i=c$. The two nonswitching hubs both point to $c$. This specifies one projected family; either can be the partner $w$, giving either precedence. If the active channels coincide in peripheral there are $m2^m$ possibilities, since either mark there is allowed. If distinct, at least one active channel must win at its own peripheral. Three of the four pairs of marks are possible there, with all others free. This adds $3m(m-1)2^{m-2}$ possibilities, interpreted as zero at $m=1$. The relative factor is $(3m+1)/2$.

Indeed every stated free mark can be obtained: an unused channel can be placed below both best adjusted scores, or strictly between them to defeat the lower one, subject to remaining below its own maximum. Scores of unused channels of inactive connections may all be lowered. Distinct counted choices give distinct families by §3.

Multiplying by the baseline, the answer is
$$
 \left(\prod_i b_i\right)\left[2+\sum_i\left(2m_i+\frac{3m_i+1}2\right)\right]
 =7(n+1)2^{n-4}m_0m_1m_2 .
$$
By Theorem 1 this counts unique families too. $\square$

\newpage

# 11. Reversibility after eliminating merges

Here is the general form of Theorem 3. Take a connected simple undirected core with any number of hubs. Each edge supports routes in both directions. A route $j\to i$ is a direct arc or passes through one new peripheral with sole exit to $i$. A peripheral may be shared by routes from two neighbors $j,k$ precisely in the following allowed setting: the edges $ij,ik$ lie in the same block and $i$ has only those two neighbors **within that block**. Each peripheral has at least one entrance, all entrances are from hubs, and these are all arcs. Labelled parallel channels are allowed.

Write $Q_{ji}$ for the sum of rates of the first arcs of the routes from $j$ to $i$. Suppose that for some $d_i>0$ on the hubs,
$$
                  d_j Q_{ji}=d_i Q_{ij}=c_{ij}. \tag{2}
$$
Then a common law on exposed families reproduces the entire tree marginal matrix of the **original** network. Condition (2) is only at the base rates; drives need not preserve it.

This is detailed balance on the core. The original graph may have many unidirectional arcs. With three hubs and all merges it gives Theorem 3, since flow conservation at each peripheral passes its entire inflow to its target hub.

**Initial reductions.** Parallel arcs may be bundled by summed rates. Restore one channel per bundle sampled proportionally to rate, shared across roots, and penalize alternatives. This gives the required marginals by products. Treat blocks separately, including bridges. The expanded blocks meet only in their original cut vertices. When two sides meet at $v$, a tree at a root on one side consists exactly of a tree there and a tree at $v$ on the other side. Products factor. Sample local families independently, combining their scores. The assertion follows by induction.

\newpage

# 12. Trees with a peripheral root

Work in one block. Multiply rates leaving $i$ by $d_i$ and normalize each peripheral's exit rate to one. This changes no tree law: each nonroot tail occurs once.

Sample an undirected spanning tree $T$ with probability proportional to $\prod_{ij\in T}c_{ij}$. At a hub root orient $T$ toward the root. On each used connection $j\to i$ select one route with probability proportional to its first arc rate. Insert all forced exits. This is the exact root law by products. To match hub-root **marginals** it suffices, given $T$, to preserve each route distribution separately. We will use a common draw for each directed connection on $T$, whether used at that root or not.

At a peripheral $t$ entering $i$ (that is, $t\to i$), the bijection in §3 applies with any number of hubs. Choose a source $j$ of an entrance to $t$ and use the tree at $j$, removing the exit of $t$ and adding $j\to t$. Each such pair occurs once. All hub partition sums are the same after the above normalization, as seen by summing over routes on $T$. The marginal target therefore comes from the following experiment:

- choose the source proportionally to the scaled entrance rates;
- independently draw the hub-root tree at that source and apply the replacement.

A single-source peripheral needs no decision. The rest of the construction treats two-source peripherals. Their choices need only reproduce this experiment's **first moments**, not its full joint law.

\newpage

# 13. Two attachments

Work independently at each target hub, conditional on $T$. At a hub without shared peripherals choose its routes by their individual probabilities. Otherwise the hub $i$ has just two neighbors $j,k$. Use a slot for each shared peripheral; each remaining route into $i$ gets its own private slot.

Let $a_t,b_t$ be the scaled rates into slot $t$ from $j,k$ respectively, zero on a missing side. Put
$$
 A=\sum a_t=c_{ij},\qquad B=\sum b_t=c_{ik},\qquad
 p_t=\frac{a_t}{a_t+b_t}.
$$
A mark at $t$ specifying $j$ should have probability $p_t$.

**When both edges belong to $T$**, couple their selected slots $U,V$ with laws $a_t/A,b_t/B$ so that $p_U\ge p_V$. In fact sort the slots by increasing $p_t$. On any initial segment $I$,
$$
                  \sum_{t\in I}a_t/A\le\sum_{t\in I} b_t/B:
$$
cross multiply and sum $a_t b_l\le b_t a_l$ over $t\in I,l\notin I$. Taking the same uniform quantile gives the coupling, also for ties.

Use a second independent uniform variable to mark $j$ at every slot whose $p_t$ exceeds it, and $k$ elsewhere. A private slot always marks its sole source. Each actual mark is independent of the selected routes given $T$, giving the required marginal for this case. Furthermore
$$
                 U\text{ marks }j\quad\text{or}\quad V\text{ marks }k.
$$
We use this alternative to assign scores in §15.

\newpage

# 14. A single attachment

**When $i$ is a leaf of $T$**, choose the slot on its one attached edge by the required route law. Mark that slot with the attached neighbor. At every other slot use the probabilities $p_t,1-p_t$.

It is not enough to average the marks without checking their correlations with the tree. Fix a shared slot $t$ at $i$. Condition on the leaf case and on the tree $T'$ left after deleting $i$. The two possible attachments have probabilities $A/(A+B)$ and $B/(A+B)$. Thus the mark is $j$ with probability
$$
 \frac{a_t}{A+B}+\left(1-\frac{a_t+b_t}{A+B}\right)p_t=p_t .
$$
The attached edge and slot can be dependent on this mark.

**Why the dependence is harmless.** The mark selects hub root $j$ or $k$, both outside the leaf. The leaf therefore uses an **outgoing** route from $i$ to its attached neighbor in either case, chosen at that neighbor's group. Its expected indicators are unchanged because the root choice cannot change this direction. The selected slot **into** $i$ is never used by these two hub trees. The new entrance at root $t$ itself has the desired probabilities by the display.

On $T'$ the orientation depends on the mark and $T'$ only. For a fixed attachment the route choices at targets other than $i$ are independent of the mark, and each such individual choice has the same distribution for that directed connection regardless of the attachment. Thus averaging the orientation on $T'$ uses exactly the displayed probabilities. These computations account for every arc; all other peripheral exits are forced. This proves the marginal assertion at each peripheral root.

\newpage

# 15. One additive score

For a target with both edges present, order the edge of one of the successful selections in §13 above its other edge. The request at such a vertex is between two incident edges of $T$ and there is at most one request there. All requests can be met at once. A cycle of distinct comparisons would use distinct vertices and yield a closed trail of distinct edges of the tree.

Give the tree edges distinct positive scores respecting these comparisons. Assign an edge's score to the selected first arc in each direction. Peripheral exits have score zero. All other first arcs initially have very low scores.

At each shared slot the mark must beat the competing entrance. If neither is selected, choose two negative scores accordingly. If a selected arc needs to lose, the marked source has a tree edge into this target with strictly higher score: this is exactly the precedence condition of §13, and the leaf rule never asks the attached selection to lose. If necessary set the other entrance strictly between the two tree-edge scores. Thus the best route on every directed tree edge stays as prescribed, and every route on a non-tree edge has negative score.

At hub roots the chosen trees are now strictly optimal, all with score the sum of the tree-edge scores. Indeed every competing hub tree uses distinct undirected edges, can only lose on retained ones, and loses strictly if it uses a non-tree edge. The equal optimal scores imply by (1) that every peripheral comparison goes to its indicated mark. Hence these are exposed families. This proves Theorem 3. $\square$

In the all-merge case outside (2), the two-copy test of H, §§12–13, still requires a proof or counterexample. By Theorem 1 the two family sets coincide on every all-merge graph, so this universal reduction also applies to the common-law assertion over unique families.

\newpage

# 16. Verification and credits

Run **python3 -B branch/verify.py** from the release root. This checks §7 using standard Python and **scores.json**. The other tests are optional.

**Cross-checks.** A second computation enumerates successor choices, classifies the labelled graphs by explicit permutations, and accumulates full count vectors root by root. There are 198 labelled hub configurations, giving the same 40 classes. We lifted all 643 unique families in six additional examples using the reduction and tested every score against all trees at every root. Other checks reject 119 changes to the data and count five all-merge examples independently. At $m_0=m_1=m_2=2$ the full count gives 330,225,942,528 families, 2,494,368 totals and 1,568 singletons, as predicted. Direct rational tests of §§11–15 on four networks check 598 marginals using 1,053 positive-mass draws. These checks share some data and routines; the finite proof is computer-assisted, not a formalization.

**Sources.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement; [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), including the [current manuscript](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L382-L388) on gluing and detailed balance. We use those ideas on the core and add the joint route and mark construction for the expanded network. See §2 for the uniqueness problem and Titov's use of two basins. For our previous results on [three hubs](https://github.com/DelicateNorman/pc-90325-atlas/blob/0be2f885139c55dc8f2ac8eddf393f71a6092fbc/hubs/proof.pdf) and [mixed orientations](https://github.com/DelicateNorman/pc-90325-atlas/blob/0be2f885139c55dc8f2ac8eddf393f71a6092fbc/aligned/proof.pdf), the all-merge part remained open. No unrestricted solution of C or of the general uniqueness implication is claimed here.

Equal contributions. See the release guide for software and licensing.
