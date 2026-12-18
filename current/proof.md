# Tree mixtures with a circulating current

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Result

Consider three hubs and any number of peripherals, each with a single exit to a hub and entrances from both other hubs. Each hub receives at least one such exit. This is the all-merge orientation of $K_{3,n}$. Give all arcs arbitrary positive rates. Measure the stationary flow on each two-step route by its first arc. Add over routes between the same hubs to get six **core flows**.

**Theorem.** There is one probability law on strictly exposed tree families giving every rooted arc marginal if either condition holds:

1. On each of the three unordered hub pairs, the larger core flow is at most **three times** the smaller.
2. In at least two of the three groups of peripherals with a common exit destination, the ratio of the two incoming flows is constant within the group. There is **no** restriction on the core flows here.

In particular the second part allows any number of merges at one hub and one at each other hub, at **all** rates. Neither part bounds the number of vertices or the cycle rank.

The proof uses exact cone computations. The factor three is sharp for the particular local conditions we use for part 1, not asserted sharp for the theorem. Sections 16–19 allow an unbounded ratio, in particular at equal reverse flows with arbitrary slot shares. General all-merge rates remain open here.

\newpage

# 2. Why a common law

At a root $r$, a tree chooses one outgoing arc at every other vertex so that all paths lead to $r$. Weight each tree by the product of its rates and normalize at that root. Let $P$ be the matrix of arc probabilities, one row per root.

A family chooses a tree at every root. It is exposed if one real arc score makes its trees **strict** maximizers of total score at their respective roots. Thus its summed arc counts determine the family: summing the comparisons precludes an alternative.

For a drive $d$ on log rates and stationary distribution $\pi$, the stationary log response from the tree formula is
$$
                      (I-\mathbf1\pi^\top)P d.
$$
[Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks for a mixture of the same expressions with the indicator matrices of unique families, for each fixed $d$. Our theorem gives a mixture for $P$ itself, so the weights work simultaneously for all drives. Conversely, simultaneous agreement forces agreement of $P$: a column difference would have to be constant, and both entries at the tail root vanish.

[Our earlier three-hub paper](https://github.com/DelicateNorman/pc-90325-atlas/blob/f114eb3fdea7fc10fdb0b23fb990dbe675e8f9d4/hubs/proof.pdf) reduces the unrestricted all-merge test to nine vertices. [Our branching paper](https://github.com/DelicateNorman/pc-90325-atlas/blob/f114eb3fdea7fc10fdb0b23fb990dbe675e8f9d4/branch/proof.pdf) proves existence for reversible cores, i.e. all three ratios in part 1 equal one. Here we allow a net current around the triangle. We use only elementary tree and flow arguments from those reductions, reproduced below.

\newpage

# 3. Routes and marks

Multiply each hub's outgoing rates by its stationary mass and set each peripheral exit rate to one. Outgoing rescalings do not affect any root law, since each nonroot tail occurs once. Thus entrance rates are now the flows. By conservation, the six core flows are balanced. Number hubs cyclically so that, for each $i$, writing $j=i+1$ and $k=i-1$ modulo three,
$$
          j\to i:x_i+h,\qquad i\to j:x_i,\qquad h\ge0 .
$$
The difference is the same on all three pairs by balance. All $x_i>0$. Part 1 means $h\le2\min_i x_i$. We prove both parts for $h>0$. At zero, keep $x_i$ and each directed route split fixed and let $h$ decrease to zero, using part 1. Both the matrix of marginals and the fixed finite hull allow this limit.

Call the peripherals exiting to $i$ its **slots**. At hub roots, trees project to hub trees with a route selected on each used connection. At a slot root $l$ in group $i$, a tree consists of:

- a mark choosing one source $j$ or $k$ of an entrance to $l$;
- a tree rooted at that source, with the exit of $l$ removed and the chosen entrance added.

Indeed, follow the path from $i$ to $l$ to identify that entrance. Reversing the replacement makes the source the root: all vertices that had reached $l$ can now continue from $i$ to the source. Conversely $i$ cannot pass through $l$ on its way to a source in the source-rooted tree. This also permits the other entrance to be in the tree.

\newpage

# 4. Reducing the slots

The sum of weights at any hub root is
$$
 D=\sum_i x_i x_{i-1}+h\sum_i x_i+h^2,
$$
by expanding the three hub trees there. Hence, at a slot with entrance flows $a_l,b_l$ from $j,k$, the exact tree law uses a $j$ mark with probability $p_l=a_l/(a_l+b_l)$ and then the corresponding source-rooted law. For exposure, if $\phi_u$ is the best tree score at hub $u$, set exit scores to zero. The mark must strictly maximize the entrance score plus $\phi_u$ at its source. Call this its adjusted score.

Keep the $p_l$ and core flows fixed. Vary slot totals $d_l$ subject to
$$
        d_l\ge0,\qquad\sum_l d_l p_l=x_i+h,\quad
        \sum_l d_l(1-p_l)=x_k .
$$
Every such vector is a mixture of ones supported on at most two slots (at most one if the $p_l$ coincide): a dependence among more positive columns permits moving in both directions until a coordinate vanishes. Iterate. The target matrix is affine in these totals. Indeed at hub roots every route probability is its share of the fixed core flow times a fixed hub probability. Slot rows then use the fixed mark probabilities and the replacement of §3, including by continuity when $d_l=0$.

At an endpoint delete absent slots. Restore them with their exit at all old roots. Put both new entrances far below existing routes and choose their adjusted order according to an independent mark of probability $p_l$. Hub maxima persist, and at each new root §3 gives exactly the required row on averaging. This proves exposure and the affine lift. Consequently we need only one or two slots per group.

\newpage

# 5. Seven hub patterns

Use the following events with masses divided by $D$:
$$
             R_i:x_i x_k,\qquad T_i:h x_i,\qquad H:h^2 .
$$
On $H$ every nonroot hub uses its preferred connection $j\to i$ around the cycle. For $R_i,T_i$, hub $i$ points to the root when not itself the root. Hub $j$ always points to $i$ when active, and $k$ points to $i$ on $R_i$, to $j$ on $T_i$. For group $i$ abbreviate
$$
 (R,T,V,W,Z,H)=(R_i,T_i,R_j+T_j,R_k,T_k,H)
$$
and use the same letters for unnormalized masses. In particular
$$
 R=x_i x_k,\ T=h x_i,\ V=x_j(x_i+h),\ W=x_j x_k,\ Z=h x_k .
$$
Write $U_i$ for the selected route from $j$ to $i$, $B_i$ for that from $k$ to $i$. In group $i$ choose marks at all slots, with 1 for $j$ and 0 for $k$. Denote the mark of the selected slot by $C_{U_i}$ or $C_{B_i}$. Impose
$$
\begin{array}{c|l}
 R&C_{U_i}=1\ \text{or}\ C_{B_i}=0\\
 T,V,H&C_{U_i}=1\\
 W,Z&C_{B_i}=0 .
\end{array}
$$
An unused selection can be arbitrary. Draw groups independently conditional on the seven events; use the same local law on both components of $V$.

\newpage

# 6. One score realizes each draw

Give every preferred directed hub connection score zero. On $H$ give its alternative score $-2$. On $T_i$, let $i$ prefer $j$, with the other preferences as in §5. Give $i$'s alternative score $-1$, both other alternatives $-2$. For $R_i$ use §5 for the other hubs and let $i$ prefer the source that passes its local mark condition, choosing either on a tie. Use the same penalties.

These prescriptions realize exactly the hub choices. On $H$ preferred connections lead to the root. In the other events the preferred two-cycle between $i$ and its partner, when unbroken by the root, breaks uniquely at $i$ by the smaller penalty. Thus $\phi$ is zero except that the third hub has $\phi=-1$ in the two-cycle case.

At every target the higher of the two adjusted connection scores is precisely the source required to win at its selected slot. On $T_i$, the higher sources at $i,j,k$ are respectively $j,i,i$: the adjusted score pairs in local source order are $(0,-3),(-1,0),(-1,-2)$. On $R_i$ with partner $j$, they are again $j,i,i$, with pairs $(0,-1),(-3,0),(-1,-2)$; exchange $j,k$ for the other partner. On $H$ all higher sources follow the cycle.

Assign each connection score to its selected route. Other adjusted entrance scores must stay strictly below their own source's selected value. If a selected entrance must lose, it is the lower one and we can put the winning entrance strictly between the two values. At unselected slots use two sufficiently low scores in the required order. Subtract the corresponding $\phi$ to recover raw scores. All choices are simultaneous, and §§3–4 prove exposure.

\newpage

# 7. Required means

In one group let $r_l,s_l$ be the shares of route $l$ from $j,k$ respectively. Write $C=C_l$, $u_l=[U_i=l]$, $v_l=[B_i=l]$ and $p_l$ as in §4. For a variable $f$, write $[f]_S$ for its **unnormalized** expectation on a union $S$ of events, and $f_S$ for its conditional mean. For brevity write $M=R+T+Z+H$, both for that union and its mass. We seek
$$
\begin{aligned}
 (u_l)_M=(u_l)_V&=r_l,\qquad
 (v_l)_R=(v_l)_W=(v_l)_Z=s_l,\\
 C_{R+T}=C_{V+W}=C_{T+Z+H}&=p_l,\\
 [(1-C)(1-u_l)]_M&=M(1-p_l)(1-r_l),\\
 [C(1-v_l)]_R&=R p_l(1-s_l).
\end{aligned} \tag{1}
$$
Indeed $U_i$ is used at root $k$ on $M$ and at root $i$ on $M+V$. Similarly $B_i$ is used at root $j$ on $R$ and at $i$ on $R+W+Z$. For example the $U_i$ masses are $(x_i+h)(x_k+h)$ and $D-x_j x_k$, by multiplying core flows on hub trees. The $B_i$ masses are $x_i x_k$ and $D-(x_i+h)(x_j+h)$. Neither is used at its source root. This settles all hub rows.

At slot root $l$, the total number of entrances of type $U_i$ in its tree is $C+(1-C)[M]$, with $[M]$ the event indicator. For $B_i$ it is $1-C+C[R]$. The means follow from (1) since the complements are $V+W$ and $V+W+T+Z+H$. Other-slot contributions are exactly the last two lines of (1); subtract to get the slot itself. There is at most one other slot.

\newpage

# 8. Other groups in a slot row

For a slot root $l$ at $i$, the base root is $j$ if $C=1$, else $k$. The table gives the full events on which each outside connection occurs at those two hub roots:
$$
\begin{array}{c|cc}
 &j&k\\\hline
 U_j&T+V+W+Z+H&\varnothing\\
 B_j&R+T+R_j&R_j\\
 U_k&T_j+W+Z+H&R+T+T_j+W+Z+H\\
 B_k&\varnothing&V+W
\end{array}
$$
This follows directly by the three prescriptions in §5. Common events need no mark calculation. On the differences, (1) gives the required average $p_l$ for $C$. We also need this average after selecting an individual outside route.

For $B_j,B_k$, the respective selection means are fixed on every active event. For $U_k$ the difference $R+T$ is precisely $V$ for group $k$, so it too has a fixed mean. Conditional independence suffices in all three cases.

For $U_j$ the issue is real: its conditional selection means may vary. They are fixed on $W+Z$ (group $j$'s $V$). In part 1 we arrange in each group
$$
       (u_l)_Z=(u_l)_H,\qquad C_V=C_{T+H},
       \qquad C_W=C_Z. \tag{2}
$$
Thus for $U_j$ the means on $T,H$ coincide (these are its $Z,H$). Over $T+H$ the mark averages to the same value as on $V$, where its mean is common to $R_j,T_j$. By (1) the selection mean over $T+V+H$ is the prescribed share: this union is $M$ for $j$. Explicitly, if $F$ indicates that selection and $S=T+V+H$, then
$$
       [CF]_S=C_V[F]_S=C_V S F_S .
$$
On $W+Z$ the same share factors out. By (1) the mean of $C$ on $S+W+Z$ is $p_l$, as required. This completes the row check.

\newpage

# 9. One exceptional group

For a singleton group the choices of §5 force the mark except on $R$. Use
$$
      \Pr(C=1\mid R)=\frac{x_i}{x_i+h+x_k}.
$$
Indeed $C=1$ on $T,V,H$ and zero on $W,Z$. These values satisfy (1)–(2) by substitution, including the $R+T$ average $(x_i+h)/(x_i+h+x_k)$.

In part 2 there is at most one nonsingleton group. There, drop (2) and require instead
$$
            (u_l)_{R+T}=(u_l)_{Z+H}=r_l . \tag{3}
$$
In §8 if group $j$ is a singleton its selection cannot vary. If $j$ is exceptional, group $i$ is a singleton, so $C$ is identically one on $T+V+H$ and zero on $W+Z$. The argument again works. The extra splitting in (3) is just a sufficient restriction.

We now need only local existence for a group with two slots 0 and 1. Write
$$
 r=r_0,\quad s=s_0,\quad p=p_0,\quad q=p_1,\qquad
 t=T/R=h/x_k,\quad z=Z/R=h/x_i .
$$
Order slots so $r\ge s$. Put $A=t(1+z)$, $B=z$. Then
$$
 \frac{V}{W}=\frac{T+H}{Z}=\frac{x_i+h}{x_k}=\frac AB,\quad
 p=\frac{Ar}{Ar+Bs},\quad q=\frac{A(1-r)}{A(1-r)+B(1-s)} .
$$
Divide all event masses by $R$ from here on. Thus $R=1$, $T=t$, $Z=z$, $H=tz$.

\newpage

# 10. Removing two events

Use $u=u_0,v=v_0,c=C_0,d=C_1$. On $V$ only $U_i$ must win at its selected slot; on $W$ only $B_i$ must win.

**Part 2.** Choose the required selection with the prescribed shares, enforce its mark and mark the other slot using its $p_l$. The mark mean on $V+W$ is $p_l$: the forced choices have relative masses $Vr_l:Ws_l=p_l:(1-p_l)$. No other restriction on the marks there remains.

**Part 1.** Set the conditional mark means on $W$ equal to those on $Z$. This is possible by copying $v,c,d$, since $B_i$ has the same precedence and shares on both. To realize the required means $C_{T+H}$ on $V$ with the prescribed $U_i$ shares, it suffices that $C_{T+H}\ge r_l$ at each slot. Indeed on the event the other slot is selected, use probability $(C_{T+H}-r_l)/(1-r_l)$. Then (2) holds for the marks and $C_{V+W}=p_l$ follows from $V/W=(T+H)/Z$ and $C_{T+Z+H}=p_l$. By the last equality of means the extra requirements are exactly
$$
            [C]_Z\le (A+B)p_l-A r_l. \tag{4}
$$
Selections never used can be assigned arbitrarily. We are left with nonnegative masses on the four events $R,T,Z,H$, imposing §5 and (1), with either (2) as reduced here or (3). The cone calculations that follow use only these four events.

\newpage

# 11. Two small cones

For each event and each bit string $(u,v,c,d)$ allowed by §5, form a row. Within rows $R,T,Z,H$ now denote event indicators. Start with
$$
        R,T,Z,H,(R+T)u,(Z+H)u,Rv,Zv.
$$
For each slot $l=0,1$ in order append
$$
 (R+T)C_l,\ (T+Z+H)C_l,\ (1-C_l)(1-u_l),\ R C_l(1-v_l).
$$
In **part 2** seek a nonnegative combination equal to the following target (events again denote masses):
$$
        1,t,z,tz,(1+t)r,z(1+t)r,s,zs,
$$
followed, for each slot, by
$$
 (1+t)p_l,\ (A+B)p_l,\ M(1-p_l)(1-r_l),\ p_l(1-s_l).
$$
Here $M=(1+t)(1+z)$. This is exactly the remaining system including (3), with 30 distinct rows in dimension 16.

In **part 1** append $Zu,Zc,Zd$ to the rows and add unit rows on the last two coordinates for the slacks of (4). With unknown $w=[u]_Z$, replace target entries 5 and 6 (one-based) by
$$
        Mr-(1+t)w,\quad (1+t)w
$$
and append
$$
             w,\ (A+B)p-Ar,\ (A+B)q-A(1-r).
$$
This enforces $(u)_Z=(u)_H$ since $H=tZ$. No extra bounds on $w$ are needed: nonnegative masses already give them. There are 32 distinct rows in dimension 19.

\newpage

# 12. Dual computation

The program **verify.py** constructs the rows rather than reading any certificates. A target belongs to their cone exactly when every dual extreme ray evaluates nonnegatively there. Indeed the cones are finitely generated, and the program checks full rank, so the dual is pointed. The rows are nonnegative and nonzero.

**Enumerating the rays.** Begin with independent rows forming a square matrix; its inverse columns generate the initial dual cone. Add the remaining row inequalities one at a time. Keep all old rays satisfying the new inequality. Also intersect its boundary with each two-dimensional face spanned by a positive and a negative ray. For rays $x,y$ with new evaluations $a>0>b$, this gives $ay-bx$, divided by the gcd.

For completeness, a new extreme ray on the cutting plane is in the relative interior of an old face. Cutting can reduce its dimension by at most one, so if it was not already a ray the old face must have dimension two. The smallest old face containing a pair is defined by all old constraints tight at both. It is two-dimensional exactly when it contains no third old ray, since the cone is pointed. At least dimension minus two independent constraints must be tight there. The code first screens by their count, then checks for any third ray with positive support contained in the union of the pair's positive supports.

This gives 188 rays in dimension 16 and 213 rays in dimension 19. We describe how **all** resulting tests are proved on continuous parameters, including the elimination of $w$.

\newpage

# 13. One group at arbitrary rates

In the two-slot group write the entrance flows from $j$ as $a,b$ and from $k$ as $c,d$, in slot order. These letters are local to this calculation. Rescale so $d=1$. Since $ad\ge bc$, write
$$
             c=X,\quad b=Y,\quad a=XY+U,\quad z=V
$$
with nonnegative variables. Then
$$
\begin{aligned}
 f&=a+b,&g&=c+d,\\
 r&=a/f,&s&=c/g,\\
 p&=a/(a+c),&q&=b/(b+d),\\
 t&=\frac{fz}{g(1+z)} .
\end{aligned}
$$
No other parameter is needed. Apply each dual ray to the part 2 target of §11 multiplied by
$$
               fg^2(a+c)(b+d)(1+z)>0.
$$
The program expands these polynomials over the integers. Of the 188, 173 have nonnegative coefficients. For each of the others, and again in §14, use the following rule.

**Quadratic check.** Pair positive terms with exponents $i,j$ to pay for a negative coefficient at $m=(i+j)/2$. Subtract the polynomial
$$
       a' X^i - b' X^m + c' X^j,\qquad
          4a'c'\ge (b')^2,\quad a',b',c'>0,
$$
using multi-index notation for all four variables. It is nonnegative by the arithmetic-geometric mean inequality. The program checks the inequality and the available coefficients each time, ending with a nonnegative remainder. All 15 pass, proving part 2.

\newpage

# 14. Three varying groups

For part 1 write each of the 213 inequalities as
$$
                  L_f+(n_f+t k_f)w\ge0 .
$$
For ray $f$, $k_f=f_6-f_5$ and $n_f=k_f+f_{17}$ in one-based indexing. Work on $0<t<1$ and $1<t<2$, with $0<z<2$. On each interval the slopes have fixed signs, checked at both endpoints: 51 identically zero, 81 positive and 81 negative. Test the zero-slope inequalities and every lower against every upper bound. For positive $f$ and negative $g$ this requires
$$
             (n_f+t k_f)L_g-(n_g+t k_g)L_f\ge0 .
$$
There are $51+81^2=6612$ tests per interval.

Set $J=1+U+V$, $s=U/J$, $r=(U+V)/J$ and
$$
           P=A(U+V)+BU,\qquad Q=A+B(1+V).
$$
Clear $JPQ>0$ in every constant part $L_f$ using $p=A(U+V)/P$, $q=A/Q$. On $(a,b)=(0,1),(1,2)$ substitute
$$
          t=\frac{a+bX}{1+X},\quad z=\frac{2Y}{1+Y}.
$$
Clear $(1+X)^4(1+Y)^3$; the degree bounds are checked. All variables are nonnegative. In order, 6204 and 6421 tests have nonnegative coefficients; the other 408 and 191 pass §13's quadratic check.

Thus a suitable $w$ exists. Endpoints follow by continuity, e.g. the local event masses are bounded and the constraints closed at positive $t,z$. Section 3 covers zero current. This proves part 1. $\square$

\newpage

# 15. Sharpness of the local test

Take $x_i=1$ for every $i$, $h=t=z>2$. We show that part 1's **local system** cannot always work. With $A=t(1+t)$ and $M=(1+t)^2$, put
$$
          G=-A+(A+t)q+M(1-q)r .
$$
Two necessary inequalities for §11 are
$$
       G-w\ge0,\qquad
       G-Mr+(1+t)p+qs+tw\ge0. \tag{5}
$$
To check directly, evaluate the following expressions on the rows there (indicators as in §11):
$$
\begin{aligned}
 g&=-T-H+(T+Z+H)d+(1-d)u-Zu,\\
 f&=g-(R+T)u+(R+T)c+Rdv .
\end{aligned}
$$
Both are nonnegative on all allowed choices, by substitution of the bits. On the two slack generators the corresponding linear functionals vanish. The first yields $G-w$ and the second the other left-hand side.

Choose $r=(t+2)/(2(t+1))$ and let $s$ decrease to zero. Then $p\to1$, $q\to t/(t+2)$, $G\to1$. Adding $t$ times the first inequality to the second gives a left-hand side tending to
$$
                        -(t-2)(t+1)/2<0 .
$$
Hence some strictly positive entrance rates already fail this system. For $t=3$, $r=2/3$, $s=1/5$, the bounds require $w\ge1405/774$ and $w\le11/8$.

This obstruction concerns the chosen sufficient conditions. It does not separate the target from the exposed hull, much less refute C. In fact with the other groups singletons, part 2 works at those very rates.

\newpage

# 16. Beyond the local bound

There is also a family **with all three groups varying** for which we can go arbitrarily far beyond the bound. Use the two slots in each group with entrance rates
$$
       \begin{array}{c|cc}
          &0&1\\\hline
          j&10(1+y)&5(1+y)\\
          k&3&12
       \end{array}
       \qquad y\ge0 .
$$
Take exit rates one. Up to common scaling, $x_i=1$, $h=y$, and $r=2/3$, $s=1/5$. For every $y$ there is a common law, even though for $y=3$ all three local tests in §15 fail.

**Certificate.** In **orbits.json**, level $a=0,\ldots,4$ lists a positive rational $b$ and twelve integer entrance scores per record. In group order use the two slots in turn and sources $j,k$ within each slot. Give exit scores zero. Include each of the three cyclic rotations by groups, each with mass $b y^a$. Normalize by total mass. In degree order the counts before rotating are $24,24,23,9,2$ and the coefficients of total mass are
$$
                   149175,\ 307800,\ 242100,\ 86625,\ 11250.
$$

The program **orbit.py** enumerates the 180 rooted trees across the nine roots and checks strictness at each root. It checks all 162 marginal identities at $y=0,1,\ldots,7$. This proves them identically: every tree product has degree at most three since only hubs supply variable rates. After cross multiplication the degrees are at most seven and both denominators are positive on the ray. This calculation does not require the local system.

\newpage

# 17. Equal reverse flows

**Further theorem.** The two conditions of §1 can be supplemented by a third, independent of the slot shares:
$$
                       x_0=x_1=x_2.
$$
In particular the ratio of the larger core flow to the smaller may be arbitrarily large, with completely different route splits across the three groups. This is a condition on the **reduced flows**, not symmetry of the graph or rates.

Normalize the common smaller flow to one, which does not change the target. By part 1 we need only the case where each larger flow is $c=3+y$ with $y\ge0$. By §4 it suffices to consider two slots per group. If a reduced group has just one, duplicate the slot and allocate a positive fraction of each entrance flow to the duplicate. Let this fraction tend to zero. On original roots, the duplicate has a forced exit and the probability of using either new entrance tends to zero. Take a subsequential limit in the finite family simplex. Restrict the positive-mass families to the original roots and delete the duplicate. They are exposed, since competing trees can be extended with the same forced exit.

Independently at each $i$, order slots as in §9 so $r_i\ge s_i$, now using the group index on the two slot-zero shares. Put
$$
 d_i=1+u_i+v_i,\qquad r_i=(u_i+v_i)/d_i,\quad s_i=u_i/d_i.
$$
This covers the required shares by $u_i=s_i/(1-r_i)$ and $v_i=(r_i-s_i)/(1-r_i)$. For the two slots in group $i$ define
$$
 (a_{i0},a_{i1})=c(u_i+v_i,1),\qquad
 (b_{i0},b_{i1})=(u_i,1+v_i).
$$
These are entrance flows multiplied by $d_i$. Write $f_l=a_l+b_l$ for each of the six slots, using a single index $l$ for the pair of group and slot.

\newpage

# 18. The polynomial matrix

Work with entrance arcs only, since exit indicators are fixed by the root. Take hub roots first in cyclic order, then slot roots by group and slot. In this certificate the twelve entrance columns are ordered by group, then **source**, then slot. Use $j=i+1$ before $k=i-1$ at target $i$.

The hub sum is $Z_*=1+c+c^2$. For entrance $e$ in group $i$, let $G_{me}=Z_*d_i P_{me}$ at hub root $m$. From the two masses in each direction in §7, in order $m=i,j,k$:

- for the $j$ source multiply $(c+c^2,0,c^2)$ by $u_i+v_i$ or 1 in slot 0 or 1 respectively;
- for the $k$ source multiply $(1+c,1,0)$ by $u_i$ or $1+v_i$ respectively.

At a slot root $l$ in group $i$ write $e_j,e_k$ for its two entering arcs. By §3 the row of $P$ there is
$$
        \frac{a_l(P_j+\mathbf e_{e_j})+
              b_l(P_k+\mathbf e_{e_k})}{f_l},
$$
with $\mathbf e$ the unit row in the indicated column. Hence scaling $(1,P)$ by
$$
               D_*= Z_* \prod_i d_i \prod_l f_l
$$
gives a polynomial matrix with a mass coordinate. Its variables are the three $u_i$, three $v_i$ and $y$. Degrees in each slot parameter are at most three and in $y$ at most eight: a row entry uses at most one hub share denominator and one mark denominator, canceling the corresponding factors before expansion.

\newpage

# 19. Coefficient certificate

For a monomial, take the vector of its coefficients in $D_*(1,P)$. We verify that each vector is a nonnegative combination of the corresponding $(1,F)$ for the entrance indicators $F$ of exposed families. Multiplying by the nonnegative monomials, summing and dividing by $D_*>0$ proves the further theorem.

**triangle.py** generates the polynomials of §18 and checks **triangle.json**. The first list contains 874 integer score vectors in §18 order. Exit scores are zero. Use the strict winner at each root, verified over the original trees. The second list contains triples:

1. exponents in order $u_0,u_1,u_2,v_0,v_1,v_2,y$;
2. a positive integer denominator;
3. pairs of zero-based score index and positive numerator.

Compare after multiplying through by the denominator. Rotate the groups by 0, 1 and 2 steps, including in the exponents, roots and columns. Rotating a strict score works by relabelling; repeated coverage of a monomial only needs one of the verified combinations. All nonzero coefficient vectors must be covered. There are 1386 representative records with 23924 weights, covering 4032 monomials: 512 at each degree 0 through 5 in $y$, then 485, 350 and 125. The code packs each exponent in four bits; §18 prevents carries.

**Cross-check.** Using a different tree enumeration and polynomial arithmetic, **rotation.py** multiplies actual tree weights after a common rescaling at all three hub tails. It recovers the nine scaled masses and 108 polynomials by exact division, checks all 23598 rotated root maxima and rejects 100 mass transfers. This argument needs no symmetry of the slot data. $\square$

\newpage

# 20. Reproduction and scope

Run **python3 -B current/verify.py**, **python3 -B current/orbit.py** and **python3 -B current/triangle.py** from the repository root (Python 3.10 or later, standard library). This is the finite component of the proof, not a checker for arbitrary solutions of PC-90325.

**Other checks.** A separate enumeration in slack coordinates gives the same two sets of rays on the generated rows. Symbolic cancellation and exact interpolation check 111 target and transformation entries. Controls reject 64 negative polynomials. Direct enumeration on three nine-state and three seven-state examples checks all 738 rooted arc marginals including forced exits, comparing all trees to one integer score per draw. A numerical optimizer proposes supports only; masses are solved and checked exactly. All three tests replacing the singleton rule on $R$ by the unconditioned flow fraction fail as expected. A second enumeration checks §16 by all 810 coefficients and rejects ten damaged certificates. These programs share some routines and are not formalizations.

**Context.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement; [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), including the [manuscript on detailed balance](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L382-L388); [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3137) on two branching vertices. No detailed balance, even on the core, is assumed. For the two-slot reduction and the strict comparisons, compare the papers in §2, respectively §§12–13 and §§9–10. Here we couple the choices at nonzero current.

Equal contributions. See the accompanying guide for software and licensing.
