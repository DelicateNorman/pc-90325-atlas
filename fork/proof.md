# A forbidden pattern for one response law

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. The result

With three hubs, give every other vertex one exit. Each arc leaving a hub is a label; follow it and then the forced exits until the next hub. Assume each label leads to a **different** hub from its source and every hub connection has a reverse connection. Use positive rates making the **reduced** network of hubs reversible, summing first-arc rates on each connection.

For each nonhub consider the set of labels passing through it. Call the set mixed if two sources occur. Test for the pattern
$$
                 X\subsetneq Y,\qquad Y\cap Z=\varnothing
                 \tag{F}
$$
of **three mixed sets at the same destination**.

**Theorem.** On a strongly connected network as above, exactly when (F) is absent, at every such rate assignment there exists one probability law on unique tree families giving every rooted arc marginal. The answer is unchanged for strictly exposed families.

A two-neighbor star already gives the obstruction, with six states in all. Its reduced rates are always reversible. There is no bound on merge depth or number of labels on the positive side. Section 2 gives a version with more hubs. Sections 3–10 prove the classification without computational assumptions.

\newpage

# 2. Setting and scope

At each root take spanning in-trees, with one outgoing arc per nonroot and all paths reaching the root. Weight by products of rates and normalize there. Write $P$ for the matrix of arc probabilities with one row per root. A family chooses one tree per root. It is **unique** if its summed arc counts determine it. It is **exposed** if one assignment of real arc scores makes each chosen tree a strict maximizer of total score. Summing the comparisons gives uniqueness.

For a log-rate drive $d$ the stationary log response by the tree formula is $(I-\mathbf1\pi^\top)Pd$, with $\pi$ stationary at zero. [Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) allows different laws on unique families for different $d$. A common law for those responses must match $P$: each column discrepancy would be constant, hence zero by the tail root. Failure here only refutes a **common** law at some rates. C holds throughout our six-state example by the [rank and size result](https://github.com/DelicateNorman/pc-90325-atlas/blob/9f26314bbdcdd85d0fde0fffb81f255443fd9296/five/proof.pdf).

**More hubs.** Take a connected simple undirected core, with labels realizing both directions of its edges, no other connections and no returns. Use a finite graph; every nonhub has one exit and is reached from a hub. Allow parallel labels. Require that at a nonhub visited from multiple sources, the corresponding core edges are in a single block and the destination has just two neighbors in that block. Blocks include bridges.

For this version apply (F) **within each block**, using only the labels of that block. The equivalence of §1 still holds. Every two-edge comparison below is local to one such destination in one block.

\newpage

# 3. Trees on routes

Scale each hub's rates by a positive factor so that the connection totals agree in both directions. This is precisely the reduced reversibility assumption. Call these common totals conductances. Set nonhub exit rates to one. Tail rescaling preserves every root law since each nonroot supplies one arc.

The label sets at one destination are laminar: intersecting sets are nested, since two vertices visited by one label occur in a definite order, and the continuation is forced. Repetitions do not matter. Each nonhub belongs to just one expanded block since all labels visiting it belong to that block. Blocks meet at cut hubs only. At a cut, for roots on one side the choices are a tree on that side and a tree rooted at the cut on the other side. Weights factor. Independent exposed laws on the sides therefore combine by adding their scores. Work on one block for sufficiency.

For hub roots all nonhub exits are forced. Draw an undirected spanning tree $T$ of the core proportionally to the product of its conductances, orient toward the root and select labels on its directed edges proportionally to their rates. By products this is the exact tree law with independent choices. In particular hub partition sums agree.

**Mark at a nonhub $r$.** Let its label set be $S$ with destination $i$. Take a label $e\in S$ and a tree rooted at its source. Remove the exit of $r$ and insert $e$. This gives exactly the trees at $r$, once each: in reverse, on the path from $i$ to $r$ take the arc out of the last hub as mark, remove it and restore the exit. The restored exit leads to $i$, then to that last hub. Thus the true law draws the mark proportionally to rate, then takes the indicated hub law.

With zero scores on forced exits, a label competes at $r$ by its own score plus the best tree score at its source.

\newpage

# 4. A local order with two primaries

Consider an incoming group at $i$ with just two neighbors $j,k$ in the block. Call their labels red and blue. Let $A,B$ be the respective totals and $w_e$ the scaled rates. Write $a_S,b_S$ for the masses in a nonempty set $S$, and $p_S=a_S/(a_S+b_S)$. Include the full set and all singletons: this cannot create (F).

We need a random strict order, with highest red $U$, highest blue $V$, and highest member $L_S$ in each set. Call the two color maxima primaries. Require:

1. Each primary is proportional within its color.
2. The winner $L_S$ is red with probability $p_S$.
3. Replace the primary of the winning color by $L_S$ and retain the other primary. The probability that red label $e$ is in this resulting pair must be
$$
                (1-p_S)\frac{w_e}{A}
                    +\mathbf1_{e\in S}\frac{w_e}{a_S+b_S}.
                \tag{1}
$$
   Use the swapped formula for blue.

These are restrictions on separate marginals; independence of each winner from both primaries is not required.

**Structure without (F).** Regard distinct sets as a tree by inclusion. Starting at the full set follow the unique mixed child while there is exactly one. At the stopping node, if there are two or more mixed children, none can contain a proper mixed subset, by (F). Thus below that node the mixed proper subsets are disjoint. Every sibling passed on the way down is pure.

We build the order on the stopping node first and then enlarge the set up the chain by adding the pure siblings one at a time. Collapse every maximal pure subtree to one label of its total weight until §7.

\newpage

# 5. Starting the construction

Use the totals $A,B$ of the current set. Group the disjoint proper mixed sets into slots, one per set, and use a private slot for each remaining label. Bundle same-color labels within a slot for now. Let $a_l,b_l$ be the slot masses and $p_l=a_l/(a_l+b_l)$.

Couple the red and blue primary slots $I,J$ of laws $a_l/A,b_l/B$ so that $p_I\ge p_J$. Indeed, sort by increasing $p_l$; on any initial segment the red probability is no larger than the blue probability, by summing $a_l b_m\le b_l a_m$ across the cut. Use the same uniform quantile.

With an independent uniform threshold in $(0,1)$, choose the red winner at each slot above threshold and blue otherwise. Equality can go to blue. Each slot then satisfies (1) by independence from the two choices. At least one primary wins its slot.

We must also get the correct red probability at the **whole** set. Put $p=A/(A+B)$. The probabilities that red must win and can win are respectively
$$
        \sum_l (b_l/B)p_l \ \le\ p\ \le\ \sum_l (a_l/A)p_l .
$$
Indeed they are the probabilities that $J$ or $I$ has red winner. They are ordered and their weighted average with weights $B,A$ is $p$. Randomize on the optional event to get $p$. At this set the winning primary replaces itself.

Place the winning primary first. If the other primary loses its slot put its slot winner ahead of it as well. Put that other primary next and complete the slot orders below, without duplicating any placed label. This meets all comparisons. Undo each temporary bundle by an independent proportional representative placed at its position, with its other labels just below it. Every occurrence of this bundle is thereby split in the required proportions.

\newpage

# 6. Adding a red label

Take a new label of mass $c>0$ outside the old full set and add a new full set. Write
$$
         \theta=c/(A+c),\quad
         p=A/(A+B),\quad p'=(A+c)/(A+B+c).
$$
With probability $1-\theta$ use the old law and put the new label last. Otherwise take the new label as red primary. In this second case use [Titov's marked choice lemma, §2](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md) on the old set. Normalize by $B$, calling blue the crosses and red the returns. Its order has a proportional highest blue $V$. For each old set $S$:

- given each $V$ outside $S$, the winner in $S$ is proportional;
- given the event $V\in S$, each red label there wins with probability $w_e/(a_S+b_S)$ and a blue winner must be $V$.

Thus the red probability is still $p_S$. In this branch the resulting red in (1) is the new label with probability $1-p_S$, otherwise an internal red with the stated individual probabilities. Combining the branches proves (1) with $A+c$.

For blue outside $S$, retention in this branch has probability $p_S w_e/B$. For a blue inside $S$, inclusion has probability
$$
  \frac{w_e}{B}+\left(1-\frac{b_S}{B}\right)\frac{w_e}{a_S+b_S}
       =p_S\frac{w_e}{B}+\frac{w_e}{a_S+b_S}.
$$
Indeed if $V$ is inside it is always the resulting blue. This checks the other color even when the winner and primary are dependent.

\newpage

# 7. The enlarged set and the core

In the second branch of §6 put the new red first if the old winner is red. If the old winner is blue, put the new red first with probability $p'$, otherwise just after the blue winner. It is always the red primary. The full-set red probability becomes
$$
       (1-\theta)p+\theta\big[p+(1-p)p'\big]=p'.
$$
The full-set pair is unchanged by its own winner, and both primary laws are correct. This finishes the induction step. Blue additions work by exchanging colors.

Restore each collapsed pure subtree by replacing its label by a consecutive random order, independent of other choices, in increasing order of independent exponential times of the individual rates. In every subset the first label is proportional by the minimum formula. For old sets outside or containing the whole bundle, each bundle occurrence splits proportionally. For sets internal to it the winning color is fixed, the replacement proportional and the other primary unchanged. This proves all of §4.

**Draw on the core.** Sample $T$ as in §3, shared by all hub roots. Make choices independently across destination hubs conditional on $T$.

- Where there are no mixed roots, use independent exponential orders within each source, selecting the first label for every incident tree direction into this destination. Interleave the orders arbitrarily.
- At a destination with mixed roots and both incident edges in $T$, use §§4–6 and this section. Select the two primaries.
- With only one incident edge in $T$, draw a winner among the labels of the attached source proportionally. Put it first and use an independent exponential order on all remaining labels. Select that winner.

Every selected direction has the required label marginal for each $T$. This proves the hub rows.

\newpage

# 8. Checking the other roots and the scores

At a nonhub take its set winner as mark and use the family tree at the mark source as in §3. A pure set needs only the correct label distribution since its base root is fixed. For the single-attachment rule at a mixed destination we check even its pure sets after averaging attachments below.

**Both incident edges.** At the two possible source roots $j,k$, the path between them is $j,i,k$. Other edges have identical orientations. At a red mark the blue primary enters $i$ and we add the winning red; at a blue mark the reverse. Formula (1) gives exactly the required arc marginals. The exit from $i$ is selected at the next destination, independent of this mark, and the mark color has the prescribed probability. Thus this case works conditional on $T$.

**Single attachment.** Fix the tree left after deleting leaf $i$. Either attachment is possible with probabilities $A/(A+B),B/(A+B)$. So the full winner is proportional, making the resulting order an exponential order by memorylessness. Every set has proportional winner. At either source root no edge enters $i$ and its exit goes to the attached neighbor independently of the root choice. On the remaining tree orientations depend on the source, and each route has its prescribed shares regardless of attachment. Independence across destinations conditional on the tree suffices. This accounts for all labels; nonhub exits are fixed.

**Scores.** Each double attachment at a mixed destination requests one comparison of incident tree edges, according to the order of its primaries. No cycle is possible: a shortest cycle uses distinct comparisons at distinct vertices, hence would trace a closed trail of distinct tree edges. Assign distinct positive edge scores respecting these requests, giving both selected directions their edge score. Complete each incoming order strictly, keeping unselected labels of tree connections below their own primary and all non-tree labels negative. At a leaf the selected label is first; at a destination without mixed sets arrange the independent lists to fit. Thus hub optima are strict and have equal score, the tree total. Nonhub exits score zero. Section 3 now proves simultaneous strictness.

\newpage

# 9. The six-state obstruction

Use arcs
$$
           01,\ 02,\ 13,\ 23,\ 14,\ 15,\ 25,\ 34,\ 40,\ 50.
$$
Write $a,b,c,d,e$ for the labels $13,23,14,15,25$ and also for their rates. Use rates $A=a+c+d$ and $B=b+e$ on $01,02$ and one on nonhub exits. Thus the reduced star is reversible with equal opposite totals. Section 11 treats arbitrary rates by rescaling.

At root 0 write $U,V$ for the two selected labels out of 1 and 2. At roots $3,4,5$ use §3, writing $C_r=1$ for a mark from 1, zero otherwise. The available sets are
$$
             X=\{a,b\},\quad Y=\{a,b,c\},\quad Z=\{d,e\}.
$$
\begin{center}
\begin{tikzpicture}[x=1cm,y=.73cm,>=stealth,
  hub/.style={circle,draw=navy,fill=navy!5,inner sep=3pt,font=\small},
  r/.style={redroute,thick,->},b/.style={blue!65!black,thick,->}]
\node[hub] (o) at (4,0) {0};
\node[hub] (x) at (1.4,2.4) {3};
\node[hub] (y) at (2.7,1.15) {4};
\node[hub] (z) at (6.6,1.15) {5};
\draw[->,thick,pine] (x)--(y);
\draw[->,thick,pine] (y)--(o);
\draw[->,thick,pine] (z)--(o);
\foreach \i/\lab/\target in {0/a/x,4/c/y,5.6/d/z}{
\node[text=redroute] (s) at (\i,3.9) {\small $1:\lab$};
\draw[r] (s)--(\target);}
\foreach \i/\lab/\target in {2.5/b/x,7.65/e/z}{
\node[text=blue!65!black] (s) at (\i,3.9) {\small $2:\lab$};
\draw[b] (s)--(\target);}
\end{tikzpicture}

{\small Routes into 0. Top row: source and label.}
\end{center}

In a unique family all occurrences of the same directed connection in the hub bases use the same label: otherwise exchange two occurrences. A mark cannot beat an available primary of its color either: exchange it with that primary at root 0.

The following expression is nonnegative:
$$
         (1-C_4)[V=b]+(C_3-C_5)[U=a].                  \tag{2}
$$
Only $U=a,C_3=0,C_5=1$ needs checking. If $C_4=1$ its mark must be $a$, so exchange the marked pairs at 3 and 4: both marks lie in both sets. This violates uniqueness. If $V=e$, change the marks at 3 and 5 from $b,d$ to $a,e$, exchanging their bases, and at root 0 replace $a,e$ by $d,b$. Again all counts agree. This proves (2).

\newpage

# 10. Marginals and embedding

In a unique family (2) equals the following expression evaluated on its tree indicators:
$$
    1+P_{0,23}+P_{3,01}-P_{3,13}-P_{4,01}-P_{4,23}+P_{5,13}.
                                                               \tag{3}
$$
Indeed $01$ records a red mark at these three roots. At 3 the $13$ indicator is $C_3+(1-C_3)[U=a]$, at 4 the $23$ indicator is $1-C_4+C_4[V=b]$, and at 5 the $13$ indicator is $(1-C_5)[U=a]$.

With the rates $A,B$ on $01,02$, use §3 with the label shares $a/A,b/B$ at hub roots and red mark probabilities $a/(a+b),(a+c)/(a+b+c),d/(d+e)$ in order. Substitution gives the true value
$$
   \Phi=\frac{b^2}{(b+e)(a+b+c)}
      +\frac{a}{a+c+d}\left(\frac{e}{d+e}-\frac{b}{a+b}\right).
$$
At $(1,1,22,17,6)$ this is $-1/38640$. Hence no law on unique families gives the marginals.

**Embedding (F).** Retain opposite colors $a,b$ in $X$, one label $c$ in $Y\setminus X$ (naming its color red), and opposite colors $d,e$ in $Z$. Take a core spanning tree containing those two incoming edges. Keep exactly these five labels into the destination, and one label on every other directed tree connection, with reverse totals matched. Other retained edges may have unit conductance. Approach this choice by positive reversible totals and positive splits, keeping nonhub exits at one.

If laws always existed, take a subsequential limit on the same finite unique families. At the destination hub and the three indicated roots, positive-weight trees using only retained labels exist by §3. Thus no family of positive limiting mass uses a discarded label at these roots. Projected hub paths are forced on the spanning tree. The exchanges of §9 still work, keeping every other root fixed, and the arc from the destination toward the red neighbor still records the mark color. Thus (3) is nonnegative in the limit, contradicting the same negative value by §3. This proves the theorem. $\square$

\newpage

# 11. Exact rate threshold on the obstruction

**Further theorem.** On the graph of §9, a common law exists exactly for $\Phi\ge0$, for either unique or exposed families.

With arbitrary raw rates $r,s$ on $01,02$, scale the rates out of 1 to sum to $r$, and those out of 2 to sum to $s$. Use these scaled $a,b,c,d,e$ in §10. For instance, for $(1,1,c,17,6)$ in scaled coordinates the threshold is $c\le674/31$.

Here is the finite proof, implemented in **star.py**. Order arcs as in §9. At each root enumerate one exit per nonroot and require reachability. Tree counts are $6,2,3,5,7,5$. Over all 6300 families there are 319 distinct aggregate counts; keep the 31 occurring once. All are exposed: for each permutation of scores 1 through 5 on the five labels, give $01,02$ the highest red and highest blue score respectively and other arcs zero. Check strict optima and equality of the two family sets.

Use rows consisting of 1 then the sixty arc indicators, roots in order. At balanced rates use $a+b,a+b+c,d+e$ on $34,40,50$ respectively. By direct products the common tree sum is
$$
           D=(a+c+d)(b+e)(a+b)(a+b+c)(d+e).
$$
Compute $M=D(1,P)$ by polynomial addition over the trees. Retain zero-based coordinates
$$
  0,3,4,5,31,33,34,35,41,43,44,45,51,53,54,55 .
$$
Find a basis among the projected rows. Express each projected family and the projected polynomial target in this basis and check the same combinations in all 61 coordinates. Thus projection is lossless; cone membership of the projected target suffices since the mass coordinate gives normalization.

\newpage

# 12. Checking the dual

Enumerate the extreme rays nonnegative on the projected rows. Start with the dual basis up to positive scales. Insert the remaining inequalities in turn. Retain all rays already satisfying the new inequality and add the crossings on two-dimensional faces with opposite signs at their rays. These exhaust new rays because cutting a face reduces dimension by at most one at a relative interior point. Two rays span such a face exactly when no third ray vanishes on all their common tight rows. The code uses the integer routines of [Tree mixtures with a circulating current](https://github.com/DelicateNorman/pc-90325-atlas/blob/9f26314bbdcdd85d0fde0fffb81f255443fd9296/current/verify.py).

Of 62 resulting evaluations on $M$:

- 52 have nonnegative coefficients;
- 8 are checked after doubling by subtracting terms
$$
       u X^i-v X^m+w X^j,\qquad i+j=2m,\quad 4uw\ge v^2,
$$
   with positive integers and nonnegative remainder coefficients, using the arithmetic-geometric mean inequality in the five variables $X$;
- one equals $(a+b)((a+c)e-bd)^2$;
- the last is precisely $D\Phi$ from (3).

By finite cone duality these conditions suffice, proving §11. $\square$

**Audit.** The separate **audit.py** uses arc subsets and full-coordinate slack enumeration. It also checks the homogeneous degree-five calculation on the 126 positive points $X=\mathbf1+k$ with nonnegative integer coordinates of $k$ summing to five. On the plane $\sum X_i=10$ these determine all degree-at-most-five polynomials there: the products of binomial polynomials $\prod_i\binom{X_i-1}{k_i}$ give the cardinal basis, by evaluation and the dimension count. Homogeneity then gives the identities everywhere. See the guide for controls.

\newpage

# 13. Relation to previous work

[Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement, motivate the response question. For the distinction of quantifiers and the detailed-balance result on symmetric graphs see [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), [current manuscript](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L382-L388). Here detailed balance is imposed **after** removing the forced parts of routes.

Our earlier [branching paper](https://github.com/DelicateNorman/pc-90325-atlas/blob/9f26314bbdcdd85d0fde0fffb81f255443fd9296/branch/proof.pdf), §§3,11–15, gave the mark bijection, reversible core argument and one level of merges. [All merges](https://github.com/DelicateNorman/pc-90325-atlas/blob/9f26314bbdcdd85d0fde0fffb81f255443fd9296/allmerge/proof.pdf), §16, removes reversibility in that one-level three-hub case. Here arbitrary nesting changes the answer even on a reversible star. The new positive step is preserving both primary laws while adjoining outer layers. Section 6 invokes the one-primary lemma of [Titov, solution #3137](https://github.com/OpenRSI-Foundation/physics-commons/issues/3137), with its aggregate rather than pointwise internal condition.

For the additional exact criterion run **python3 -B fork/star.py** from the repository root. The obstruction in §§9–10 and the positive construction need no software. This work does not classify unrestricted nonreversible nested routes or settle C in general.

Equal contributions. See the guide for reproduction, tests and licenses.
