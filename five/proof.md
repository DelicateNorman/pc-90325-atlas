# Markov response through cycle rank five

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Results

Take a finite loopless strongly connected directed network, with rates $W_e\exp(\lambda h_e)$, $W_e>0$ and $h_e$ real. Let $\pi=\pi(0)$ be its stationary law at zero, and $x=(\log\pi)'(0)$. A family chooses one spanning in-tree at each root. Its matrix $M$ has their arc indicators as rows. It is **exposed** if one arc score makes every chosen tree the sole maximizer at its root. It is **unique** if its column totals determine the family. Adding the strict comparisons at changed roots shows exposure implies uniqueness.

Write **E** for the following assertion for every $W,h$:
$$
 x\in\operatorname{conv}\{(I-\mathbf1\pi^\top)Mh:M\text{ exposed}\}.
$$
The law can depend on both inputs, but is shared across roots. [Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks this for unique families.

**Theorem 1.** E and hence C hold whenever $\beta=m-n+1\le5$. Here $n$ counts vertices, $m$ counts arcs, including reverse arcs and distinct parallel channels separately.

**Theorem 2.** Forget directions and collapse multiplicities. E holds if each block of this simple graph has cycle rank at most five **or** at most six vertices of degree at least three in that block. The choice can vary by block. Neither $n$ nor $\beta$ need be bounded.

\newpage

# 2. The last orientation

Our [previous reduction O](https://github.com/DelicateNorman/pc-90325-atlas/blob/564382fedfc13dcd61fb1152ace1107b72c524a2/one/proof.pdf), Theorem 1, including its earlier inputs, leaves one test for C through rank five. By [N](https://github.com/DelicateNorman/pc-90325-atlas/blob/564382fedfc13dcd61fb1152ace1107b72c524a2/nine/proof.pdf), Theorem 1, universal C and universal E in that range are equivalent. It therefore suffices for Theorem 1 to prove E on [orientation 557](https://github.com/DelicateNorman/pc-90325-atlas/blob/564382fedfc13dcd61fb1152ace1107b72c524a2/rank5/index.txt):

~~~text
01 02 15 24 30 41 47 53 56 62 73 76
~~~

<!-- orientation -->

The first digit is the tail. Crossings are not vertices. The following are all simple directed cycles, indexed from zero:
$$
\begin{array}{lll}
 C_0:01530 & C_1:24762 & C_2:024730\\
 C_3:156241 & C_4:0241530 & C_5:015624730 .
\end{array}
$$

Use balanced flows $q_e=\pi_{\mathrm{tail}(e)}W_e$. They are sums of cycles with nonnegative weights by successive subtraction. For arc indicators
$$
              C_4+C_5=C_0+C_2+C_3 .
$$
Subtract the smaller weight on the left from both and add it to each on the right. This gives two charts I and II with five weights $(a,b,c,d,z)$ on cycles $(0,1,2,3,4)$ and $(0,1,2,3,5)$ respectively. Every arc occurs in each chart.

\newpage

# 3. What a failure would imply

By the directed tree formula, the log derivative at a root is the mean tree drive sum there minus the same normalizing derivative at every root. The tree probabilities are proportional to products of $W_e$, or equivalently of $q_e$, since every nonroot tail occurs once. For $q$ the tree partition sum $Z>0$ is root-independent by balance.

Subtract each tail's first drive from all drives there, using the arc order in §2. This changes every sum at a given root equally. Keep the columns $02,47,56,76$ with the remaining drive differences $\delta$. Subtract root row 0 and omit it, which tests equality modulo constants, just as centering does.

For each of 43 scores from N verify simultaneous strict maxima. Let $V_j$ denote these reduced family matrices and $N_q/Z$ the reduced matrix of mean tree indicators. It suffices for every $\delta$ that
$$
         (N_q/Z)\delta\in\operatorname{conv}_j V_j\delta .
$$
Indeed the omitted tail terms are identical on the two sides and centering restores the required normalization. We need no completeness hypothesis on the scores.

Put $U_j=(1,V_j)$ and $T=(Z,N_q)$, flattening by rows. Failure gives a linear functional
$$
     s(h_0,H)=\lambda_0 h_0-b_0^\top H\delta,
     \qquad s(U_j)>0,\quad s(T)<0 .
$$
Take $b_0\in\mathbb R^7$ strictly separating the point above the hull and $\lambda_0$ strictly between the separated values. The matrix part of $s$ has rank at most one. Our task is to exclude separators with this restriction, not arbitrary linear functionals.

\newpage

# 4. The dual calculation

Expand the product of the seven arc flows of each tree by §2, weighting also by the four indicators for the numerator. Counting gives 176 and 214 monomials in $T$ on I and II. Every coefficient lies in the 17-dimensional space $L=\operatorname{span}\{U_j\}$.

In $L^*$ let $K$ consist of forms nonnegative on all $U_j$. It is pointed by spanning and full-dimensional by strict positivity of the mass coordinate. The computation finds 360 extreme rays $f_i$. Write
$$
                           P_i=f_i(T).
$$
Use zero-based indices in **557.json.xz**. The only indices we leave undecided in this step are
$$
 \begin{array}{cl}
  \mathrm I & 168,\ 232,\ 233\\
  \mathrm{II} & 49,\ 168,\ 221,\ 232 .
 \end{array}
$$
Every other $P_i$ has nonnegative coefficients or a certificate expressing a positive multiple as a sum of monomials times squares with positive weights and a remainder with nonnegative coefficients. The latter test is needed 73 and 32 times. All variables are nonnegative.

**Enumeration.** Retain pivot coordinates giving an isomorphism on $L$. Start with the dual basis of independent lifts. Intersect with each remaining halfspace by keeping the surviving rays and adding the zero intersections of all strictly crossing pairs. This suffices by the edge argument of §5. Retain inclusion-maximal tight sets: a non-extreme direction is in the relative interior of a face of dimension at least two and has fewer tight constraints than a ray of that face. The computation compares the full set after primitive integer normalization.

\newpage

# 5. A cut and a quadratic test

At fixed flows suppose $K$ contains a form negative on $T$. The part of $K$ with $f(T)\le0$ is generated by

- negative rays $f_i$ with $P_i=-t_i<0$;
- for adjacent $f_i,f_j$ with $P_i<0\le P_j$, the crossings
$$
          A_e=f_j+\rho_e f_i,\qquad \rho_e=P_j/t_i,\quad e=(i,j).
$$

Indeed, normalize by evaluation at $\sum_j U_j$, positive off zero. In the compact section a new vertex of the cut can only be on an old edge: a hyperplane cannot isolate a point interior to a face of dimension at least two within that face. Every old zero vertex has a decreasing incident edge. To see this, cut off that vertex alone by a plane close to it. The resulting section has vertices on incident edges and contains a point on the segment to a negative vertex. Thus zeros also occur among the crossings. See also [the cut lemma](https://github.com/DelicateNorman/pc-90325-atlas/blob/564382fedfc13dcd61fb1152ace1107b72c524a2/minor/proof.pdf), §4.

Two distinct rays are adjacent exactly when no third ray is tight on all their common tight constraints: these constraints define their smallest common face, since their sum is strict on the rest.

**Test.** Find a symmetric bilinear form $Q$ on $L^*$ with $Q(s|_L,s|_L)=0$ for all forms of the shape in §3. Require strict positivity on every pair of negative rays and nonnegativity on all other generator pairs, including repetitions. Any form negative on $T$ needs a negative generator in its decomposition. Its self-pairing is then positive. This contradicts §3 since $T\in L$.

\newpage

# 6. Ordering the flows

Use positive, distinct weights in each chart. Order local indices $0,1,2,3,4$ of $(a,b,c,d,z)$ by increasing weight. Let $g_i$ be the weight at index $i$ minus its predecessor's weight, using zero for the first predecessor. Thus each weight is a prefix sum of gaps. Index the gaps by **original index**, not sorted position.

There is just one replacement, in I with $a<z<c<d<b$. By homogeneity scale so $z-a=1$ and set
$$
 a=x,\qquad z=1+x,\qquad c=z(1+y),\qquad d=c(1+u).
$$
Here $x,y,u>0$. Split into two cells:

1. If $b/d>1+y$, use $b=d(1+y+w)$ with $w>0$.
2. If $1<b/d<1+y$, set $w=y/(b/d-1)-1>0$. Multiply the **whole tuple** by $1+w$. The new tuple is
$$
 ((1+w)x,\ d(1+y+w),\ (1+w)c,\ (1+w)d,\ (1+w)z).
$$

Both substitutions are polynomial. Common scaling leaves the tree means unchanged. We now have $121+120=241$ cells.

**Boundaries.** For fixed $\delta$ the hull in §3 is closed and independent of the flows. On the positive arc domain the means are continuous since $Z>0$. Perturb weights within either applicable chart to positive distinct ones avoiding the extra equality, a dense set. This covers the equality, all ties and zero cycle weights when arc flows are positive. We need no strict inequality on cell boundaries.

\newpage

# 7. Varying the quadratic identity

Use $\succeq0$ for coefficientwise nonnegativity in cell variables. From the undecided list for the chart keep in $D$ only the indices with $P_i\not\succeq0$ after substitution. Thus every negative ray has index in $D$. When $D$ is empty there is nothing to prove.

Select 17 independent lifts and let $v(f)$ be the column of evaluations on these lifts. For each of 44 symmetric integer matrices $H_\ell$ the verifier checks the polynomial identity
$$
         Q_\ell(s,s)=0,\qquad Q_\ell(f,k)=v(f)^\top H_\ell v(k)
$$
for $s$ of §3 restricted to $L$. Substitute its mass variable and the 28 signed products of row and column variables. Grouping by monomial gives zero in all coefficients in twelve variables. The common minus sign on products can be absorbed in the row variables.

In 69 cells use a constant choice $Q=Q_\ell$. In three cells in II, listed here in increasing weight order,
$$
      aczbd,\qquad aczdb,\qquad azcbd ,
$$
take instead
$$
                     Q=\sum_{p=0}^4 g_p Q_{\ell_p}.
$$
This still annihilates every candidate separator. In all 72 cells check that each $Q_{ik}=Q(f_i,f_k)$ for $i,k\in D$ has nonnegative coefficients and at least one positive coefficient. This gives strict positivity in the interior.

It remains to check the crossings. Include as possible crossings **every** $(i,j)$ with $i\in D$ and $j$ adjacent to $i$, without assuming a sign for $P_j$.

\newpage

# 8. Two lower bounds per crossing

Fix one such $e=(i,j)$. We only need bounds at an actual crossing, so $P_j\ge0$ and $t_i=-P_i>0$. For the supplied rational $r_e=n/d$ with $n\ge0$, $d>0$ (local integers), set
$$
               M_e=dP_j+nP_i .
$$
Require $M_e\succeq0$ if $n>0$. If $n=0$ and this coefficient test fails, replace $M_e$ by zero; this uses $P_j\ge0$ only at the actual crossing. In all cases
$$
       0\le M_e\le dP_j-nt_i,\qquad r_e\le\rho_e .
$$
Take $U_i^-$ to mean the polynomial obtained from $P_i$ by keeping only the negative coefficients and reversing their signs. In particular $U_i^-\ge t_i>0$. Define
$$
 L_e=M_e+nU_i^-,\qquad T_e=dU_i^-,\qquad
 F_e=L_e f_i+T_e f_j .
$$
Then the two lower bounds are ordered:
$$
       0\le r_e\le \sigma_e=\frac{L_e}{T_e}
       =r_e+\frac{M_e}{dU_i^-}\le\rho_e.
$$
Write $B_e=f_j+r_e f_i$ and $G_e=F_e/T_e$. We move from $B_e$ to $G_e$ to $A_e$ by adding nonnegative multiples of $f_i$.

**Mixed pairs.** For every $k\in D$ check either
$$
        Q(B_e,f_k)\succeq0\qquad\text{or}\qquad Q(F_e,f_k)\succeq0.
$$
The first implies the needed sign at $G_e$ by §7; the second by division. In either case it holds at $A_e$ as well.

\newpage

# 9. Pairs of crossings

For $e=(i,j)$ and $h=(k,m)$, including $e=h$, check one of the following:

1. $Q(B_e,B_h)\succeq0$ and at least one of
$$
              Q(B_e,f_k)\succeq0,\qquad Q(B_h,f_i)\succeq0;
$$
2. $Q(F_e,F_h)\succeq0$.

At two actual crossings this yields $Q(G_e,G_h)\ge0$. In test 1, if the first mixed test passes, first increase the coefficient on the **second** side to $\sigma_h$. Then use $Q(G_h,f_i)\ge0$ from §8 to increase the first side to $\sigma_e$. Reverse the order if only the other mixed test passes. Test 2 uses division by $T_eT_h>0$. Finally increase to both actual coefficients by §8, obtaining $Q(A_e,A_h)\ge0$.

## Counts from the integer check

| Test | I | II |
|:--|--:|--:|
| No remaining direction | 65 | 104 |
| Constant / varying form | 56 / 0 | 13 / 3 |
| Ordered edges across cells | 4,392 | 2,614 |
| Pairs with repetition | 219,108 | 239,256 |
| Second mixed test used | 0 | 54 |
| Second crossing test used | 0 | 3,237 |

The pair counts sum over cells, not across distinct cells. Thus §5 excludes the separator in every interior. By §6 and the reduction in §2 this proves Theorem 1. $\square$

\newpage

# 10. A failed constant choice

The following calculation illustrates the role of the varying identity. It is not a counterexample to C or E. In chart II take
$$
                  (a,b,c,d,z)=(1,512,3,3072,3).
$$
All twelve arc flows are strictly positive. The adjacent rays 168 and 18 have
$$
 \begin{aligned}
 N=-P_{168}&=1\,294\,156\,307\,841\,600,\\
 p=P_{18}&=1\,292\,808\,954\,648\,960 .
 \end{aligned}
$$
For the constant choice $Q_6$ the submatrix of pairings in this order is
$$
              \begin{pmatrix}4&-2\\-2&0\end{pmatrix}.
$$
The crossing $p f_{168}+N f_{18}$ has self-pairing $4p(p-N)<0$. This choice therefore fails the cut test. Strict negativity also persists near the tie.

Using the two gap-dependent identities on the sides $aczbd$ and $azcbd$, evaluated at the tie, the same unnormalized crossing has **positive** self-pairing in both cases. The exact integers are recorded by **controls.py**. We do not infer impossibility of every constant identity.

The distinction from a law independent of the drive is real. On 557 the count in N, §§5–6, finds 43 unique families, exhausted by our scores. Thus the negative evaluation $P_{168}$ excludes a common law at these rates: matching every drive would give matrix equality in §3, forcing $T$ into the cone generated by the $U_j$. Theorem 1 still applies for each individual drive.

\newpage

# 11. A minor necessary for failure

Write $S$ for the underlying simple undirected graph. We first show that any failure of E forces a minor of $S$ with $v$ vertices and $e$ edges such that
$$
 v\ge7,\qquad \text{minimum degree}\ge3,\qquad
 \max\{\lceil 3v/2\rceil,v+5\}\le e\le 2v-2 .
$$
In fact this minor has a strong simple orientation failing E.

Minimize first vertices and then arcs over **all** failures of E whose underlying simple graph is a minor of $S$. Rates and drives are free. Our [base argument B](https://github.com/DelicateNorman/pc-90325-atlas/blob/564382fedfc13dcd61fb1152ace1107b72c524a2/base/proof.pdf), §§1–5, applies with this restricted minimality. We detail why the restriction does not lose any of its steps.

- The proper-support and maximum arguments in B, §§3–4, use smaller graphs only on a connected support component, a spanning subgraph or a quotient contracting a connected vertex set. All are minors after simplification. The optimization on the same graph can vary flows freely. Hence $m\le2n-2$ at this minimum.
- Same-direction channels merge with summed flow and flow-weighted mean drive. Lift by choosing a channel proportionally to flow once per bundle for all roots and penalizing the unused ones. This preserves expected sums and exposure. The simple graph is unchanged.
- For an opposite pair remove their smaller balanced flow $t$ from both directions. Tree partition sums and drive numerators are affine in $t$ with the remainder held fixed: a tree uses at most one of the two arcs. Constant terms vanish unless the balanced residual support spans and is strong, as every positive arc belongs to a cycle. In the strong case apply minimality with fewer arcs and penalize omitted arcs.

\newpage

# 12. Contraction and degree two

For the linear terms mark the factor contributing $t$. Contract the pair to one vertex, retaining external arc identities. This is a strong quotient with balanced external flows. Marked trees are exactly the expansions of its trees with one internal arc, forced toward the root within the pair or toward the tail of the sole exit.

In particular the internal drive sum is added at a root inside the pair, or added to the drive of the chosen exit for a root outside the pair. Apply minimality on the quotient with these **modified** exit drives. The exposed families lift by prioritizing use of an internal arc, then the quotient score, as in B, §2. The constant and linear partition coefficients are root-independent by balance, so the two mixtures combine with root-independent weights. Contraction gives a minor. A two-state network after merging has forced trees.

In the resulting simple orientation a degree-two vertex has the form $a\to z\to b$. Suppress it as in B, §5. This is an edge contraction on the simple graph, even if parallel or reverse arcs arise. The new arc keeps the common flow and drive $h_{az}$. Indeed the flow equations give
$$
              x_z=x_a+h_{az}-h_{zb}.
$$
Lift an old-root tree by adding $z\to b$ and replacing the new arc when used by $a\to z$; at root $z$ take the reduced tree at $a$ plus $a\to z$. These bijections preserve exposure by assigning the new score to $a\to z$ and zero to $z\to b$, and give the displayed difference. Thus degree two is impossible.

Now $m=e$, $n=v$ and Theorem 1 forces $e-v+1\ge6$. Combining this with $e\le2v-2$ gives $v\ge7$ and proves §11.

\newpage

# 13. From one block to many

The cycle rank of a connected simple graph cannot increase on a connected minor. For subgraphs extend a spanning tree; contracting an edge loses one vertex and at least one edge. The number of vertices of degree at least three also cannot increase. In a contraction the new degree is at most the sum of the two old degrees minus two, and other degrees do not increase. Thus if both ends had degree at most two, no new high degree is created; otherwise at least one such vertex was removed. Either condition in Theorem 2 for a whole graph therefore excludes the minor in §11.

**Joining at one vertex.** Split a graph at a cut vertex $u$ into two sides meeting only there. Each side is strong: a simple directed path between vertices on that side cannot leave it and return. For a root in side one, its tree is exactly a tree there at that root together with a tree on side two rooted at $u$. Reverse the roles for a root in side two. At $u$ both use root $u$. Products of rates factor, so the rootwise means add.

Take independent draws from the two exposed laws. Combining their scores exposes the combined family, by this same Cartesian product of tree choices. On each side the expected family sums differ from the tree means by a side-dependent constant, since equality after centering means equality modulo constants. The two constants add to the same total for **all** roots. This proves E on the union.

Iterate over the blocks, counting a bridge as a block; a single vertex is trivial. This proves Theorem 2. $\square$

**Example.** Arbitrarily subdivide copies of $K_6$ and of the Wagner graph, and join copies successively at one vertex. The first kind has at most six branch vertices, the second has rank five. Every strong realization, including arbitrary channel multiplicities, satisfies E.

\newpage

# 14. Verification and scope

Use the [guide at the previous pin](https://github.com/DelicateNorman/pc-90325-atlas/blob/564382fedfc13dcd61fb1152ace1107b72c524a2/one/README.md) for the eleven earlier integer computations needed by O. Then run **python3 -B five/check5.py** from the new release root, standard library with lzma. It regenerates the graph, checks the scores and rays, and expands all required polynomial signs over integers. The tables are witnesses; the search is not part of the proof.

**Second calculation.** The accompanying **audit5.py** checks full-arc counts, compares tree expansions with Laplacian cofactors, regenerates rays in slack coordinates and checks adjacency by rank. It tests each identity at $3\cdot28\cdot10=840$ points: mass $-1,0,1$ and, in each vector, units and sums of two distinct units. This suffices by interpolation in the mass and polarization in each vector for the homogeneous quadratic part at mass zero. The linear mass coefficient is bilinear in the vectors; the quadratic mass coefficient is constant.

It also checks the inequalities using explicit exponent tuples in FLINT and the opposite order of contraction for the second crossing test. The programs share inputs and some earlier routines. The control program includes §10 and 67 rejected mutations. These are computer-assisted proofs, not proof-assistant formalizations.

**Scope.** We use the fixed-drive quantifiers of [FormalChem](https://doi.org/10.5281/zenodo.25106436) for the [Fancher–Horowitz question](https://arxiv.org/abs/2607.12096v1), with the strengthened family restriction in §1. The minor in §11 need not have the original directions or rates, nor need it refute C if the starting failure was of C. The unrestricted conjecture remains undecided here.

Equal contributions. Sources and license details in the repository.
