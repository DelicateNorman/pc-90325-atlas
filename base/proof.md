# How many edges can a minimal response obstruction have?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions. Research note for review, 18 December 2026.

## 1. The fixed perturbation

Consider a finite loopless strongly connected network with $n$ vertices, allowing distinguished parallel arcs. Write $e=a\to b$ with tail $a$, rate $W_e>0$ and perturbed rate $W_e\exp(\lambda d_e)$, with all $d_e$ real. Write $x_a=(\log\pi_a)'(0)$ for the stationary response. Brackets $[z]$ denote equality modulo a common additive constant. Equality of brackets is equivalent to equality after centering with any one probability vector, in particular with $\pi(0)$.

For each root $r$ an in-tree selects one arc from each other vertex, leading eventually to $r$. A family selects one such tree $T_r$ for every root. Call it **exposed** if a single assignment of scores to arcs makes each $T_r$ the strict maximum of the total score at its root. This implies that the aggregate arc counts uniquely determine the family: changing any selection would decrease the total score. No converse is used. Set $g_r(d)=\sum_{e\in T_r}d_e$.

**Theorem.** If $n\le5$ **or** $\beta=m-n+1\le4$, where $m$ counts arcs, $[x]$ belongs to the convex hull of the $[g(d)]$ of exposed families. If the same hull inclusion ever fails, a counterexample minimizing first $n$ and then $m$ must be a simple orientation of minimum undirected degree at least three, with
$$
\lceil 3n/2\rceil\le m\le 2n-2.
$$
At that counterexample the two stacked incidence systems in Section 3 have a common kernel of dimension exactly one.

This gives two cases of fixed-$(W,d)$ Conjecture C in [2,3], a precise reading of [1, Eq. (6)]. We use a potentially smaller hull. If C itself fails, an **exposed-hull** obstruction of the indicated kind is necessary. That obstruction need not itself refute C. We do not exchange unique and exposed families.

## Flow coordinates

Let $B$ be the signed vertex-arc incidence matrix (tail positive), $P$ the map copying vertex values to outgoing arcs, and $q_e=\pi_a W_e$. Stationarity and its derivative give
$$
 Bq=0,\qquad B\,\mathrm{diag}(q)(d+Px)=0. \tag{1}
$$
These equations determine $[x]=R_q(d)$ linearly: the homogeneous equation is the stationary equation at rates $q$ with constant stationary vector, simple by irreducibility. Conversely any positive balanced $q$ can serve as rates; a common scale is immaterial. We may therefore work with balanced rates throughout.


\newpage

# 2. The contraction step

We need a way to combine exposed families while accounting for all roots. Let $U$ have at least two and fewer than $n$ vertices. On $U$ take any strongly connected subgraph $H$ of internal arcs. Collapse $U$ to $*$, discard every internal arc and retain each external arc with its identity. Call this strongly connected quotient $K$. The external flows of $q$ are balanced on $K$; denote them by $p$.

For a vector $h$ on $U$ write $\hat h$ for extension by zero, and $J$ for pulling a quotient vertex vector back to the original vertices. Define
$$
 d^h_e=d_e+\hat h_a\quad(e=a\to b\text{ external}),\qquad
 F(h)=[\hat h]+J R_p(d^h).
$$
This affine function depends only on $[h]$: adding $c$ on $U$ adds a tail shift $c$ at $*$, subtracting $c$ at $*$ from the response modulo constants by (1).

**Gluing lemma.** Suppose the asserted inclusion holds on $K$ at flow $p$ for every slope. If $[h]$ belongs to the internal hull of $[g_H(d|_H)]$, then $F(h)$ belongs to the original exposed hull. Moreover if $h=x|_U$, then $F(h)=[x]$.

*Proof.* By affinity we only need one exposed internal family, taking $h$ literally equal to its tree sums. For each exposed family on $K$, expand its tree for the image of root $r$ as follows:

- For $r\in U$, insert the internal tree rooted at $r$.
- Otherwise the quotient tree has one exit from $*$, originally from $a\in U$. Insert the internal tree rooted at $a$.

These are trees: internal paths lead to the root or to the sole exit, and the quotient paths terminate. Their vector of sums is $\hat h+Jg_K(d^h)$, because the exit, if present, carries the entire internal sum. Mixing over quotient families gives $F(h)$.

To see simultaneous exposure, first maximize the number of arcs from $H$, bounded by $|U|-1$ and attained by these expansions. At equality the internal forest is one tree, no other internal arc occurs, and the external choices form a quotient tree. Next maximize the quotient score on the external arcs. This fixes the quotient tree and fixes the internal root. Finally maximize the internal score. These three additive priorities can be combined into one score with successively small positive factors, by finiteness.

For the last assertion write $x=\hat h+Jy$, with $y_*=0$ and $y$ equal to $x$ outside $U$. Summing (1) over $U$ and keeping the outside equations gives the quotient equation for $y$ with slopes $d^h$. Thus $[y]=R_p(d^h)$. $\square$

This argument needs the quotient response for **different** perturbations, one for each internal family. It does not ask for the same convex weights for those perturbations.

\newpage

# 3. Preserving a response while deleting arcs

Suppose the theorem's inclusion fails and minimize $(n,m)$ lexicographically. The one-state case is immediate. Write $s=d+Px$ with a chosen representative of $[x]$. Consider the stacked matrix
$$
 A_s=\begin{pmatrix}B\\B\,\mathrm{diag}(s)\end{pmatrix}.
$$
By (1), $A_s q=0$. We claim that **there is no nonzero nonnegative vector in its kernel with a proper support**.

Indeed, the supported arcs of any such vector $w$ carry a circulation. Each lies on a directed cycle (decompose by successively subtracting the minimum flow on a positive cycle). Thus every nontrivial component is strongly connected and isolated in this support. Choose one, $H$ on $U$. There $x|_U$ is a response representative at flows $w|_H$ for the original internal slopes: both equations (1) restrict to it. There is no requirement that the original flow $q$ restricted to $H$ be balanced.

If $U$ is the entire vertex set, minimality in arcs gives a representation on $H$. It lifts simply by assigning sufficiently negative scores to all omitted arcs; trees staying in $H$ exist at every root. Otherwise $2\le |U|<n$. Minimality in vertices applies both to $H$ and to the quotient of the **original** network. The gluing lemma gives the representation, again impossible. This also handles isolated vertices in the new support.

If the kernel contained $h$ independent of $q$, choose its sign to have some $h_e>0$ and set $t=\min_{h_e>0}q_e/h_e$. Then $q-th$ would be just such a vector. Hence $\operatorname{rank}A_s=m-1$, and every proper subset of columns is independent. Since the two row blocks each sum to zero, this initially gives $m\le 2n-1$.

## The last edge

For $m=2n-1$, the matrix has **full row rank after deleting one row in each block**. This does not itself force a boundary point in the fixed-response fiber. Instead use that a failure persists on a neighborhood. For fixed $d$ and a zero-sum separator $u$, consider the function $u^\top x$ of the positive balanced flow, normalized to sum to one. The next step explains why the full-row-rank case cannot be a maximum, and why its boundary causes no exception.

\newpage

# 4. A maximum cannot escape through a face

By the directed matrix-tree formula, $R_q(d)$ is represented by the vector of expected tree sums at each root, with probabilities proportional to products of $q_e$. Indeed, the stationary weights are the normalized tree sums; the common normalizer disappears in brackets. In particular, for the quotient norm $\|[h]\|=\max h-\min h$,
$$
 \|R_q(d)\|\le 2(n-1)\|d\|_\infty.
$$
This bound is uniform even when some rates approach zero.

Take a strict separating functional $u$ on brackets, so $\sum u_a=0$ and $u^\top x>\max_g u^\top g(d)$. With $d,u$ fixed, take a maximizing sequence $q_j>0$ as above and $x_j$ its responses pinned to zero at vertex 1. By compactness and the uniform bound we may assume $q_j\to w$ and $x_j\to z$. Thus $u^\top z$ still strictly separates. Equation (1) passes to the limit.

If $w$ has proper support, take a nontrivial component $H$ on $U$ as before. A spanning component gives the same contradiction as in Section 3. Otherwise $[z|_U]$ belongs to the internal hull by minimality. Use the original quotient $K$ with **each** positive external flow $p_j$ from $q_j$, and write $F_j$ for its map from Section 2. We have
$$
 [x_j]=F_j(x_j|_U),\qquad F_j(z|_U)\text{ belongs to the original hull}.
$$
With $k=|V(K)|$ their distance is at most
$(2+2(k-1))\|x_j|_U-z|_U\|_\infty$ by linearity and the uniform bound. This goes to zero. Closedness of the finite hull contradicts separation. This avoids assuming any particular relative scale for the vanishing arcs.

Thus $w$ is positive and $[z]=R_w(d)$ is a maximizer. If $m=2n-1$, at this counterexample delete one row per block as in Section 3, then append the row of ones. The resulting square matrix is invertible: the original kernel is spanned by $w$ and $\sum w_e=1$. Replace $z$ in the matrix by any sufficiently close $z'$. The linear system with right side zero except for the final 1 has a continuous solution $w'$ which remains strictly positive. The deleted rows follow by summation. Hence $[z']=R_{w'}(d)$ by (1). Taking $z'=z+\epsilon u$ improves the objective, impossible. This proves $m\le 2n-2$.

\newpage

# 5. Remaining graph reductions

We spell out how the parallel, pair and series reductions related to [3] apply to the centered fixed-slope hull.

**Parallel channels.** Merge parallel arcs, using summed flow and the flow-weighted average slope. Equation (1) is unchanged. For each exposed family of the merged graph, choose one channel per bundle, shared by every tree, with probability proportional to its original flow. Its expected sums are the merged sums. Keep the merged score on the chosen channel and penalize the others. This lifts exposure, excluding parallel arcs at minimality.

**Opposite arcs.** Two states now give only one family. Otherwise for an opposite pair $a\rightleftarrows b$, subtract their smaller flow $t>0$ from both to obtain $q^0$. For each root the tree partition sum and its slope-weighted numerator at $q$ are affine in $t$ for fixed $q^0$: no tree contains both arcs. Their constant terms come from $q^0$. If this is strongly connected on the full vertex set, its response is covered by minimality in arcs. Otherwise these constant terms vanish, since a disconnected balanced support has no spanning tree.

For the linear terms, mark the occurrence contributing the factor $t$. Contract $U=\{a,b\}$ as in Section 2. These trees are exactly expansions of quotient trees with the forced internal pair family (one edge per internal root). The linear coefficient of the denominator is the quotient partition sum; the corresponding ratio of coefficients in the numerator and denominator is the expected sum of these expansions. In brackets this is $F(h)$ for the pair's internal tree sums $h$, hence covered by minimality and gluing. The constant and linear contributions mix with the **same weights at every root**, because partition sums at balanced rates are root-independent by the matrix-tree formula, both for connected $q^0$ and for the quotient. The pair is excluded.

**Degree two.** In an orientation a vertex $z$ of degree two has $a\to z\to b$, $a\ne b$. The flows agree. Replace the path by one distinguished arc $a\to b$ with that flow and slope $d_{az}$. Equation (1) gives $x_z=x_a+d_{az}-d_{zb}$ and leaves the reduced equations on the other vertices. For roots other than $z$, lift by inserting $z\to b$ and replacing the distinguished arc when used by $a\to z$. For root $z$ take the reduced tree rooted at $a$ and insert $a\to z$. These are bijections at each root: reaching $z$ requires its unique entrance. Putting the distinguished score on $a\to z$ and zero on $z\to b$ preserves all comparisons. Lifted sums gain the same $d_{zb}$ at all old roots, with the required difference at $z$. This contradicts minimality.

The degree sum now gives $2m\ge3n$. For $n=4$ the only skeleton is $K_4$; for $n=5$ two disjoint edges must be missing from $K_5$, giving the wheel.

\newpage

# 6. From all rates to a finite calculation

The preceding minimality proof works unchanged **within** the union $n\le5$ or $\beta\le4$. Indeed neither parameter increases in any reduction. In the connected undirected multigraph obtained by forgetting arrowheads but retaining edges, taking a connected subgraph cannot increase cycle rank (extend a spanning tree). Contracting a connected set deletes at least its size minus one in arcs. Suppression lowers $n,m$ by one each. In particular the quotients may have parallel channels, as allowed from the start.

For $\beta\le4$ we have $3n/2\le m\le n+3$, so $n\le6$. When $n=6$ only cubic skeletons with nine arcs remain. Orient the residual skeletons, require strong connectivity, and identify relabelings. This leaves 1, 12 and 11 graphs at $n=4,5,6$, respectively. The rest of this proof uses a finite computation, specified here and implemented by the accompanying **prove.py** with **net.py** and **cone.py**. It uses integer arithmetic; Sections 7–8 explain how to check the results.

## Reduction to chord coordinates

Order arcs lexicographically. Call the first outgoing arc at each vertex its reference, the remaining arcs chords, in arc order. A tree is specified by its chord incidence row $b$: every nonroot with no selected chord uses its reference. Let $\delta$ be the vector of chord slopes minus the corresponding reference slopes. Every tree at $r$ has slope sum
$$
 \sum_{a\ne r} d_{\mathrm{ref}(a)} + b\delta.
$$
The first term is shared by all trees at that root. It suffices to represent the vector of expected $b\delta$ by exposed families, **even before centering** in this finite step. A family gives a matrix $M$ with one row per root. Let $\mathcal A$ consist of matrices obtained by assigning scores in $\{-5,\ldots,5\}$ to chords, zero to reference arcs, retaining only simultaneous strict optima. This subset is sufficient; no completeness assumption about the grid is needed.

## Positive cycle coordinates

Write $q=\sum_j t_j C_j$, $t_j\ge0$, where $C_j$ are the arc indicators of simple directed cycles. List cycles first by length, then lexicographically by their directed vertex list starting with the smallest vertex, numbered from 0. On five of the graphs the code verifies $\sum_{j\in I} C_j=\sum_{j\in J} C_j$ with disjoint nonempty $I,J$. We may then choose some $t_i=0$ for $i\in I$: subtract $\min_{i\in I}t_i$ from each coefficient in $I$ and add it to each in $J$. Monomials containing every index in $I$ vanish on that choice. No particular zero index needs to be fixed.

\newpage

# 7. The cone check

For each tree expand $\prod_{e\in T}\sum_{j:e\in C_j} t_j$. For a monomial $t^\nu$ of degree $n-1$, let $k_\nu$ be the total coefficient over trees at a given root and $H_\nu$ the matrix whose row at that root is the corresponding sum of chord incidences with these multiplicities. The total $k_\nu$ is independent of the root by balance; the enumeration also checks equality. The vector to represent is
$$
 \frac{\sum_\nu t^\nu H_\nu\delta}{\sum_\nu t^\nu k_\nu}.
$$
The denominator is positive. Remove vanishing terms as in Section 6. Set aside the three individual monomials in Section 8 when they occur. We test the remaining polynomial vector $\sum_\nu t^\nu(k_\nu,H_\nu)$ for membership in
$$
 \mathcal K=\operatorname{cone}\{(1,M):M\in\mathcal A\},
$$
where matrices are flattened in row order. This is sufficient: each conical coefficient is a nonnegative mass, and after the exceptional terms are handled the total mass is the full denominator.

## Exact dual tests

Stack the generators as rows of a matrix $D$, rank $r$. Check every coefficient vector against a basis of $\ker D$ to establish membership in the row span. Select $r$ independent columns, an injective projection on that span. In these coordinates the cone is full dimensional and pointed. Its dual is also pointed and full dimensional. Enumerate every $r-1$ independent projected rows and their common normal; retain the orientations nonnegative on all generators. This includes every extreme ray of the dual: fewer than $r-1$ independent active constraints would permit perturbation in both directions off the ray. By polyhedral duality, nonnegativity on those normals suffices.

For each normal, double the scalar polynomial to allow half units. Whenever a coefficient at $\nu$ is negative, find positive units at $\mu,\eta$ with $\mu+\eta=2\nu$. Remove one unit at each endpoint and add two at $\nu$. What has been subtracted from the polynomial is
$$
 t^\mu-2t^\nu+t^\eta=(\sqrt{t^\mu}-\sqrt{t^\eta})^2\ge0.
$$
The verification code tries the available pairs recursively and rechecks that the resulting coefficients are nonnegative. This step is performed separately for each dual inequality. We never need a single pairing valid for all normals.

\newpage

# 8. Three exceptions, treated after fixing the slope

Each exception has three chord coordinates $\delta=(X,Y,Z)^\top$. Write $E_S$ for the indicator column of the root set $S$ and abbreviate a singleton by its root. A list of two linear forms $l_1,l_2$ for $S$ means that both
$$
 (k_\nu,H_\nu+E_S l_i)\in\mathcal K
$$
are checked by the exact span and normal tests. Here $l_i$ is a row vector, displayed by its action on $\delta$. If the displayed pair straddles zero, including an endpoint, mixing those two targets cancels the change **on this $\delta$**. This gives a representation of $H_\nu\delta$ of total mass $k_\nu$. It is enough to have one such pair per monomial. We use zero-based labels and list a monomial by its sorted cycle indices.

**Five states.** Arcs $01,04,12,13,20,24,30,43$; monomial $0123$, mass 4. This graph is [3]'s $G_{5,8}$ under the relabeling $(0,1,2,3,4)\mapsto(2,0,4,1,3)$. The pairs adapt the shift argument of [3, StrictSeparationN5] to a cycle coefficient.
$$
\begin{array}{c|cc}
 S&l_1&l_2\\\hline
 4&-X&Z-X\\
 3&X-Z&Y-Z\\
 \{3,4\}&-X&X+Y-Z
\end{array}
$$
If neither of the first two pairs straddles zero, $-X$ and $Y-Z$ have opposite strict signs. Then $X+Y-Z$ has the sign of $X$ and the third pair works.

**Six states.** Arcs $01,02,14,15,24,30,35,43,52$. We correct the two monomials separately.
$$
\begin{array}{c|c|cc}
 \text{indices (mass)}& S&l_1&l_2\\\hline
 01123\ (7)&2&X-Y&Z-Y\\
 &5&X-Y&Y-Z\\\hline
 01223\ (8)&2&-Y&Z-Y\\
 &5&X&Y-Z\\
 &\{2,5\}&-Y&X
\end{array}
$$
For mass 7 the two second entries are opposites with the same first entry. For mass 8, failure of the first two pairs to straddle zero forces the two first entries to have opposite signs. The remaining pair then works.

The program verifies all sixteen shifted targets. Combining these masses with the ordinary cone contribution proves the desired fixed-slope statement on all residual graphs. This finishes the proof. $\square$

\newpage

# 9. Reproduction and scope

Run **python3 -B prove.py** in the materials directory (standard library, Python 3.10 or later). The program enumerates skeletons by subsets of pairs, orientations by binary choices, and tests reachability at every root. It uses all permutations to identify skeletons and their stabilizers to identify orientations. For each root it tries every assignment of one outgoing arc to each nonroot and keeps just those leading to the root. All cycle and cone labels are reconstructed from the graph. The full table is in **output.txt**.

The independent checks in **audit.py** (SymPy 1.14) compare the graph list to a labeled enumeration using cuts, tree coefficients to derivatives of symbolic Laplacian cofactors with chord markers, and the selected family matrices to direct counts of decompositions. They check dual rays a second way in the space of their slacks on the generators, intersecting the positive orthant successively with the equations for membership in the column space. The auxiliary checks cover 24, 1,170 and 6,780 labeled graphs in the three sizes, and compare 911 coefficient vectors and 16 shifts including checks before monomial removal. They share graph labels, cycle variables and shift data with the proof program. Neither program is a formal proof assistant.

**What is left?** A least exposed-hull counterexample on six vertices would have ten arcs. Larger networks are not reduced to six vertices. The assertion is about one scalar driving parameter at a time; separate parameters need not admit the same mixing probabilities. No claim about a full matrix of responses, the converse to exposure, or optimality of the cycle bound is intended.

## Sources and prior work

1. S. Fancher and J. M. Horowitz, [Topological building blocks of nonequilibrium response](https://arxiv.org/abs/2607.12096v1), 13 July 2026, Eqs. (5)–(8) and supplement. Their rate indices are reversed relative to our tail-first notation.
2. K. Hu (Zenodo depositor; FormalChem Collaboration), [Sharp Dimension and Graph-Minor Thresholds, Adjoint Trilinear Duality, and Machine-Checked Verification of the Fancher–Horowitz Nonequilibrium Response Conjectures](https://doi.org/10.5281/zenodo.25106436), December 2026. The group distinguishes fixed-slope C from the false rate-only A and B.
3. FormalChem, [updated manuscript](https://github.com/FormalChem/FormalChem-Research/blob/793ab1854044ea34411091717c086940c3e70234/manuscripts/fancher-horowitz-tur-arxiv/main.tex), [Lean project and status](https://github.com/FormalChem/FormalChem-Research/tree/793ab1854044ea34411091717c086940c3e70234/lean/Conjectures/FancherHorowitz), checked 18 December 2026. In particular we build on the balanced-flow expansion, the graph reductions for the stronger marginal problem and the shift method on one five-state graph. The preceding proof does not require trusting an external computation or the disputed general uniqueness-to-exposure step.
