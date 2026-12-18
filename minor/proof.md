# Four tests and the three-square criterion

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Results

A finite strong loopless digraph has rates $W_e\exp(\lambda d_e)$ with $W_e>0$, arbitrary real $d$, stationary law $\pi$ at zero and stationary log derivative $x$. A family chooses an in-tree at every root; $M$ lists their arc indicators by row. It is **unique** if its column totals determine the family. It is **exposed** if one arc score makes all chosen trees strict maximizers at their respective roots. Adding score comparisons gives uniqueness.

**C** asks whether for every $W,d$ we have
$$
                  x\in\operatorname{conv}_M (I-\mathbf1\pi^\top)Md
$$
over unique families. **E** uses exposed families. The law must work across roots but may depend on $W,d$. A **common law** depends on $W$ alone and works for all $d$.

**Theorem 1.** C through cycle rank $\beta=m-n+1\le5$ is equivalent to C on the four Wagner orientations **535, 548, 554, 557** in our census. We prove E on **531 and 533** by a quadratic obstruction to strict separation. The four tests remain undecided here.

**Theorem 2.** On a strong orientation of the Wagner graph, a common law exists at every choice of positive rates **if and only if exactly three squares are directed cycles**. It then suffices to use exposed families. This criterion, tested on the original orientation, also holds after any finite sequence of directed arc subdivisions and parallel duplications. The enlarged graphs need not have bounded cycle rank.

No negative answer for a common law by itself refutes C.

\newpage

# 2. Which orientations?

The Wagner graph is the cycle $0,2,6,5,1,4,7,3,0$ with all four opposite pairs joined. Arcs below are tail first. Use the IDs from the [rank-five list](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/index.txt).

~~~text
531  01 02 14 15 24 26 30 35 47 56 67 73
533  01 02 14 15 24 26 30 47 53 56 67 73

535  01 02 14 15 24 26 30 47 53 65 73 76
548  01 02 14 15 26 30 42 47 53 65 67 73
554  01 02 15 24 26 30 37 41 53 65 74 76
557  01 02 15 24 30 41 47 53 56 62 73 76
~~~

By our [six-test theorem W](https://github.com/DelicateNorman/pc-90325-atlas/blob/01d4cfb7b7f99a86ec3b84d2948dbb909aab6797/wagner/proof.pdf), C through rank five, E through rank five, and C on all six graphs displayed here are equivalent. We use W with its computations and earlier dependencies. The direct proofs below for the first two therefore give Theorem 1. We do not assert minimality of the test set.

**Subdivision types.** W, §2 gives ten possible types of an actual failure of E (and hence also a necessary list for failure of C). Suppression in that reduction preserves failure of E. Eliminating the first two leaves **eight**: the four tests and 317, 321, 323, 331. These last four map to 548, 557, 557, 548 by incoming splits; this changes the graph.

**Symmetries.** There are 27 classes of strong orientations, IDs 531 to 557. Of 432 labelled strong orientations, 32, 208, 160, 32 have respectively 0, 1, 2, 3 directed squares. We count a directed cycle once, regardless of starting vertex. Each square must be consistently directed around its own perimeter.

\newpage

# 3. A minor that must vanish

For either graph take the tree law at each root proportional to products of rates. Subtract the drive on each tail's first arc from all outgoing drives there; this changes all sums at a given root by the same amount for every tree. Retain the four remaining columns in lexicographic arc order. Subtract row 0 and omit it. This represents equality after centering, since both operations have precisely the constants as kernel.

Write $V_\alpha$ for the resulting exposed matrices and $N/Z$ for the similarly reduced tree marginals. As in W, use balanced rates $q_e=\pi_{\rm tail(e)}W_e$ without changing the tree law. The partition sum $Z$ is then independent of root. Each graph has five simple directed cycles. Write $q$ as a nonnegative combination with parameters $t$; every positive circulation permits this by successive cycle subtraction. Enumerating trees gives
$$
                   T=(Z,N)=\sum_\gamma T_\gamma t^\gamma,\qquad Z>0.
$$
The directed tree formula reduces E to $(N/Z)\delta\in\operatorname{conv}_\alpha V_\alpha\delta$ for all reduced drives $\delta\in\mathbb R^4$.

Suppose this fails. For a separator $b$ and real $y$ strictly between the separated values, the linear form
$$
             z:(h,H)\longmapsto yh-b^\top H\delta
$$
is positive on every $U_\alpha=(1,V_\alpha)$ and negative on $T$. Its matrix part has rank at most one. Number the mass 0 and the other coordinates 1 through 28 by row, four per row. In particular the relevant signed minor $q_*(z)$ below must vanish:
$$
\begin{array}{ll}
531:& z_{20}z_{22}-z_{18}z_{24},\\
533:& z_{22}z_{28}-z_{24}z_{26}.
\end{array}
$$

We verify that $T_\gamma$ and the four standard basis vectors for the indicated coordinates lie in $L=\operatorname{span}\{U_\alpha\}$. Thus $z|_L$ retains both the negative evaluation and all four entries needed to evaluate the minor.

\newpage

# 4. Cutting a dual cone

In $L^*$ take the cone $D$ of functionals nonnegative on all $U_\alpha$. It is pointed and full-dimensional by spanning and the strictly positive mass functional. Write $f_i$ for its extreme directions. Put $P_i=f_i(T)$ and polarize the signed minor:
$$
           Q(f,g)=q_*(f+g)-q_*(f)-q_*(g).
$$
Write $Q_{ij}=Q(f_i,f_j)$. Work at a fixed $t$. We will certify $q_*(f)>0$ whenever $f\in D$ and $f(T)<0$.

**Cut lemma.** If the negative region is nonempty, $D\cap\{f:f(T)\le0\}$ is generated by:

1. the $f_i$ with $P_i<0$;
2. the vectors $P_j f_i-P_i f_j$ for adjacent rays with $P_i<0$ and $P_j\ge0$.

Indeed, normalize by evaluation on $\sum U_\alpha$, strictly positive on every nonzero member of $D$. This gives a compact polytope. Its vertices after cutting are surviving vertices and intersections with original edges: a point in the relative interior of a face of dimension at least two cannot be isolated by a single cutting hyperplane within that face. A vertex with $P_j=0$ has an incident edge leading to a strictly negative vertex, since the cone of feasible directions there is generated by edge directions. To see the latter, intersect with a hyperplane separating that vertex alone from all others, sufficiently close to it; the section vertices lie on incident edges by the same face argument. A segment toward a negative point therefore gives a decreasing incident edge. This also covers the equality case in the list.

Two distinct rays are adjacent precisely when no third ray is tight on all their common tight constraints. Those constraints define the smallest face containing both, as their sum is strict on every other constraint.

Any decomposition of a strictly negative point needs a negative generator. So strict positivity of $Q$ on all pairs of negative generators and nonnegativity on all other generator pairs suffice, by bilinearity and $Q(f,f)=2q_*(f)$.

\newpage

# 5. A uniform pair test

Fix a list $I$ containing every index that could be negative. Prove $P_j\ge0$ outside $I$, and check $Q_{ih}>0$ for all $i,h\in I$. For each ordered adjacent pair $(i,j)$ with $i\in I$, choose an integer $a\ge0$ and write
$$
             F=f_j+a f_i,\qquad p=P_j+aP_i.
$$
When $a>0$ prove $p\ge0$ throughout the orthant. At $a=0$ this is only needed on an actual crossing and follows from $P_j\ge0$. Require $Q(F,f_h)\ge0$ for all $h\in I$. At a crossing set $t_i=-P_i>0$ (distinct from the cycle variables $t$). The second generator of §4, divided by $t_i$, is
$$
                    F+(p/t_i) f_i .
$$
This proves all mixed tests with the first kind of generator.

Take two such ordered pairs $(i,j)$ and $(k,m)$, with repetitions allowed. Denote the second shifted form and evaluation by $G,r$. Put
$$
 B=Q_{ik}>0,\quad d=Q(f_i,G)\ge0,\quad e=Q(F,f_k)\ge0,
 \quad g=-Q(F,G).
$$
After multiplying the pair test by $t_i t_k$, the desired inequality is
$$
             Bpr+d p t_k+e r t_i-g t_i t_k\ge0. \tag{1}
$$
It is automatic when $g\le0$. Otherwise the next section gives three sufficient tests, each a single polynomial inequality. We check every pair of potential crossings, even if some cannot occur together.

**Scope.** Signs of the pairings under $Q$ are checked on integer ray data. Polynomial inequalities are in the five nonnegative cycle variables. They are used only as sufficient bounds; we need not infer exactly which ray evaluations are negative.

\newpage

# 6. The three polynomial bounds

For $A=\sum A_\gamma t^\gamma$ write $A^-=\sum\max(0,-A_\gamma)t^\gamma$. In particular $A^-\ge\max(0,-A)$ pointwise on the nonnegative orthant. Use the following tags as in the certificate.

**1.** It suffices that $Bpr\ge gP_i^-P_k^-$, since $P_i^-\ge t_i$ and $P_k^-\ge t_k$ at the crossings.

**5.** It suffices that
$$
           gBpr\ \ge\ (gP_i+d p)^-(gP_k+e r)^- .
$$
Indeed, put $X=g t_i-d p$ and $Y=g t_k-e r$. If either is nonpositive then one mixed term is already at least $g t_i t_k$ in (1). Otherwise the displayed right side is at least
$$
         XY=g^2 t_i t_k-gd p t_k-ge r t_i+depr.
$$
Dropping the last nonnegative term and dividing by $g>0$ proves (1).

**6.** For $i=k$, give a polynomial $X$ with $X+P_i$ coefficientwise nonnegative. Then $X\ge t_i$ where needed. Verify $Bpr\ge g X^2$.

This proves positivity in §4 once the checks pass. By §3 a separator would have zero minor, a contradiction. Hence E holds on each of the two graphs.

## Size of the check

| ID | Rays | In $I$ | Ordered edges | Pairs | Tags 1, 5, 6 |
|---:|---:|---:|---:|---:|:---|
|531|185|6|166|13,861|57, 15, 0|
|533|72|1|31|496|5, 0, 1|

All untagged pairs have $g\le0$. Each graph gives 170 monomials in $T$. For every scalar inequality in the table, the verifier checks the coefficients directly or subtracts weighted monomial multiples of squares after positive integer scaling, leaving nonnegative coefficients as in W, §4.

\newpage

# 7. The last product for 533

Here is the tag 6 test explicitly. The ray numbers are zero-based positions in **proof.json.xz**. With cycle weights $a,b,c,d,e$ in the order given by the tree program, put
$$
 S=a+b+c+d+e,\quad R=e(b+c)(c+d)S,\qquad X=Ra(bd-ce).
$$
In this section the letters denote cycle weights, not the coefficients of (1). The cycles are, in order,
$$
              01530,\quad 014730,\quad 024730,\quad
              026730,\quad 0156730 .
$$

Only $P_{29}$ may be negative. Its sum with $X$ has nonnegative coefficients. At crossings from 29 toward 24 and 31 both shifts are zero. We need $2P_{24}P_{31}\ge X^2$. The relevant polynomials are
$$
\begin{aligned}
P_{24}&=(a+e)(c+d)S\left((bd-ce)^2+ae(b+c)^2\right),\\
P_{31}&=Re(a+b+e)(b+c+d+e).
\end{aligned}
$$
Keeping just the square in $P_{24}$ suffices, since
$$
               (a+e)(a+b+e)(b+c+d+e)\ge a^2(b+c).
$$
Indeed this gives $P_{24}P_{31}\ge X^2$ by multiplication, with no need to divide on any boundary face.

The certificate checks the indicated weaker inequality by subtracting 273 monomial multiples of a square and checking the remainder. This example also illustrates why allowing an upper bound with signed coefficients can be useful: the inequality $X\ge -P_{29}$ is universal, but we only need $X$ to be positive where $P_{29}<0$.

\newpage

# 8. Common laws on the Wagner graph

Let $P$ be the matrix of tree inclusion probabilities. A common law is equivalent to $P=\sum_\alpha\theta_\alpha M^\alpha$. Indeed centering and testing every coordinate drive fixes every column up to a constant, and each column is zero at its tail's root. Equivalently it suffices to match the reduced matrices: first recover the retained columns in this way, then the omitted one at each tail, since a nonroot tail contributes once. This is the distinction between A/B and C in the [FormalChem definitions](https://github.com/FormalChem/FormalChem-Research/blob/793ab1854044ea34411091717c086940c3e70234/lean/Conjectures/FancherHorowitz/Defs.lean#L100-L115).

**Positive cases.** On 538 the rank-five calculation uses 189 linear identities and no exceptional terms. Every coefficient separately belongs to the cone on $(1,V_\alpha)$, hence so does $T$. On 556 the earlier matrix test proves the same inclusion using 255 dual rays in two cells. We check the stronger scope of these certificates and reuse them.

**Negative cases.** For each of the other 25 graphs, **rates.json** gives positive integer rates and an integer linear form nonnegative on every $(1,V_\alpha)$ but strictly negative on $(1,N/Z)$. Here the normalized matrix is obtained by averaging trees separately at each root. For example, in lexicographic arc order:

| ID | Rates | Evaluation |
|:---|:---|---:|
|531|2,42,1,1,1,41,44,10,2,11,52,54|$-59/132132$|
|533|7,9,5,2,1,8,16,6,1,1,9,15|$-1/630$|

The score lists exhaust the unique families here, by the [aggregate-count argument](https://github.com/DelicateNorman/pc-90325-atlas/blob/3970ea201880520f68224d337edded7789bcac49/nine/proof.pdf) in §6 of the nine-test note. We recompute this on all 25, counting 67,180,320 families, 41,546 distinct totals and 912 unique families summed over the graphs. No general converse to exposure is used.

\newpage

# 9. The criterion survives edge replacements

Exactly 538 and 556 have three directed squares. In the displayed numbering both have cycles $01530$, $24762$ and $37653$. The two differ by reversal of $14$. This proves Theorem 2 on the original orientations. For the extension, the criterion is always read **before** any replacements.

**Series.** Replace $a\to b$ by $a\to z\to b$ with $z$ new. For any expanded rates give the old arc the rate on $a\to z$. At old roots the exit $z\to b$ is forced and tree weights acquire its constant factor. At root $z$ take the tree at $a$ and insert $a\to z$ (without $z\to b$). This is a bijection because $a\to z$ is the only entrance, and again the extra weight factor is constant.

Thus a law matching all old tree marginals matches the new marginals by these rules. Exposure lifts by putting the old score on $a\to z$ and zero on the forced exit. Conversely an expanded law projects at old roots. Uniqueness is preserved under projection: another old decomposition with the same totals would lift to another expanded one by leaving the tree at $z$ fixed. To propagate failure, put the bad old rate on $a\to z$ and any positive rate on the exit.

**Parallel.** Replace an arc by distinguished channels, aggregating their rates by addition. For a given old law sample a channel proportionally to rate, shared over all roots. This matches the required marginals by expansion of products. Preserve exposure by putting the old score on that channel and lowering scores of the rest. A unique family upstairs projects to a unique family: for an alternative decomposition downstairs, distribute the channel labels over its occurrences with the original counts. This would contradict uniqueness upstairs. A failing rate can be split into any positive summands.

These arguments compose in any order. They use exposure for the positive cases and uniqueness for the impossibility results. The criterion concerns validity for every rate assignment, not failure at every rate assignment.

\newpage

# 10. Proof inputs and controls

Use W with all its cited proof inputs and computations. From the release root, after its six checks, run the following two additional ones (Python 3.10+ with lzma, standard library only):

~~~text
python3 -B minor/checkm.py
python3 -B minor/common.py
~~~

The first checks §§3–6 and the second §8, including the classification by directed squares. They use W's graph numbering, strict-score lists, cycle order and earlier verifiers. See **minor/README.md** for details.

**Additional controls.** We recovered the same extreme directions via evaluation vectors on the generators. A second adjacency implementation checks rank on the common tight rows. It performs 1,175 tests. Laplacian cofactors reproduce the two graph polynomials, and a second product calculation encodes degree at most 14 by base-16 digits. For the common-law witnesses we separately counted families using full arc totals and solved differentiated stationarity over the rationals. The orientation check counts directed squares by closed walks, on all 432 strong orientations. The programs share some routines and are not formal proofs.

**Sources.** The [problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks for C. See W and the [rank-five references](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/sources.md) for Fancher and Horowitz, FormalChem, Titov and our earlier reductions. We use the [FormalChem manuscript](https://github.com/FormalChem/FormalChem-Research/blob/10a157a6e9d9940ddf73fcf9a82bd85be525b0e2/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L845-L860) for context, without rebuilding Lean. The contribution here is the separator-minor test and two further cases of C, and the three-square classification, not the already known failure of a general common-law conjecture.

Equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh); see the work log.

\newpage

# 11. Reading the criterion

The two positive classes in Theorem 2 share this strip of three directed squares. The two end connections are specified below.

<!-- strip -->

Add $0\to2$ in both cases. Add $1\to4$ for **538** or $4\to1$ for **556**. Among the 27 classes, these alone have the common-law property.

## The four remaining tests of C

<!-- remaining -->

Rim arcs are navy, opposite pairs green. Crossings are not vertices. The failure of a common law at certain rates on each graph does not decide the fixed-drive question.
