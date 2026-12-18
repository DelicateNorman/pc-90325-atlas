# Directional certificates for Markov response

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. New result

The universal fixed-drive question at vertex cover at most three reduces to **three** explicit orientations of $K_{3,4}$:
$$
                        1126,\quad 1136,\quad 1366.
$$
To read a code, label the three hubs $0,1,2$. For each peripheral, add the weights $1,2,4$ respectively of the hubs pointing into it. The remaining incident edges point back to the hubs. Sort the four digits and minimize over hub relabellings. In a larger network, occurrences need not be induced.

We prove the fixed-drive assertion with strictly exposed families on
$$
                  1234,\quad 1255,\quad 1256,\quad 1356,
$$
four of the seven tests in [Seven tests for fixed-drive response](https://github.com/DelicateNorman/pc-90325-atlas/blob/9cf10230f6d4564da01075374f045a106ff68547/threecover/proof.pdf), here called **S**. All four admit rates where no mixture works for all drives at once. We use the first variation of a hypothetical separating maximum and check identities over the integers.

In particular, a strong orientation of $K_{3,n}$ with mutually distinct peripheral digits satisfies the conjecture at all positive rates: each remaining test needs a repeat. The three tests and the unrestricted conjecture remain open here.

\newpage

# 2. Fixed drives

On a finite strongly connected loopless directed graph with rates $W_e\exp(\lambda d_e)$, $W_e>0$, take the stationary log response at zero. Give spanning in-trees at root $r$ probabilities proportional to their products of base rates. A tree has one outgoing arc at each nonroot and paths leading to $r$. By the tree formula the response modulo a constant is the vector of expected drive sums over these trees.

A family picks one tree at each root. A family is unique if its summed arc counts determine it and exposed if some one real arc score makes each tree the sole maximizer at its root. Adding comparisons proves exposed implies unique.

[C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks whether this vector is a mixture of the drive-sum vectors of unique families modulo constants for every $W,d$. Write E when using only exposed families. Equality modulo constants is equivalent to equality after centering with the stationary probabilities. The mixture can depend on both inputs.

For our four graphs, keep five chords, omitting the first arc at each tail in lexicographic order, tail first. Give the reference arcs drive zero by subtracting each reference drive from the drives at its tail. This changes every family by the same vector and preserves the question. Let $d$ now denote the five remaining drives. For each exposed family use the $6\times5$ matrix $V$ of chord indicators with row zero subtracted and then omitted. We work in these root differences throughout.

\newpage

# 3. Locating the maximum

Use the positive balanced flow $q_e=\pi_{\mathrm{tail}(e)} W_e$ as rates, preserving the rooted tree laws because each nonroot tail occurs once. Any positive circulation can be used, and scaling it does not matter. At each root let $Z(q)$ be the tree sum. It is the same at all roots by uniform stationarity. Let $B(q)$ be the matrix of unnormalized tree-weighted chord indicators, differenced as in §2. These are polynomials of degree six in the flows.

If E fails, take $d$ and a separating vector $u$ in six coordinates such that
$$
    f(q)=u^\top B(q)d/Z(q)>\max_V u^\top Vd=:b.
$$
We may assume $q$ is a positive maximizer of $f$ over positive balanced flows. Here is why the compactness step in S §5 applies without any further minimality hypothesis.

These graphs have seven vertices and twelve arcs. Every proper spanning subgraph that is strong has directed cycle rank at most five. A strong subgraph on fewer vertices, or a quotient contracting a nontrivial strong component, has at most six vertices. Thus all the smaller problems used in S §5 satisfy E by [the rank-five theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/9cf10230f6d4564da01075374f045a106ff68547/five/proof.pdf), including parallel channels in a quotient.

In more detail, normalize flows to sum one, and take a maximizing sequence. Root differences are bounded by $12\|d\|_\infty$. Take a subsequence with convergent flows and responses. A boundary limit would have at least one nontrivial component of the positive support. Each is strongly connected since the limiting flow is balanced.

\newpage

# 4. Excluding the boundary

For clarity, let $x$ temporarily denote the full response, pinned at root zero. For signed incidence $A$ (tail positive) and tail copying $T$, the equations
$$
               Aq=0,\qquad A\,\mathrm{diag}(q)(d+Tx)=0
$$
pass to the limit, using the drive on all arcs with zero references. Thus on a positive component $U$ the limiting $x$ restricts to the internal response modulo constants. If spanning, E on this smaller support and penalizing omitted arcs contradict separation.

Otherwise, for each **prelimit** flow use the strong quotient collapsing $U$. For values $a$ on $U$, extend by zero, add the extended tail values to the external drive, compute the response on the quotient with the external flows, pull back, and add the extended $a$. This affine construction on classes gives the prelimit response when $a$ is its restriction, by summing the equations over $U$. Adding a constant on $U$ cancels by the quotient tail shift at the collapsed vertex.

For $a$ the limiting restriction, the result belongs to the exposed hull: mix over internal families by E on the component and apply E on the quotient **for each resulting drive**. Expand with the internal tree rooted at the actual internal root or the tail of the quotient exit. These are exposed by successively prioritizing the number of internal support arcs, quotient score and internal score, as in S §5. The quotient response is linear in its drive and the same tree bound is uniform in its rates. Hence the two outputs converge to one another. Closedness contradicts strict separation, completing §3.

\newpage

# 5. Test by first variation

Use a chart of six directed simple cycles with incidence vectors $C_j$. Write $q(t)=\sum_j t_j C_j$ for nonnegative $t$. Suppose these charts cover all positive balanced flows. Regard $Z,B$ as polynomials in $t$. For a vector of polynomials $w(t)$ define the pair
$$
       (z,H)=\sum_j w_j(t)\,\partial_j(Z,B).
$$

**Criterion.** Suppose on each chart the following hold:

1. For all nonnegative parameters giving positive arc flows, $z>0$.
2. For every coefficient $(k,L)$ of this pair, either it is zero, or $k>0$ and for every $d$
$$
                     Ld/k\in\operatorname{conv}\{Vd\}.
                     \tag{1}
$$

Then E holds. Indeed, in a chart containing the positive maximizer, hold $w(t)$ fixed at that point. Adding a small multiple of $\sum_j w_j(t)C_j$ of **either sign** keeps every arc flow positive and preserves balance. The normalization of the total flow is immaterial by homogeneity. The line need not stay inside the chart. Thus from the quotient rule
$$
                         u^\top H d=f(q)\,z .
$$
On the other hand (1) multiplied by the nonnegative monomials and summed gives $u^\top H d\le b z$. This contradicts $f(q)>b$.

There is no nonnegativity constraint on the individual components of $w$. It is enough to certify one direction per point. In particular we need not represent every coefficient of the original tree matrix.

\newpage

# 6. Certifying the coefficient cone

The pairs satisfying (1) with positive mass, together with the zero pair, form a convex cone. For any fixed $d$ one simply averages the resulting points with weights proportional to the masses. As basic generators use $(1,V)$.

To enlarge the certified list, use the quadratic method of [Titov, §5](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md), also used in S §12. For a proposed additional pair $(k,L)$ with $k>0$, set $D_i=kV_i-L$. Check a nonempty positive integer combination
$$
            \sum_{i,j} b_{ij}
                (u^\top D_i d)(u^\top D_j d)=0
$$
as an identity in **all** six and five coordinates. If (1) failed, strict separation at that drive could make every factor positive. Therefore the additional pair belongs to the cone. This does not give a single matrix mixture across all drives.

For the directional test the data specify the additional pairs directly, together with the identities. Each nonzero derivative coefficient is then verified by an ordinary nonnegative combination of basic and additional pairs. All computations use integers after clearing the supplied positive denominators.

To construct the $V_i$ the verifier uses S's integer scores on the five chords and zero reference scores. It checks all trees at every root and requires a unique winner; completeness of this score list is not needed in §5.

\newpage

# 7. Charts and positivity

**Coverage.** Each graph has only four- and six-cycles among simple directed cycles. Check the entire list. Every nonnegative balanced flow is a nonnegative combination of such cycles: repeatedly subtract the least flow on a positive cycle, eliminating an arc at each step.

For the smaller chart list we use a recursion. Initially all cycles are available and none recorded. Stop successfully if one chart contains all available and recorded cycles. Otherwise find **one** available cycle such that for **every** arc on it the following child succeeds: record the cycle and remove from availability all cycles through that arc.

Indeed represent an arbitrary residual circulation using the available cycles, in the sense that all cycles on its positive support are available. Subtract the minimum flow on the chosen cycle, allowing zero. At least one of its arcs is then zero and the child's invariant holds. Recorded cycles account for all subtractions. A successful leaf suffices by ordinary cycle decomposition of the residual flow.

**Directions and zeros.** In the coefficient expansion replace a monomial $t^\nu$ in $(Z,B)$, for each $j$ with $\nu_j>0$, by $\nu_j t^{\nu-e_j}w_j(t)$ and add the results. The supplied vector polynomials are homogeneous of degree zero, one or two, so each nonzero derivative coefficient has total degree five, six or seven, respectively.

A parameter support gives strictly positive arc flows exactly when the union of its cycles covers all twelve arcs. List **all minimal such subsets** within each chart. On each subset require at least one positive mass monomial using only those variables. By §6 all other mass coefficients are nonnegative. This proves positivity even on chart boundaries where some parameters vanish.

\newpage

# 8. Computation

Run **python3 -B fields/directions.py** from the repository root with Python 3.10 or later (standard library with lzma). The data are **fields.json.xz** and the graph and score entries from S's **threecover/data.json**. The program reconstructs $(Z,B)$ by direct tree products, checks coverage, verifies every identity from §6 in commuting variables, and implements §7.

| Code | Cycles | Scores | Added pairs | Charts | Terms |
|--:|--:|--:|--:|--:|--:|
| 1234 | 9 | 82 | 91 | 4 | 884 |
| 1255 | 7 | 76 | 24 | 2 | 1342 |
| 1256 | 10 | 101 | 164 | 6 | 2754 |
| 1356 | 9 | 82 | 59 | 4 | 1936 |

Terms count nonzero derivative coefficients, summed over charts. The 338 identities have 27118 product weights. The derivative coefficients have 80574 mixture weights. Per chart the output lists cycle indices, an empty subdivision list, degree of the direction, number of nonzero direction entries counted by monomial, number of terms and counts for the minimal supports. All 16 charts pass. This proves E on the four orientations. $\square$

**How the directions were found.** We first tested the original tree coefficients for (1). The successful quadratic tests supplied extra pairs for a conic feasibility search in the direction coefficients. A failed membership test on a derivative coefficient provided a linear constraint for the next search. We recovered integer vectors and exact dependencies on small supports. Neither the numerical optimizations nor their failures are premises of the proof.

\newpage

# 9. Consequences for larger graphs

In [S §3](https://github.com/DelicateNorman/pc-90325-atlas/blob/9cf10230f6d4564da01075374f045a106ff68547/threecover/proof.pdf) replace the seven tests everywhere in the theorem by the three in §1 here. Indeed the reduction there gives an orientation from the seven whenever E fails on one of the covered blocks. The present computation rules out the other four. On each remaining orientation the unique and exposed family sets coincide by S §9, so a failure on that orientation would already refute C there.

Explicitly, fix any subset of the three remaining codes. In the class of S §3 with this shorter test list, universal C, universal E and C on the chosen subset are equivalent. The reverse implication from universal C to the tests holds because the test graphs themselves are in the class. It does not require an inheritance assertion for C on an individual graph.

For an ordinary vertex cover of size at most three use the directed subgraph version of S §7. In particular a graph in this class containing none of the three orientations satisfies E. For a strong orientation of $K_{3,n}$ the three hubs cover the edges. If $n\ge4$, a copy of $K_{3,4}$ must use these hubs on its smaller side because the only size-three cover of $K_{3,4}$ is that side. This proves the distinct-digit assertion in §1. For $n<4$ no copy is possible.

**Another family.** Use $k\ge1$ copies of digit 1 and one each of $2,3,4$. This is strong since 1234 is strong and each additional peripheral attaches in both directions. Any strong four-subset needs 4. Then 1114 misses a hub, while 1124, 1134 and 1234 have codes 1124, 1125 and 1234. Thus every such network satisfies E, with unbounded size and cycle rank.

\newpage

# 10. Independent checks and scope

**cofactor.py** reconstructs each directional polynomial by substitutions $q+\epsilon w$ in arc coordinates with $\epsilon^2=0$, using $w$ here for the flow increment obtained from the cycle field. It computes the directed Laplacian cofactors with outgoing sums on the diagonal. Doubling a chord and subtracting the original cofactor isolates trees using it. Integer matrix multiplication confirms all 6916 coefficient vectors. Polarization checks the 338 identities at 315 points each, using units and pairwise sums in each vector.

This calculation also checks that the six generators of each chart are independent. Each facet not on a zero-arc face has a neighboring chart on the other side by opposite determinant signs. This gives a separate coverage check: a generic segment from a chart interior to an uncovered open ball in the positive cone would first have to leave the union through a facet interior, impossible. The union is closed. **controls.py** rejects 882 damaged inputs or omissions and tests the updated graph criterion on 906 orientations and their subdivisions. These checks share some data and routines and are not formalizations.

**Sources.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement; [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), [binary cuts](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L528-L551). See §§1, 3, 6 for proof inputs. [Our three-hub paper](https://github.com/DelicateNorman/pc-90325-atlas/blob/9cf10230f6d4564da01075374f045a106ff68547/hubs/proof.pdf), §10, gives the common-law obstructions, including 1234. They do not rule out the fixed-drive result. No general binary-cut score or unrestricted C result is claimed.

Equal contributions. See the guide for code and licenses.
