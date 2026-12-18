# Three hubs and one law for all drives

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. A positive family and an obstruction

Orient the complete bipartite graph $K_{3,n}$ strongly. Call the side of size three the hubs. Every peripheral vertex has one of six types:

- $S_i$ (split): entered from hub $i$, exiting to both other hubs;
- $M_i$ (merge): entered from both others, exiting to $i$.

<!-- types -->

**Theorem 1.** If all peripherals are splits, at every positive rate assignment one law on simultaneously exposed families reproduces **all tree marginals**. Hence it works for all real drives at once. There is no bound on the number of branching vertices.

**Theorem 2.** For $n\ge4$, if $S_i$ and $M_j$ both occur with $i\ne j$, there are positive rates where even uniquely constructable families cannot do this.

In particular, among strong orientations with at least two distinct split types and $n\ge4$, the universal property holds exactly in the all-split case. With no such restriction, §12 reduces two remaining classes to one test each for the exposed version.

\newpage

# 2. Why match the marginals?

On each arc $e$ put rate $W_e\exp(\lambda d_e)$ with $W_e>0$. For each root choose an in-tree with probabilities proportional to the products of its rates at zero. Write $P_{re}$ for the probability that arc $e$ occurs at root $r$.

A family selects one tree per root; $M$ denotes its indicator matrix. It is **exposed** if a single arc score makes each choice the unique maximizer at its root. Then it is **unique**: any other family with identical column totals would contradict the sum of the strict comparisons at changed roots.

By the directed tree formula and differentiation, the stationary log response is
$$
             x=(I-\mathbf1\pi^\top)P d,\qquad \pi=\pi(0).
$$
[Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks to reproduce this by mixing centered $Md$ over unique families, for **one given** $d$. A law independent of $d$ must match $P$ itself. Indeed centering each column can only lose a constant, and at root equal to the tail that column vanishes both for $P$ and every $M$. The converse is immediate.

Our positive result therefore proves C on the indicated networks, of arc cycle rank $2n-2$ without any size restriction. The negative result concerns only the stronger quantifiers and does not refute C.

## Outline

First reduce the tree laws to choices on a triangle. At each hub a local distribution records both the route to the next hub and the choices made by peripherals off the route. The difficulty is that local preferences must admit a single score for all roots. We budget how often a local choice can change with the root, and then couple the three distributions.

\newpage

# 3. Routes on a triangle

Assume all peripherals split. Label hubs cyclically and write $j=i+1$, $k=i-1$ modulo three. Each hub has at least one peripheral. Normalize rates at each tail to sum to one: the same nonroot factors cancel for all trees at a root.

At $i$ let $t_\ell$ be the probability of entering its peripheral $\ell$, and $p_\ell$ the probability of proceeding from there to $j$. Write
$$
         a_i=\sum_\ell t_\ell p_\ell,\qquad b_i=1-a_i.
$$
With a hub root, sample outgoing choices at all other vertices independently, conditioning on reaching the root. This is exactly the tree law. After suppressing the intermediate steps, the condition is precisely that the two nonroot hubs reach the root. The hubs choose forward or backward independently with probabilities $a_i,b_i$ before conditioning. Unused peripherals do not affect this condition.

For root $i$ all its peripherals choose freely. For root $j$ exclude the two-cycle between $i,k$; for root $k$ exclude the one between $i,j$. Thus the conditional probabilities at $i$ of choosing forward are
$$
 \frac{a_i}{1-b_i a_k}=a_i+K_i,\qquad
 \frac{a_i a_j}{1-a_i b_j}=a_i-J_i,
$$
respectively, where
$$
 J_i=\frac{a_i b_i b_j}{1-a_i b_j},\qquad
 K_i=\frac{a_i b_i a_k}{1-b_i a_k},\qquad D_i=J_i+K_i .
$$

If the root is a peripheral of $i$, take the tree at $i$, remove that peripheral's exit and add its sole entrance. Conversely the entrance is forced and any exit can be restored at root $i$. Summing over exits gives the same tree law by products. This rule also preserves strict optima: the restored exit at root $i$ takes its highest score independently.

\newpage

# 4. The target at one hub

Suppress $i$ on its local parameters and define
$$
 d_\ell=\frac{t_\ell(p_\ell-a)}{ab},\qquad
 h_\ell=\frac{t_\ell p_\ell(1-p_\ell)}{ab}.
$$
These are local coefficients, unrelated to the drive vector. The required arc probabilities at hub roots are
$$
\begin{array}{c|ccc}
 &i&j&k\\\hline
 i\to\ell &0&t_\ell+K d_\ell&t_\ell-J d_\ell\\
 \ell\to j&p_\ell&p_\ell+K h_\ell&p_\ell-J h_\ell .
\end{array} \tag{1}
$$
The other exit takes the complement. Indeed conditional on a forward or backward route, the chance of using $\ell$ is $t_\ell p_\ell/a$ or $t_\ell(1-p_\ell)/b$. Their difference is $d_\ell$. For the exit to $j$, the two probabilities are
$$
 p_\ell+(1-p_\ell)t_\ell p_\ell/a,\qquad
 p_\ell-p_\ell t_\ell(1-p_\ell)/b .
$$
Their difference is $h_\ell$. Mixing in proportions $a,b$ recovers the unconditioned values; §3 gives the changes in (1).

**Reduction to two slots.** With all $p_\ell$ and $a$ fixed, every entry in (1) is affine in the $t_\ell$. Decompose the probability vector at $i$ into a mixture with at most two positive entries per component: any three active columns $(1,p_\ell)$ have a dependence, along which one can move both ways to a first zero. Repeat at each hub, keeping the triangle fixed.

Use two slots with weights $t,1-t$ and exit probabilities $p,q$. A zero slot may be omitted; unused peripherals outside the slots take their default exits with probabilities $p_\ell$. Section 8 details the lift.

\newpage

# 5. Four modes of a local score

Give the four routes (two slots times two destinations) distinct scores. Each slot's **default** is its better destination. Such scores are realized by putting the larger route score on the entrance and the two scores minus that maximum on the exits. Unused slots take their defaults with score zero.

Use these four modes at hub $i$:

- $F$ and $G$: always take the same best route when $i$ is not root, forward and backward respectively.
- $P$ and $Q$: take the best forward route at root $j$ and best backward route at root $k$. The higher of those two routes is forward for $P$, backward for $Q$.

At root $i$ choose both defaults. Record an outcome by
$$
 (1,u_1,u_2,X,Y,H_1,H_2,L_1,L_2,F,G,P). \tag{2}
$$
Here $u$ indicates a forward default. $X,Y$ indicate choosing slot one at roots $j,k$. The $H$ indicate flips to forward at root $j$, the $L$ flips to backward at root $k$. The last entries are mode indicators; mass one determines $Q$.

**Local hull.** For fixed defaults, in a constant mode choose either slot, taking its default; there are no flips. In a switching mode choose slots $l,m$ for roots $j,k$. Require $u_l=1$ in mode $P$, or $u_m=0$ in mode $Q$. Flip only a selected slot with the wrong default.

These conditions suffice. In a switching mode rank the preferred selected route first and the other selected route best to its own destination. If the latter slot is different and prefers the first destination, put that slot's default between the two selected routes. Put any remaining routes below, respecting defaults. This realizes all 24 distinct rows.

\newpage

# 6. How often switching is needed

Reverse the cyclic labelling if necessary to make
$$
 \Delta=\prod_i a_i-\prod_i b_i\ge0,\quad
 R_i=1-a_i b_j,\quad C=\frac{\Delta^2}{R_0R_1R_2}.
$$
Direct substitution gives
$$
 D_i=\frac{a_i b_i R_j}{R_i R_k},\quad
 a_i K_i-b_i J_i=\frac{a_i b_i\Delta}{R_i R_k},
 \qquad 1-\sum_i D_i=C. \tag{3}
$$
In particular $J/a\le K/b\le1$.

For a local pair put $d=d_1$ so $d_2=-d$. Define
$$
 E=\max\{0,\ K h_1+J h_2-Dd-D,\ K h_2+J h_1+Dd-D\}.
$$
Use the following vector as the **mean** of (2):
$$
\begin{aligned}
 &(1,p,q,t+K d,t-Jd,\\
 &\quad K h_1,K h_2,J h_1,J h_2,\ a-J-E,\ b-K,\ J).
\end{aligned} \tag{4}
$$
Its implied $Q$ mass is $K+E$. Each of the two nonzero candidates for $E$ comes from a local constraint. For example a forward flip at slot one needs a switch using slot one at root $j$; a backward flip at slot two needs a switch using slot two at root $k$. The sum of these two usage indicators on switches equals the switch indicator plus $X-Y$. Exchanging slots gives the other constraint.

Section 9 verifies that (4) lies in the local hull. Thus it supplies (1). To see why the three means are compatible we need a uniform bound on $E$.

\newpage

# 7. The cost of the correction

**Lemma.** At every hub $0\le E_i\le C/4$.

**Proof.** Write $p_1=p$, $p_2=q$ and put $A_\ell=t_\ell p_\ell/a$. Each nonzero candidate in §6 is a sum over slots with one choice of each kind:
$$
 K h_\ell-D A_\ell,\qquad
 J h_\ell+D d_\ell-D A_\ell .
$$
The second is $t_\ell(1-p_\ell)(Jp_\ell-Da)/(ab)\le0$ by (3). For the first, use
$$
 p_\ell[K(1-p_\ell)-Db]\le
 (1-p_\ell)(\sqrt K-\sqrt{Db})^2 .
$$
The difference is $(\sqrt K(1-p_\ell)-\sqrt{Db})^2$. Multiply by $t_\ell/(ab)$ and sum using $\sum_\ell t_\ell(1-p_\ell)=b$. Hence
$$
 E\le\frac{(\sqrt K-\sqrt{Db})^2}{a}
 \le\frac{(aK-bJ)^2}{4abD}=\frac C4 .
$$
Here $K\ge Db$, and the last equality follows from (3). $\square$

The probability left after allocating all switches is therefore
$$
                 R=C-\sum_i E_i\ge C/4 .
$$
This includes the case $\Delta=0$, when no correction is possible or needed.

\newpage

# 8. Coupling and exposure

Use disjoint switching events: at $i$, mode $P$ has mass $J_i$, mode $Q$ has mass $K_i+E_i$. On the remaining event of mass $R$ all hubs take $F$. When $i$ switches, require its preferred neighbor to point back to $i$ and the third hub to take either constant mode.

At $i$ this forces $F$ on $Q$ at $j$ and $G$ on $P$ at $k$. We must have enough mass in both modes. Indeed
$$
 \begin{aligned}
 a_i-J_i-K_j&=a_i a_j^2/R_i\ge C,\\
 b_i-K_i-J_k&=b_i b_k^2/R_k\ge0.
 \end{aligned}
$$
For the first inequality use $\Delta\le a_i a_j a_k$, $R_k\ge a_i$ and $R_j\ge a_k$. Thus the first line covers $E_i+E_j+R$ as well. Split each hub's free mass to fill its two remaining requirements. This is possible since both are nonnegative and sum to that free mass. Now sample the local rows conditionally on the modes.

**Scores.** Without a switch the preferred routes form a directed triangle. With a switch they contain a two-cycle. Make the gap between the best routes to the two destinations smaller at the switching hub than at its preferred neighbor, by positive local scaling. For roots in the pair both nonroots follow preferences; for the third root one of the two must break the cycle and it is uniquely best to switch at the designated hub. Thus every root has the required strict optimum.

Use sufficiently low entrance scores for unused slots, sampling their defaults independently. They cannot affect any hub-root choice. For an artificial second slot of weight zero, (1) and nonnegativity exclude its selection in any row of positive mass; delete it. Apply §3 at peripheral roots and mix over the reductions of §4. This proves Theorem 1 subject to §9.

\newpage

# 9. A small finite verification

Use the [integer hull routine](https://github.com/DelicateNorman/pc-90325-atlas/blob/427561505d28fd0f7595e654511c99e7107301e0/rank5/cone.py) on the 24 rows in §5. They have rank 12. There are 44 primitive dual rays $f$, oriented to be nonnegative on the rows. The calculation starts with the dual basis of independent rows and intersects with remaining constraints one at a time. Retain surviving rays and intersections of opposite-sign pairs, then keep maximal sets of tight constraints. This suffices because every new extreme ray arises on a two-face and every higher-dimensional face has fewer tight constraints than its rays. Mass one converts cone inclusion to hull inclusion.

Write $z$ for (4) with $E$ set to zero. Two rays are
$$
 c=1+X-Y-H_1-L_2-F-G,\quad
 c'=1-X+Y-H_2-L_1-F-G .
$$
Here 1 denotes the mass coordinate. Both pass on (4) by definition of $E$. For every other ray test $f(z)\ge0$. If its coefficient $f_F$ on $F$ is positive, test also
$$
 f(z)+f_F c(z)\ge0,\qquad f(z)+f_F c'(z)\ge0.
$$
This covers every possible maximum in §6, since only coordinate $F$ of $z$ changes.

Clear $ab>0$. At fixed $t,p,q$ each test is affine in $J,K$, so use just $(0,0),(0,b),(a,b)$ by (3). For $1-H_1-H_2-F-G-P$ and $P-L_1-L_2$ the cleared values are respectively $K$ and $J$ times $t(1-t)(p-q)^2$. For all remaining tests, replace each variable $v$ by $w/(1+w)$, multiplying by $(1+w)$ to the degree in $v$. All 7,947 tested coefficients in 192 polynomials are nonnegative. Continuity covers the endpoints. This completes Theorem 1. $\square$

\newpage

# 10. Ten obstructions

Consider four peripherals and encode each by the mask of hubs sending arcs into it, the three bits weighted $1,2,4$. Sort the masks and minimize lexicographically over hub permutations. An orientation with no source or sink is strong: otherwise a source and a sink component each need a cycle, hence at least two hubs each.

Enumerate masks 1 through 6, requiring that every bit occurs and is also absent at least once. Keep those including a singleton and a doubleton whose missing bit differs from that singleton. This gives 792 labelled orientations and ten classes:

| Code | Unique families | Separating value |
|:--|--:|--:|
| 1336 | 52 | $-8448/5483016$ |
| 1366 | 82 | $-450/122850$ |
| 1255 | 76 | $-12408/4162158$ |
| 1356 | 82 | $-45/65520$ |
| 1235 | 51 | $-28896/7281792$ |
| 1136 | 76 | $-2100/469224$ |
| 1125 | 52 | $-33792/3902976$ |
| 1256 | 101 | $-30/7200$ |
| 1234 | 82 | $-42/12600$ |
| 1126 | 82 | $-216/60480$ |

Use the positive integer rates and integer functionals in **examples.json**. Section 11 explains the last column, which is strictly negative in every case.

\newpage

# 11. Verification and inheritance

For a functional keep, in order, all arcs except the first at each tail. Subtract row 0, omit it, and flatten by rows. Prepend mass one. This gives 31 entries, five per remaining root plus the mass. Each tabulated functional is nonnegative on this encoding of every unique family and takes the stated negative value on $P$. Thus no common law over unique families exists at these rates.

**Enumeration.** At each root enumerate all single-successor assignments at nonroots and keep those leading to that root. Accumulating totals across roots, store the family for a totals vector only if there is just one way to produce it. A second way marks that vector nonunique, a status inherited by any extension of those two choices. The five retained totals suffice because each tail contributes six times overall. Tree products give $P$ directly; the rates are balanced and the common tree sum is the displayed denominator.

**Larger networks.** Suppose $S_i,M_j$ occur with $i\ne j$. Their two-step paths allow $i$ to reach the third hub and that hub to reach $j$. A shortest path back from $j$ to $i$ in the graph of two-step transitions uses at most two more peripherals. Pad to four if necessary. The induced network on these peripherals and the hubs is strong.

Keep its bad rates. Give all other entrances to omitted peripherals rates tending to zero, holding their exits fixed and positive. At old roots the limiting trees are old trees with one free exit at each extra peripheral. This follows by products; the limiting denominator is positive. If common laws existed throughout, take a subsequential limit in the finite simplex. Zero marginals exclude new entrances at old roots. Restricting to old roots and removing free exits preserves uniqueness: any other decomposition with identical old totals could be lifted keeping all free exits and all trees at new roots fixed. This contradicts §10 and proves Theorem 2. $\square$

\newpage

# 12. Two tests for the remaining classes

For $n\ge4$ there remain only all merges, or splits and merges with a single common index. In the former each merge type occurs by strong connectivity. For **all rates with exposed families**, the universal claim in each of these two classes is equivalent to that on one graph:

- two copies of each of $M_0,M_1,M_2$;
- two copies of $S_0$ and two of $M_0$.

Necessity is immediate. For sufficiency we give the reduction, without deciding these two tests.

Use positive balanced flows $q_{uv}=\pi_u W_{uv}$ as rates, which preserve all root laws. Each peripheral represents two directed paths between hubs. A split carries flows $r_1,r_2$ on its exits and their sum on its entrance; a merge carries these flows on its entrances and their sum on its exit. Write $r=r_1+r_2$. Keep the two proportions fixed per peripheral, and the two **total path flows** fixed per type. Vary the amounts $r$ within a type. As in §4, these are mixtures of choices with at most two positive amounts.

To check affinity for every drive $h$, take any representative $x$ of the log response modulo constants. Balance and differentiated stationarity give zero divergence of the currents
$$
                    q_{uv}(x_u+h_{uv}) .
$$
They determine $x$ modulo constants by irreducibility. At a split or merge with label $w$, write $\bar h$ for the average exit drive weighted by its outgoing flows. Then
$$
             x_w=\sum_{u\to w}(q_{uw}/r)(x_u+h_{uw})-\bar h.
$$
The coefficients here remain fixed. The next page treats amounts equal to zero.

\newpage

# 13. Retaining and restoring peripherals

On a path $u\to w\to v$ assign flow equal to the corresponding path flow. The current leaving the source hub on this path is that flow times
$$
 \begin{cases}
 x_u+h_{uw}+h_{wv}-\bar h & \text{split},\\
 x_u+h_{uw} & \text{merge}.
 \end{cases}
$$
Use the same path current arriving at $v$. For a split the two contributions sum to the current into $w$; for a merge they sum to the current out of $w$, by §12. The hub equations therefore have the fixed balanced triangle operator (on the available paths, which are strongly connected) and right side linear in the amounts. Pin one hub response to zero. This proves affinity there and at all peripherals via §12, formally retaining that formula even at zero amounts.

At each endpoint of the decomposition delete the zero peripherals. The remaining graph has at least one and at most two of each present type. It inherits an exposed law from the indicated test graph: apply the zero-entrance limit of §11 to remove any surplus copies. Restrictions of exposed families here are exposed, since comparisons between old trees can be made with identical free exits.

To restore a deleted peripheral $w$, penalize its entering arcs enough to exclude them at old roots. Use its best exit there. At root $w$, at least one entrance is necessary and exactly one can be attained. Favor one such entrance $u\to w$ by a second priority. The remaining tree is best at $u$ on the old network. These priorities are realized by a single additive score by finiteness.

Sample the favored entrance and exit with the fixed flow proportions. Thus, relative to root $u$, the new tree sum gains $h_{uw}$ and loses the chosen exit drive. Averaging gives exactly §12, with the same choices for every drive. Iterate this lift and mix the endpoint laws. Matching all response differences for every drive gives all marginals by §2, proving §12. $\square$

\newpage

# 14. Scope and checks

Use **python3 -B hubs/hubs.py** from the release root, Python 3.10 or later, standard library. It generates §5, verifies the triangle identities and §9, enumerates orientations, and checks §10 on all unique families. The integer computation forms part of the proof.

The supplementary calculation in **audit.py** obtains the dual list again in slack coordinates. It uses a fixed power of four per odds denominator for the cleared polynomials in §9. It generates the local rows from strict route orders, then checks 1,664 score tables by comparing every tree at all nine roots. Separately it counts the ten examples by all twelve arc totals, joining partial families. The counts give 736 unique families among 86,924,356. Rational stationarity solves reproduce all ten gaps. The tests in **controls.py** compare the marginals directly at 45 networks including balance, nonzero corrections and limiting exit probabilities, and reject 50 damaged inputs. Some routines and data are shared; these are not formalizations.

**Sources.** We use [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement, in tail-first notation, and the distinction between common and fixed-drive laws in [FormalChem](https://doi.org/10.5281/zenodo.25106436), [updated text](https://github.com/FormalChem/FormalChem-Research/blob/4e2033774ece1542f07f35604a2df3e6b25a9db8/manuscripts/fancher-horowitz-tur-arxiv/main.tex). See also [Titov, Theorem 1](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md) on two branching vertices, our [two layers](https://github.com/OpenRSI-Foundation/physics-commons/issues/3129) for one drive and our [rank-five proof](https://github.com/DelicateNorman/pc-90325-atlas/blob/427561505d28fd0f7595e654511c99e7107301e0/five/proof.pdf) for arbitrary size at bounded rank. The two-layer theorem assumes a different graph structure; neither it nor the rank-five calculation is needed here.

The unrestricted fixed-drive conjecture is still open here. Equal contributions. See the guide for verification, attribution and licensing.
