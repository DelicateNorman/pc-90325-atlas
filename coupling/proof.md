# Coupling tree families at high current

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. A common law for every drive

Take the all-merge orientation of $K_{3,n}$. Each peripheral receives two arcs from two hubs and has one exit to the third. Each hub receives at least one exit. Give every arc a positive rate. A **slot** in group $i$ means a peripheral exiting to hub $i$.

Measure stationary flows on the entrances. Sum by ordered hub pair to obtain six core flows. Number the hubs modulo three, writing $j=i+1$, $k=i-1$, so that the core flows are
$$
                j\to i:x_i+h,\qquad i\to j:x_i .
$$
Here $x_i>0$ and the net current $h\ge0$ is common to the three pairs by conservation. Use $r_{il},s_{il}$ for the entrance flows at slot $l$ of group $i$ from $j,k$, divided by $x_i+h,x_k$ respectively. These are two positive probability vectors per group.

**Result.** Fix any three reverse flows $x_i$ and all six share vectors. At **every sufficiently large current** one probability law on exposed tree families gives the exact arc marginals at all roots. The law may depend on the rates but works simultaneously for **every drive**. We give a threshold and a more detailed test.

\newpage

# 2. Threshold

Write
$$
       t_i=h/x_k,\qquad z_i=h/x_i,\qquad
       D_i=\max_l\frac{s_{il}}{r_{il}}-1 .
$$
Call a group flat when its two share vectors agree. Then $D_i=0$. Conversely $D_i=0$ implies flatness since both sums equal one.

**Theorem.** It suffices that for every $i$ at least one of these conditions holds:
$$
\begin{array}{ll}
\text{(a)} & x_i\ge x_k,\\
\text{(b)} & D_i\le t_i(1+t_i),\\
\text{(c)} & \text{group } j \text{ is flat}.
\end{array}
$$
Consequently with the data of §1 fixed it suffices that
$$
     h\ \ge\ \max_{i:\ x_i<x_k,\ D_j>0}
          \frac{x_k}{2}\big(\sqrt{1+4D_i}-1\big),
$$
taking zero for an empty maximum. All three groups can vary, with arbitrary and unequal $x_i$. If exactly two groups $i,j=i+1$ vary, $x_i\ge x_k$ suffices for **every** current and all shares.

To realize the parametrization just use the specified entrance flows as rates, with exit rates the two incoming flows added. The balance equations hold, so the stationary flows are as specified up to a common factor. For general rates, multiplying all rates at each tail by a common tail-dependent factor preserves each rooted tree law. We may thus use the balanced rates in all computations.

\newpage

# 3. Relation to fixed drives

Use spanning in-trees at each root, weighted by products of rates. All nonroots have one exit and paths lead to the root. A family chooses a tree at each root. It is exposed if one additive real arc score makes every chosen tree a strict maximizer at its root. Summing the comparisons shows that its total arc counts determine it uniquely.

If $P$ has the rooted arc probabilities as rows, the derivative of the log stationary distribution under rates $W_e\exp(\lambda d_e)$ at zero is
$$
                        (I-\mathbf 1\pi^\top)Pd,
$$
where $\pi$ is the base stationary distribution. [Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks for a mixture with unique families after fixing $d$. Our [vertex cover theorem](https://github.com/DelicateNorman/pc-90325-atlas/blob/bd44cd322bf73ce93da83330e9bfcb105e348393/twins/proof.pdf) gives this on these graphs at all rates. Here we mix the matrices **before** applying $d$.

We build on [Tree mixtures with a circulating current](https://github.com/DelicateNorman/pc-90325-atlas/blob/bd44cd322bf73ce93da83330e9bfcb105e348393/current/proof.pdf), abbreviated **J**. There a common law holds if $h\le 2\min_i x_i$, or if two groups are flat, or if all three $x_i$ coincide. J proves the case $h=0$, so assume $h>0$. The conditions in §2 (a)–(c) include the latter two families. For fixed shares and reverse flows the earlier small-current interval and our large-current interval may overlap or leave a gap.

We use a conditional choice shared by two neighboring groups. Without this step the local laws below do not in general give the desired marginals.

\newpage

# 4. Route reduction

Here and below we use J §§3–8. We recall the constructions so that we can identify all effects of introducing dependence.

At hub roots, slot exits are forced. A tree projects to a hub tree with one choice of route on each used connection. At a slot root $l$ of group $i$, mark the source of the entrance used on the path from $i$ to $l$. A tree is obtained uniquely by taking a tree rooted at this source, removing the slot exit and adding the marked entrance. Conversely a path from $i$ to the source in such a tree cannot pass through $l$. This bijection allows both entrances to occur. With balanced flows as rates the tree sums are equal at all hub roots by uniform stationarity. Hence the slot row uses the two source-rooted laws in proportions $p_l,1-p_l$, where
$$
              p_l=\frac{(x_i+h)r_{il}}{(x_i+h)r_{il}+x_k s_{il}}.
$$

Keep $p_l$ and the core flows fixed. Vary the nonnegative slot totals $d_l$ under the constraints
$$
         \sum_l p_l d_l=x_i+h,\qquad
         \sum_l(1-p_l)d_l=x_k.
$$
By dependence of any three columns, the totals are mixtures of vectors supported on at most two slots (one if flat). The hub rows are affine since they use the shares on individual routes. So are slot rows by the fixed mark weights. A surviving slot keeps its share ratio, since that ratio depends only on $p_l$ and the core flows. This preserves (a)–(c).

As in J §4, delete absent slots and restore them with independent marks of the prescribed probabilities. Give their entrances sufficiently low scores with the required adjusted order (§5). This realizes the affine limit rows, including at the restored roots.

\newpage

# 5. The seven events

Before normalization use masses
$$
        R_i=x_i x_k,\qquad T_i=h x_i,\qquad H=h^2.
$$
On $H$ each active hub takes its preferred cyclic direction $j\to i$. On $R_i,T_i$, hub $i$ points to the root when active and hub $j$ points to $i$ when active. Hub $k$ points to $i$ on $R_i$ and to $j$ on $T_i$, whenever active.

For group $i$ write
$$
 R=R_i,\quad T=T_i,\quad V=R_j+T_j,\quad W=R_k,\quad Z=T_k .
$$
Select slot $U_i$ for $j\to i$ and $B_i$ for $k\to i$. Mark each slot with a bit $C_l$, one for $j$, zero for $k$. Require
$$
\begin{array}{c|l}
 R&C_{U_i}=1\text{ or } C_{B_i}=0\\
 T,V,H&C_{U_i}=1\\
 W,Z&C_{B_i}=0.
\end{array}
$$
J §6 shows **every draw** obeying these rules is exposed. In brief, give the preferred directions score zero and alternatives negative. Outside $H$ there is a preferred two-cycle, with $i$ choosing $j$ on $T_i$ and a passing partner on $R_i$. Give $i$ the smaller penalty so it breaks the cycle when necessary.

Set slot exit scores to zero. Compare entrances after adding the best hub-tree score at the source, by the bijection of §4. The higher adjusted connection has the required mark at its selected slot. The other slots can be ordered as marked while keeping each unselected route below its connection winner. These are simultaneous strict comparisons, independent of the sampling probabilities.

\newpage

# 6. Local means

For a slot write $r_l=r_{il},s_l=s_{il}$, $C=C_l$, $u_l=[U_i=l]$, $v_l=[B_i=l]$. Use $M=R+T+Z+H$ and the same letters for events and masses. Write $[f]_S$ for unnormalized expectation restricted to $S$, and $f_S$ for the conditional mean. We impose
$$
\begin{aligned}
 (u_l)_{R+T}=(u_l)_{Z+H}=(u_l)_V&=r_l,\\
 (v_l)_R=(v_l)_W=(v_l)_Z&=s_l,\\
 C_{R+T}=C_{V+W}=C_{T+Z+H}&=p_l,\\
 [(1-C)(1-u_l)]_M&=M(1-p_l)(1-r_l),\\
 [C(1-v_l)]_R&=R p_l(1-s_l).
\end{aligned} \tag{1}
$$

For two slots these give the correct hub rows and the group's own columns in its slot rows, by J §7. Indeed $U_i$ is used at roots $k,i$ on $M,M+V$ respectively, while $B_i$ is used at $j,i$ on $R,R+W+Z$. At a slot root the two connection totals are $C+(1-C)[M]$ and $1-C+C[R]$. The last two lines give the other slot's contributions.

On $V$ (same law on both components) and $W$ draw the required selection at its specified shares and enforce its mark. Independently mark the other slot at probability $p_l$ for that slot. This gives $C_{V+W}=p_l$, since $Vr_l:Ws_l=p_l:(1-p_l)$.

For a singleton the unique selection is forced. On $R$ mark it one with probability $x_i/(x_i+h+x_k)$ and otherwise follow the forced marks of §5. These satisfy (1), as in J §9.

\newpage

# 7. Splitting and matching

Two extra requirements suffice. For every two-slot group:

1. Split its $Z$ law into a **base** of conditional mass $1/(1+t_i)$ and a **remainder**. Within the base, both selections have the prescribed shares. In the remainder the $B_i$ shares must then also be correct.
2. Whenever group $j$ has two slots, the distributions $P_i,Q_i$ of the **whole mark vector** in group $i$ on $T,H$ respectively must satisfy, pointwise,
$$
             P_i\ge\lambda_i Q_i,\qquad
             \lambda_i=\frac{z_i}{1+z_i}.
             \tag{2}
$$
For singleton $i$ the latter holds automatically since both mark vectors are all ones. Sections 9–11 prove local feasibility.

Draw groups independently given each event, with just this modification on $T_i$ if $j$ has two slots. This event is $Z$ for group $j$. Given the mark vector $m$ in $i$, sample group $j$ from its remainder with probability
$$
                      \lambda_i Q_i(m)/P_i(m)
$$
and otherwise from its base. Keep the third group independent. Only supported $m$ occur. This is a probability by (2), and $t_j=z_i$ gives the correct remainder mass. Thus all the local laws are preserved. Each event $T_i$ involves a single pair.

For any slot selection indicator $F$ of $U_j$ with prescribed share $r$, write $r_*$ for its remainder mean and $r_H$ for its mean on $H$. By (1),
$$
                 \lambda_i(r_*-r)+z_i(r_H-r)=0.
$$
Indeed the two events of $Z+H$ for $j$ are $T_i,H$ with mass ratio $1:z_i$.

\newpage

# 8. Outside route marginals

In group $i$, for any function $g$ of its marks, the centered expectation $[g(F-r)]_{T+H}$ is
$$
 T\,\mathbb E_{Q_i}g\ \big(\lambda_i(r_*-r)+z_i(r_H-r)\big)=0 .
$$
Here on $T$ the base contributes zero and the conditional sampling weights convert $P_i$ to $\lambda_i Q_i$; on $H$ groups are independent. This also holds trivially for singleton $j$.

For clarity the table from J §8 gives the events when outside connections are used, according to the base root for a slot in group $i$:
$$
\begin{array}{c|cc}
 &j&k\\\hline
 U_j&T+V+W+Z+H&\varnothing\\
 B_j&R+T+R_j&R_j\\
 U_k&T_j+W+Z+H&R+T+T_j+W+Z+H\\
 B_k&\varnothing&V+W
\end{array}
$$
Common parts need no correction. Over each difference the mean of $C$ is $p_l$ by (1). We check that inserting a route indicator multiplies its marked mass by the prescribed route share.

For $U_j$ use the displayed identity with $g=C$. On $V$, its $R_j+T_j$ mean is the required share; group $i$ is independent there with the same mark law on both components. On $W+Z$, its selection mean is fixed on each event and independent of $i$. For $B_j$ use independence on $R$ and the same $B_j$ shares on both parts of its split on $T$. For $U_k$ the difference is its $V$, independent of $i$ with fixed shares. For $B_k$ on $V+W$ the selection has fixed shares and is independent of $i$ on each component. In particular the possible coupling on $T_j$ leaves $i$ independent of the pair. This proves the row check.

\newpage

# 9. The local cone

Divide masses by $x_i x_k$. Write $t=t_i,z=z_i$; then $R,T,Z,H$ have masses $1,t,z,tz$. Order the slots with $r=r_0\ge s=s_0$. Write $u=u_0,v=v_0,c=C_0,d=C_1$. As usual use complements for the other selections. With $A=t(1+z)$,
$$
                    p_l=\frac{A r_l}{A r_l+z s_l}.
$$

Use bits $(u,v,c,d)$ allowed by §5 on each event. Let $L$ be zero except on $Z$, where it is one for the base and zero for the remainder. Form the following row of 22 entries, taking event symbols as indicators:
$$
\begin{gathered}
 R,T,Z,H,(R+T)u,(Z+H)u,Rv,Zv,\\
 (R+T)C_l,\ (T+Z+H)C_l,\ (1-C_l)(1-u_l),\\
 R C_l(1-v_l)\qquad(l=0,\text{ then }1),\\
 L,Lu,Lv,\\
 ((1+z)T-H)\,(1-c,1-d,c+d-1).
\end{gathered}
$$
The three factors in the last vector distinguish the three possible marks on $T,H$. Add the three negative coordinate units there to represent slack. The target is
$$
\begin{gathered}
 1,t,z,tz,(1+t)r,z(1+t)r,s,zs,\\
 (1+t)p_l,\ (A+z)p_l,\ (1+t)(1+z)(1-p_l)(1-r_l),\\
 p_l(1-s_l)\qquad(l=0,\text{ then }1),\\
 \frac{z}{1+t}(1,r,s),\quad 0,0,0 .
\end{gathered}
$$
Nonnegative combinations give precisely (1) and §7 after §6 handles $V,W$. In particular the final three inequalities read $(1+z)tP_i\ge tzQ_i$. Omit them if $j$ is a singleton.

\newpage

# 10. All positive parameters at once

There are 41 distinct rows. Membership is equivalent to nonnegative evaluation on every extreme ray of the dual cone: the primal is finitely generated, and we verify full rank. We enumerate **polynomial** representatives of the dual rays valid throughout $z>0$.

Rows are affine in $z$. Sorting the rows at 0 and 1 gives corresponding orders: those with the same initial 19 entries are either identical, slack rows, or differentiated only by the last mark coordinates with fixed event and a multiplier of fixed sign. Interpolate the initial basis inverse from the same two values and **verify the inverse identity over the polynomials**. This initializes the dual for the basis. Add the remaining 19 rows in the order in **paired.py**.

At each step evaluate the new constraint on the current rays. All nonzero coefficients of each evaluation have one sign. Keep nonnegative rays; for negative and positive rays $x,y$ with respective evaluations $a,b$ add
$$
                                bx-ay
$$
when the two span a two-dimensional face. Divide only by checked nonzero polynomials with nonnegative coefficients and exact quotients.

Indeed, a new ray on the cutting plane must come from an old face of dimension at most two, by intersecting the relative interior of its minimal old face with the plane. A pair qualifies exactly when no third ray has all the common tight constraints. The code counts rays in that intersection with bit sets, skipping pairs with fewer than 20 common tight constraints. Incidences are inherited by intersection, adding the new equality for each new ray. Final evaluations verify the recorded incidences again.

The calculation gives **2583** rays. With the last three coordinates omitted we need just the **347** rays zero there: by the negative slack units each dual vector is nonpositive there, so these rays generate that face.

\newpage

# 11. Certifying the target

Write
$$
   J_0=1+U+Y,\qquad r=(U+Y)/J_0,\qquad s=U/J_0.
$$
Thus $U=s/(1-r)>0$ and $Y=(r-s)/(1-r)\ge0$. On these two slots $D_i=Y$, as the larger share ratio is $(1-s)/(1-r)$. If the slots came from a reduction, this $Y$ is at most the original $D_i$. Put
$$
           P=A(U+Y)+zU,\qquad Q=A+z(1+Y).
$$
Multiply the target by $(1+t)J_0PQ>0$ and evaluate each polynomial ray. For 2404 rays all coefficients are nonnegative. A further 141 pass by the quadratic check from J §13. For multi-indices $a+b=2m$ subtract terms
$$
           \alpha X^a-\beta X^m+\gamma X^b,\qquad
                      4\alpha\gamma\ge\beta^2
$$
with positive integer weights and $X=(t,z,U,Y)$. Each subtraction is nonnegative on the domain by the arithmetic-geometric mean inequality. The final coefficients must all be nonnegative.

For the last 38 rays, check **both** alternatives independently:
$$
\begin{aligned}
 z\le t &: \quad z=t w/(1+w),\\
 Y\le t(1+t)&: \quad Y=t(1+t) w/(1+w).
\end{aligned}
$$
Clear powers of $1+w$, $w\ge0$. The same check succeeds, with 10 and 44 quadratic subtractions respectively. Include upper endpoints by continuity of the original polynomial evaluations.

Separately all 347 projected tests pass without either substitution, one after further multiplying by $1+t$. This proves §7 under (a), (b) or (c), and completes the theorem. $\square$

\newpage

# 12. Sharpness for this construction

For the 22-coordinate local cone, (a) is sharp as a condition just on $t,z$ for **all shares**. Condition (b) is sharp as a bound on $Y$ just in terms of $t$ for **all $z,U$**. Here we retain the domination requirement. Neither statement asserts necessity for common laws themselves.

Indeed, take this dual ray, in §9 order with $g=2+z$, $b=1+z$:
$$
\begin{gathered}
 (g,-b,g,g,-g,-g,0,0,3+2z,-g,-g,-5-3z,\\
                g,b,g,-g,0,0,0,0,0,-1).
\end{gathered}
$$
In the cleared evaluation of §11 at $U=0$, the terms of degree at least two in $Y$ sum to
$$
             t^2(1+t)(1+z)^2(t-z)Y^2 .
$$
For $z>t$, take $Y$ sufficiently large, then $U$ positive and small. The evaluation is negative.

Next take the dual ray
$$
\begin{gathered}
 (0,-1,0,-1,0,-1,0,0,b,0,0,-b,\\
            0,1,1,0,0,0,0,0,-1,-1).
\end{gathered}
$$
The coefficient of $z^3$, the highest power, is
$$
              t(1+t)\big[t(1+t)(U+Y)-UY\big].
$$
For fixed $Y>t(1+t)$ take $U$ sufficiently large, then $z$ sufficiently large. The code verifies both ray memberships and the displayed coefficients. Positive parameters here are realizable since $x_i=h/z$, $x_k=h/t$, and $x_j$ is free.

\newpage

# 13. Examples and checks

Take $(x_0,x_1,x_2)=(1,3,5)$. Only group 0 needs a share check. If it has two slots with slot-zero shares $2/3,1/5$, then $D_0=7/5$. Every $h\ge5$ works, even with unrestricted shares in groups 1 and 2. If instead $D_0\le 14/25$, the threshold is at most 2. Together with J this gives **every current**, with all groups allowed to vary.

Run **python3 -B coupling/paired.py** from the repository root. It uses Python 3.10+ and J's standard-library routines for the starting basis and quadratic test. No optimizer is needed to verify the theorem.

**audit_pair.py** reconstructs the target from rational functions, checks 661 monomial transformations and independently enumerates the dual in slack coordinates at $z=3$. It rejects 64 negative polynomials and checks a negative dual evaluation at $t=1,z=2,r=99/100,s=1/10000$.

**coupled_draw.py** recovers rational distributions on six networks, verifies every strict score winner by direct tree enumeration and checks all 888 marginal entries. Removing the §7 coupling while retaining the computed local laws produces discrepancies on all six in the recorded run. This control can depend on the chosen local solutions. The checks share data and some routines; they are not formal proofs.

**Context.** [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement; [Hu, FormalChem](https://doi.org/10.5281/zenodo.25106436), [detailed balance](https://github.com/FormalChem/FormalChem-Research/blob/1687d82cdfca41ea36f9e0ef6fcdf8a537ebd882/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L382-L388); [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3137) on two branching vertices. Unrestricted common laws on all-merge networks and unrestricted C remain open here.

\newpage

# 14. Testing particular data

There is a stronger sufficient test for individual networks. In a group not covered by §2, one may test §9 directly for **every pair** of distinct share ratios bracketing one strictly. Use $\alpha<1<\beta$ for these ratios $s_l/r_l$. The unique corresponding two-slot shares are
$$
                  r=\frac{\beta-1}{\beta-\alpha},\qquad
                  s=\alpha r.
$$
Indeed $\alpha r+\beta(1-r)=1$. In §4 choose endpoint supports with linearly independent columns, dropping proportional ones by the same dependence step. A singleton has ratio one; otherwise one ratio is smaller than one and the other larger. Thus this list suffices, without any assumption of generic shares or a bound on the number of slots.

For each pair evaluate the 2583 dual rays at the given $z$ against the unscaled §9 target. If all results are nonnegative, every required endpoint has a law with both §7 properties, which is all the argument uses. Different groups can use different tests.

For instance at $(1,3,5)$ with $h=3$, use the group 0 shares $2/3,1/5$ of §13, with two slots. Neither the order nor share bound applies there and $h>2\min_i x_i$. All its ray evaluations pass. Groups 1 and 2 satisfy (a). Hence the common law exists at this current even if both groups vary arbitrarily.

Use **criterion.py** with the dual option for exact rational entrance flows. An undecided result gives no obstruction to existence. The test, like the closed bounds, is specific to this graph class.

Equal contributions. See the guide for reproduction and licenses.
