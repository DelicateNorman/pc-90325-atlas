# One law for all drives on three hubs

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Complete classification on $K_{3,n}$

Orient $K_{3,n}$ strongly and call the side of size three the hubs. A peripheral is a **split** of index $i$ if its only entrance is from hub $i$, or a **merge** of index $i$ if its only exit leads to $i$. These are the only possibilities.

**Theorem.** The following conditions are equivalent:

1. At every assignment of positive rates a single distribution on unique tree families gives every rooted arc marginal.
2. The same holds using only exposed families.
3. There are only splits, only merges, or a mix in which all peripherals have the same index.

Our new result is the **all-merge case**, without any restriction on size, route shares or rates. It fills the gap between earlier small- and large-current theorems. Section 16 allows missing routes, direct arcs and parallel channels in a generalization of this positive case.

An orientation failing condition 3 has some rates without such a distribution. This does not assert failure at every rate assignment.

\newpage

# 2. Marginals and response

At each root take spanning in-trees, with one outgoing arc per nonroot and paths leading to the root. Normalize products of rates over the trees at this root. Write $P$ for the matrix of arc probabilities, with one row per root.

A family chooses one tree at every root. It is **unique** if its total arc counts determine it and **exposed** if a single real score on arcs makes all the chosen trees strict maximizers of their respective sums. Adding the comparisons proves exposed implies unique.

For a log-rate perturbation $d$ with stationary probabilities $\pi$ at zero, the stationary log response is
$$
                    (I-\mathbf1\pi^\top)P d .
$$
[Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) permits the mixing law on unique families to depend on $d$. One law giving the responses for all $d$ is equivalent to matching $P$ itself: any column difference would have to be constant, hence zero by examining the tail root.

Previously we proved the [all-split result](https://github.com/DelicateNorman/pc-90325-atlas/blob/d9ee500b886b869392ef51299ae6840684fa31ae/hubs/proof.pdf), Theorem 1, and the [mixed classification](https://github.com/DelicateNorman/pc-90325-atlas/blob/d9ee500b886b869392ef51299ae6840684fa31ae/aligned/proof.pdf), Theorem 1. These give every other case of §1. [Vertex cover three](https://github.com/DelicateNorman/pc-90325-atlas/blob/d9ee500b886b869392ef51299ae6840684fa31ae/twins/proof.pdf) settles the fixed-drive question here even on the negative classes of §1.

For all merges we use the tree and score setup of [Circulating current](https://github.com/DelicateNorman/pc-90325-atlas/blob/d9ee500b886b869392ef51299ae6840684fa31ae/current/proof.pdf) (**J**), and the idea of splitting an event from [High current](https://github.com/DelicateNorman/pc-90325-atlas/blob/d9ee500b886b869392ef51299ae6840684fa31ae/coupling/proof.pdf) (**K**). The latter's local conditions are not always feasible. We change the split size and also couple groups on a shared cycle event.

\newpage

# 3. Flows, slots and marks

Assume all peripherals are merges. Call those exiting to $i$ its slots. Each group is nonempty. Use balanced flows as rates, multiplying at each tail by its stationary probability. This preserves every rooted law because every nonroot tail occurs once.

Add entrance flows by ordered hub pair, a connection meaning a two-step route via a slot. The six totals are balanced. Number the hubs modulo three so, with $j=i+1$ and $k=i-1$, we have
$$
                   j\to i:x_i+h,\qquad i\to j:x_i .
$$
Balance gives the same $h\ge0$ throughout; $x_i>0$. We treat $h>0$. Holding $x_i$ and all route shares fixed and taking $h$ to zero gives the remaining case by continuity and the closed finite hull. Use entrance flows as above and their sum at each slot as exit rate.

For slot $l$ in group $i$ let $r_l,s_l$ be its shares from sources $j,k$, whose respective totals into $i$ are $x_i+h,x_k$. At a hub root all slot exits are forced, giving a hub tree with one route per used connection.

At root $l$ there is a mark: the source whose entrance is used on the path from $i$ to $l$. Take the tree at that source, remove the slot exit and add the marked entrance. This is a bijection, since in the source-rooted tree the path from $i$ to the source cannot use $l$. Both entrances may occur. By uniform stationarity all root tree sums agree, so in the product law the probability of the $j$ mark is
$$
         p_l=\frac{(x_i+h)r_l}{(x_i+h)r_l+x_k s_l},
$$
followed by the ordinary tree law at the chosen source.

\newpage

# 4. Reduction and seven events

As in J §4, keep each $p_l$ and all core totals fixed. In each group vary nonnegative slot totals $d_l$ under
$$
          \sum_l d_l p_l=x_i+h,\qquad
          \sum_l d_l(1-p_l)=x_k.
$$
A dependence among more than two positive columns lets us move in both signs to endpoints losing a slot. Thus we may mix over supports of size one or two. Indeed the target is affine: each hub-row route probability is a fixed connection probability times its share, and each slot row uses fixed mark proportions.

At zero totals take the affine limits. Restore each absent slot to a supported family with its forced exit at old roots and with a new independent mark of probability $p_l$ at its own root, applying §3. Give both new entrances very low scores so old optima persist. Set slot exit scores to zero and choose the order of the new entrances after adding the best hub-tree score at the source. This realizes the mark by §3, including simultaneous restoration of several slots.

Use the seven events of J §5, with masses before normalization
$$
             R_i=x_i x_k,\qquad T_i=h x_i,\qquad H=h^2 .
$$
On $H$ every active hub follows the cycle $j\to i$. On $R_i,T_i$, when active, $i$ points to the root and $j$ points to $i$. Hub $k$ points to $i$ on $R_i$ and to $j$ on $T_i$, when active.

Select routes $U_i$ for $j\to i$ and $B_i$ for $k\to i$ and give each slot a mark $C_l$ (1 for $j$, 0 for $k$). Use these selections at all hub roots, then apply the marked replacement of §3.

\newpage

# 5. Conditions on local laws

Locally at $i$ abbreviate
$$
 (R,T,V,W,Z)=(R_i,T_i,R_j+T_j,R_k,T_k),
 \qquad M=R+T+Z+H.
$$
The letters denote both events and their masses. Use $[f]_S$ for expectation restricted to $S$ without normalizing and $f_S$ for the conditional mean. Use the same local law on both components of $V$.

J §§5–6 prove exposure for every draw obeying
$$
\begin{array}{c|l}
 R&C_{U_i}=1\text{ or } C_{B_i}=0\\
 T,V,H&C_{U_i}=1\\
 W,Z&C_{B_i}=0 .
\end{array} \tag{1}
$$
In brief, the hub preferences form the cycle on $H$ or a two-cycle broken more cheaply at $i$ on $R_i,T_i$. On $R_i$ either partner passing the mark rule works. Give each connection score to its selected route. After adjustment by the best score of the source-rooted tree, the higher connection must win at its selection. All other required strict mark orders can be assigned below the connection maxima as in J §6.

For each $l$ put $u_l=[U_i=l],v_l=[B_i=l],C=C_l$. Require
$$
\begin{aligned}
 (u_l)_{R+T}=(u_l)_{Z+H}=(u_l)_V&=r_l,\\
 (v_l)_R=(v_l)_W=(v_l)_Z&=s_l,\\
 C_{R+T}=C_{V+W}=C_{T+Z+H}&=p_l,\\
 [(1-C)(1-u_l)]_M&=M(1-p_l)(1-r_l),\\
 [C(1-v_l)]_R&=R p_l(1-s_l).
\end{aligned}\tag{2}
$$
By K §6 these give the hub rows and the group's own columns at slot roots. In particular $U_i$ is used at $k,i$ on $M,M+V$, and $B_i$ at $j,i$ on $R,R+W+Z$. The last two identities give the contributions to the other slot. See §9 for outside columns.

\newpage

# 6. Two adjustable quantities

On $V,W$ draw the required selection at its specified shares, enforce its mark and mark the other slot at its prescribed probability. This gives the mark mean on $V+W$, since $Vr_l:Ws_l=p_l:(1-p_l)$. For a singleton use the forced selection throughout and mark one with probability $x_i/(x_i+h+x_k)$ on $R$, with all other marks forced. See J §§9–10.

For each two-slot group order its slots with $r=r_0\ge s=s_0$. Write $u=u_0,v=v_0$. Define
$$
\begin{aligned}
   t&=h/x_k,\qquad z=h/x_i,\qquad Y=(r-s)/(1-r),\\
   w&=\max\{1,Y+1/2\},\\
   \lambda&=\frac{t}{w+t},\qquad
   b=1+\frac{2t+1}{4w}.
\end{aligned}
$$
Add subscripts $i$ when needed. These are **local** parameters.

**Split.** Divide the $Z$ law into a base of conditional mass $1-\lambda$ and a remainder of mass $\lambda$. In the base require means $r,s$ of $u,v$. Thus the remainder has mean $s$ for $v$ too. Write $r_*$ for its mean of $u$. On $H$ write the mean of $u$ as $r+\delta$. Since $H=tZ$, (2) gives
$$
             \delta=\frac{r-r_*}{w+t}.
$$

**Room to vary.** Require also
$$
                     0\le r+(2b-1)\delta\le1. \tag{3}
$$
We already have $0\le r-\delta\le1$ by $w+t\ge1$. Thus $r+(2a-1)\delta$ is a probability for every $0\le a\le b$.

\newpage

# 7. Matching adjacent groups

Consider the ordered pair $i,j=i+1$ with group $j$ having two slots. Write $P_i,Q_i$ for the conditional laws of the entire mark vector at $i$ on $T_i,H$. Put $\ell=\lambda_j$, $B=b_j$. Note $t_j=z_i$. We want a probability distribution $D_i$ on marks satisfying
$$
                  \ell D_i\le P_i,\qquad D_i\le B Q_i .
                  \tag{4}
$$
If $i$ is a singleton, use $D_i=Q_i=P_i$. In a two-slot group the only possibilities here are $01,10,11$ by (1).

**Ordered case $z_i\le t_i$.** Require $P_i\ge z_i Q_i/(1+z_i)$. We can use $D_i=Q_i$ because $\ell\le z_i/(1+z_i)$.

**Other case $z_i>t_i$.** Require for each subset $A$ of the three possibilities
$$
           P_i(A)-\ell B Q_i(A)\ge-\ell(B-1).
           \tag{5}
$$
This suffices: take $A$ where $P_i$ is the smaller of $P_i$ and $\ell B Q_i$. Their pointwise minimum then has mass at least $\ell$. Take any submeasure of it of mass $\ell$ and divide by $\ell$. The empty and full sets impose nothing.

The local calculations in §§10–15 establish (1)–(3) with these extra requirements at every two-slot group. With a singleton successor we need no matching at this pair; we may impose the conditions for any fictitious successor width $w_j\ge1$. No iteration in unknown laws is required: all the parameters are specified before choosing any of the local distributions.

\newpage

# 8. The shared cycle event

Use independent groups conditional on each of the seven events, with the following changes for pairs from §7.

**On $T_i$**, which is $Z$ for group $j$, observe the marks $m$ in $i$. Draw $j$ from its remainder with probability $\ell D_i(m)/P_i(m)$ and otherwise from its base, leaving the third group independent. By (4) the probability is valid and averages to $\ell$.

**On $H$**, reserve disjoint pieces of conditional probability $1/2$ for each pair with $D_i\ne Q_i$. There are at most two such pairs, since $h/x_i>h/x_{i-1}$ cannot hold cyclically at all three indices. On the unused portion draw independently.

On the piece for $i,j$, draw $i$ normally, observing marks $m$. Draw $u$ at $j$ with mean
$$
           r_j+\left(2D_i(m)/Q_i(m)-1\right)\delta_j ,
$$
where $r_j$ here denotes its slot-zero share. This is valid by (3)–(4) and §6. Complete the draw from its own $H$ law conditional on this bit, and draw the remaining group independently. Averaging gives the original mean $r_j+\delta_j$, so the whole local law is preserved. Only positive-probability conditioning events need be used; even if the mean is zero or one, the sampled bit is then forced almost surely.

In every other piece of $H$, this pair is independent because the unused group is drawn independently of the selected pair. Thus over all of $H$ the conditional mean of $u$ given $m$ is
$$
                         r_j+\delta_j D_i(m)/Q_i(m).
$$
This includes an unmodified pair, for which $D_i=Q_i$. All changes preserve the marginal law in each group on each event.

\newpage

# 9. Cancellation at other roots

In group $i$, let $g$ be any function of its marks. For the indicator $F$ of selection of slot zero by $U_j$, §§6–8 give
$$
\begin{aligned}
 [g(F-r_j)]_{T_i+H}
 &=T_i\mathbb E_{D_i}g\,\big(\ell(r_{*,j}-r_j)+z_i\delta_j\big)\\
 &=0 .
\end{aligned}
$$
Indeed the base contributes zero on $T_i$, and on $H$ the conditional mean introduces $D_i/Q_i$. Use $H=z_iT_i$ and $z_i=t_j$. This also gives the complementary slot, and a singleton selection is constant.

For a slot root at group $i$ the two possible source roots are $j,k$. As in J §8, these are the events of usage:
$$
\begin{array}{c|cc}
 & j& k\\\hline
 U_j&T+V+W+Z+H&\varnothing\\
 B_j&R+T+R_j&R_j\\
 U_k&T_j+W+Z+H&R+T+T_j+W+Z+H\\
 B_k&\varnothing&V+W
\end{array}
$$
Common parts use the same route at both roots. On each difference (2) gives the required mean $p_l$ of the mark. It remains to factor out the route share from its marked mass.

For $U_j$ on $T+H$ use the identity above; on $V$ the mark law is constant across $R_j,T_j$ and independent of the selection, which has the correct combined mean. On $W+Z$ this selection is independent with fixed shares. For $B_j$ use independence on $R$ and fixed shares on both split parts on $T$. For $U_k$ the difference is its $V$, independent with fixed shares. For $B_k$ use independence with fixed shares on each component of $V+W$. The dependence on $H$ affects only the first difference, so this completes the marginal check.

\newpage

# 10. Two nested subsets suffice

Normalize masses by $x_i x_k$, so $R,T,Z,H$ have masses $1,t,z,tz$. In the ordered case set $\gamma=1+z$, $e=0$. Otherwise put
$$
 C=2w_j,\qquad
 \gamma=\frac{z}{\ell B}=\frac{C(C+2z)}{2C+2z+1},\qquad
 e=\frac{tz(2z+1)}{2C+2z+1}.
$$
On the three marks write $N=\gamma t P_i-tzQ_i$. Then the required mark inequalities in either case are
$$
                          N(A)\ge-e .
$$
Indeed in (5) multiply by $\gamma t$ to get $e=tz(B-1)/B$. Always $\sum N=t(\gamma-z)=:S$ and $S+e$ is $t$ in the ordered case or $\gamma t(1-\ell)$ otherwise, hence nonnegative. Equivalently require
$$
                     N\in (S+e)\Delta-e\Delta,
$$
where $\Delta$ is the three-point probability simplex. The inequalities say the total negative part has mass at most $e$; pad both parts by the same nonnegative vector to obtain this representation.

Also (3) is exactly an interval for $[u]_Z$, by (2):
$$
      z r-\frac{tz(1-r)}{2b-1}
      \le [u]_Z\le
      z r+\frac{tzr}{2b-1}.                              \tag{6}
$$

For each sign, imposing only that end of (6), and each ordering of the marks, imposing just the first singleton and first two as a pair, we will find a local law. In each test all the remaining equalities are required. Section 11 explains why these twelve separate tests suffice for joint feasibility.

\newpage

# 11. Separation and atoms

The attainable pairs $([u]_Z,N)$ before imposing (6) and the mark inequalities form a compact convex set, nonempty by any of the tests. Suppose it misses the product of the interval with $(S+e)\Delta-e\Delta$. Strictly separate with a functional whose **maximum on the attainable set** is below its minimum on that product.

For the scalar coefficient use the lower end of (6) when nonnegative, the upper end otherwise. Order the three mark coefficients from largest to smallest. Their functional is a constant on the fixed-sum plane plus a nonnegative combination of sums on the first one and first two marks. Both sums can equal $-e$ simultaneously on the required set: put the negative part on the first mark and the positive part on the last. So the corresponding test attains at least the product minimum, a contradiction.

**Building each test.** Use all choices of one event $R,T,Z,H$ and bits $u,v,c=C_0,d=C_1$ obeying (1). For $Z$ distinguish base ($L=1$) and remainder ($L=0$); elsewhere $L=0$. Start each atom row with these 19 entries, using indicators for events:
$$
\begin{gathered}
 R,T,Z,H,(R+T)u,(Z+H)u,Rv,Zv,\\
 (R+T)C_l,\ (T+Z+H)C_l,\ (1-C_l)(1-u_l),\\
 R C_l(1-v_l)\qquad(l=0,\text{ then }1),\\
 L,Lu,Lv .
\end{gathered}
$$
Thus $u_1=1-u,v_1=1-v$. Attach entry $\sigma Zu$ for sign $\sigma=+1$ (lower) or $-1$ (upper), then two entries
$$
                 (\gamma T-H)[(c,d)\in A]
$$
for the two prefixes. When $\gamma<1$ divide these last two entries and their targets by $\gamma$.

\newpage

# 12. Targets and dual enumeration

Use $A=t(1+z)$ in this section. Then $p_l=Ar_l/(Ar_l+z s_l)$. The first 19 target entries are
$$
\begin{gathered}
 1,t,z,tz,(1+t)r,z(1+t)r,s,zs,\\
 (1+t)p_l,\ (A+z)p_l,\ (1+t)(1+z)(1-p_l)(1-r_l),\\
 p_l(1-s_l)\qquad(l=0,\text{ then }1),\\
 z(1-\lambda)(1,r,s).
\end{gathered}
$$
Append the signed endpoint of (6) and twice the same target $-e$ with §11's scaling. Add three negative coordinate units to the rows for slack in the last three entries. A nonnegative combination giving this target is precisely the required test. There are 41 distinct rows in dimension 22.

For $\gamma\ge1$ use parameter $X=\gamma-1$, for $\gamma\le1$ use $X=1/\gamma-1$. Thus the prefix factors are $(1+X)T-H$ and $T-(1+X)H$. In each of 24 systems enumerate the extreme rays of the dual cone as polynomials in $X>0$. This suffices by finite cone duality and verified full rank. Equality $\gamma=1$ follows also by continuity: at fixed $z>t$ increase $C$ slightly ($\gamma$ increases strictly), then take a limit in the compact simplex of normalized atom weights.

**Initialization.** Rows are affine in $X$. Sort them at zero and one. These orders correspond: for fixed initial entries the last two are either slack coordinates or an indicator pair multiplied by a common factor of fixed sign. Interpolate basis and inverse from those two values, checking the inverse identities as polynomials. This gives the rays for the basis rows.

\newpage

# 13. Elimination and clearing denominators

As in K §10 add the remaining constraints one by one. At each step check the new evaluations have only one sign among nonzero coefficients **within each polynomial**. Retain nonnegative rays. For rays $x,y$ with evaluations $a<0<b$ spanning a two-face, add $bx-ay$. Divide only by nonzero polynomials with nonnegative coefficients, checking exact division.

Indeed a new ray on the cutting plane lies in the relative interior of an old face of dimension at most two. Two distinct rays span such a face exactly if their common tight constraints are tight on no third ray. At least 20 common constraints are then tight. Intersect incidence masks and append the cutting equality. Final evaluations check all incidences.

There are 19376 rays for $\gamma>1$ and 19494 for $\gamma<1$, counting the twelve systems in each. In each range combine identical evaluations, adding the two final components since their targets agree and retaining the sign tag if component 20 is nonzero. This leaves 4823 and 4855 tests.

Put $J_0=1+U+Y$, $r=(U+Y)/J_0$, $s=U/J_0$, hence $U=s/(1-r)$. Write
$$
      n=2w+2t,\quad P=A(U+Y)+zU,\quad Q=A+z(1+Y)
$$
with $A=t(1+z)$. Clear the target through position 20 by the positive factor $J_0 P Q n(n+1)$. For the ordered case $X=z$ and the final two targets vanish. Otherwise use $C=2+W$, $W\ge0$, and substitute §10. Clear the evaluation with powers of $2C+2z+1$ in the upper range or $C(C+2z)$ in the lower. In both ranges the last targets after §11 scaling are $-tz(2z+1)$ divided by that respective denominator, before the common clearing factor.

\newpage

# 14. Polynomial positivity

There are two width ranges, three cases (ordered, upper and lower), hence $4(4823)+2(4855)=29002$ tests. Here are the rules used by **verify_law.py**.

1. Accept nonnegative coefficients. Optionally subtract nonnegative forms
$$
          a X^i-b X^m+c X^j,\qquad i+j=2m,\quad 4ac\ge b^2
$$
using positive integer weights, with $X$ now denoting the tuple of variables. Check the inequalities, midpoint and remainder. This is the arithmetic-geometric mean inequality.
2. For a variable split at $A/B$ use $(A+x)/B$ above or $Ax/[B(1+x)]$ below and clear the denominator. In each use $A,B$ are positive and independent of that variable. For the small and large widths use the respective sides of $Y=1/2$. In the ordered case use $z\le t$. New variables are nonnegative and endpoints follow by continuity.
3. For $z>t$ we can shift $z=t+z'$; a proof on the entire orthant needs no shift. In the original variables the upper and lower ranges respectively have $G\ge1$ and $G\le1$, where
$$
                      G=W^2+2W+2z(1+W).
$$
Use this inequality after shifting. Subtract monomials with positive weights times $G-1$ or $1-G$ as applicable. Process in increasing degree in $t,z',W$, checking all final coefficients. The constant term of $G$ vanishes, so this can clear a term at the cost of changes only in higher degrees.

These checks do not infer negativity when a sufficient rule fails. The next page gives the remaining subdivisions.

\newpage

# 15. Final subdivisions and counts

After the share substitution, let $V$ denote its new variable. Where needed, split one variable at one of these values, checking **both** sides:
$$
\begin{array}{c|c}
 z& V+1,\quad (V+1)(W+4)/4\\
 V& (2W+5)/z,\quad 6/z,\quad 7/z .
\end{array}
$$
The first row uses unrestricted coefficient and square checks after splitting. With the second row we may still use $G$ and the shift, since neither $z$ nor $W$ has been replaced.

For one last polynomial in the upper range and larger width, separate powers $0,1,2$ of $U$. Check power zero with the split at $6/z$ and power two with rule 3. For power one split $z$ at 2. Above 2 use squares. Below, $z=2x/(1+x)$ and the upper condition becomes
$$
                 W^2+2W+x(3+4W+W^2)\ge1 .
$$
Use the same subtraction rule with this left side. This step does not require $z>t$.

| Case | Width | Total | Direct | Further |
|:--|:--|--:|--:|--:|
| Ordered | Small | 4823 | 4296 | 527 |
| Ordered | Large | 4823 | 4542 | 281 |
| Upper | Small | 4823 | 4141 | 682 |
| Upper | Large | 4823 | 4387 | 436 |
| Lower | Small | 4855 | 4059 | 796 |
| Lower | Large | 4855 | 4313 | 542 |

Direct means nonnegative coefficients before the share substitution. All tests pass. This proves local feasibility and hence §1. $\square$

\newpage

# 16. Other routes

The all-merge conclusion extends to the following strongly connected networks on three hubs and any number of slots. Allow:

- direct arcs between distinct hubs;
- slots exiting to one hub with entrances from **one or both** other hubs;
- parallel copies of any allowed arc.

There is no rate condition. Here is a proof.

First combine parallel arcs by summing their rates. In the lift select one common representative per bundle, proportionally to the rates. This recovers the marginals because every collapsed tree occurrence has exactly these conditional channel probabilities. Keep the winning score on the selected copy and penalize the others.

Replace each direct arc by a separate slot with that entrance rate and unit exit rate. To deduce the result for the original graph from this expansion, consider only original roots. Every new exit there is forced. Tree products coincide after collapsing the new slots, and a score descends by putting the entrance score on the direct arc. The sum of scores of forced exits is constant. Thus strictness and all original marginals are preserved.

Now each hub receives a slot exit by strong connectivity. Complete missing entrances with positive rates tending to zero. At retained rates with zeros the graph is still strongly connected. Tree probabilities converge by the product formula. Take a convergent subsequence of the distributions on the finite set of exposed families. Every positive-mass family in the limit avoids every missing arc at every root by the zero marginals. Restricting its scores preserves strict comparisons.

This extension still requires the indicated two-step structure away from direct arcs. No unrestricted common-law theorem for three branching vertices is used or claimed.

\newpage

# 17. How to check

From the repository root run **python3 -B allmerge/verify_law.py**. The program uses **regions.py** for §13, with arithmetic from K and J. It takes no certificate or numerical optimizer as input.

For exponent addition each exponent occupies a byte. The cleared polynomials have total degree at most 20: through position 20 one can bound the degree by 11 from §13, the last numerator adds at most three to the common factor's degree, and at most three powers of quadratics are used. A cell substitution at most doubles total degree since numerator and denominator have degree at most two. At most two such substitutions on a branch are needed besides linear shifts. Domain subtractions raise the degree in the processed coordinates to at most one above its starting maximum, leaving other exponents fixed. Even allowing the other exponents their full previous bound gives less than 256. Midpoints are also checked coordinate by coordinate.

**Optional checks.** The symbolic audit compares 80 cleared entries and four parameter identities, checks atom tables 72 times and separately enumerates two specialized dual cones in slack coordinates. Direct tree enumeration on nine rational examples checks all 1416 arc marginals. In the recorded run, dropping the $T_i$ couplings failed on nine and dropping the $H$ couplings failed on six. These controls depend on the local solutions found. The calculations share some routines and are not formalizations.

**Context.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement; [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), [detailed balance](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L382-L388); [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3137), two branching vertices. The general fixed-drive problem remains open here.

Equal contributions. See the guide for code and licenses.
