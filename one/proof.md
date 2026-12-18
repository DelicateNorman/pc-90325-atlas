# One test at cycle rank five

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. The reduction

For a finite strong loopless directed network let $m$ count arcs and $n$ vertices. Count reverse arcs and labelled parallel channels separately. Write **C** for the [fixed-drive conjecture](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325), and **E** for its strengthening using exposed families (§3).

**Theorem 1.** E holds on Wagner orientation **554**. Consequently C on all networks of cycle rank $\beta=m-n+1\le5$ is equivalent to C on the single orientation **557**. Our [numbers](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/rank5/index.txt) use the following arcs, tail first:

~~~text
554  01 02 15 24 26 30 37 41 53 65 74 76
557  01 02 15 24 30 41 47 53 56 62 73 76
~~~

<!-- orientations -->

Crossings in the drawings are not vertices.

Indeed our [two-test result S](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/switch/proof.pdf), §1, gives the reduction to this pair. We use S with its earlier inputs and computations. Of its four possible subdivision types for an actual failure at these ranks, only **321, 323 and 557** remain. Suppression preserves failure of E in that reduction; 321 and 323 lead to 557 by incoming splits, which change the graph. We do not decide 557.

\newpage

# 2. Which rates allow a common law?

Let $\pi$ be stationary for the given rates $W$. On 554 take the positive balanced flows $q_{ij}=\pi_iW_{ij}$. Set
$$
 (a,b,c,d,e)=(q_{01},q_{76},q_{26},q_{74},q_{24}).
$$
These are the five cycle weights. In the same order the simple cycles are
$$
         01530,\quad 37653,\quad 026530,\quad 153741,\quad 0241530 .
$$
Indeed every positive circulation is a sum of cycles by successive subtraction. Each listed arc lies on only its corresponding cycle, so the weights are uniquely determined and positive. Conversely every positive choice gives balanced flows on the full graph by addition. We may ignore an overall positive factor.

**Theorem 2.** On 554 a single mixing law working at these rates for **all** drives exists if and only if
$$
 d[ac-e(c+e)]\ \le\ a(c^2+ce+e^2)+e^2(c+e). \tag{1}
$$
When it exists one may use exposed families. In particular the decision is independent of $b$ in these flow coordinates. If $ac\le e(c+e)$ the condition always holds. Otherwise it gives an inclusive upper threshold on $d$.

**Example.** Choose $a=4$, $c=e=1$ and any $b>0$. The threshold is $d=7$. For $d>7$ no common law exists, even though Theorem 1 still supplies a law for each individual drive. With $b=1$, at $d=7,8$ respectively the separating coordinate $P_{44}/Z$ of §4 is $0,-1/702$.

\newpage

# 3. The two quantifiers

For rates $W_{ij}\exp(\lambda h_{ij})$, $W_{ij}>0$, let $x$ denote the log derivative of the stationary law at zero. A family chooses an in-tree at every root. Its matrix $M$ has the arc indicators of the trees as rows. A family is **unique** if its column totals determine it; it is **exposed** if one score on arcs makes each of its trees the strict maximizer at its root. Adding comparisons proves uniqueness.

C asks, for every $W,h$, whether
$$
             x\in\operatorname{conv}_M (I-\mathbf1\pi^\top)Mh
$$
over unique families. E uses exposed ones. A common law at $W$ must use the same coefficients for every $h$.

**Reduction on 554.** By the directed tree formula, take tree means with weights proportional to products of rates. Replacing rates by balanced flows at zero gives the same rootwise laws because each nonroot contributes one outgoing arc. Their partition sum $Z$ is then independent of the root. Subtract each tail's first drive from all drives there; the change at any given root is independent of the tree. Keep the columns $02,26,37,76$. Subtract row 0, then omit it, to compare modulo constants before centering.

Let $V_j$ be the reduced family matrices and $N/Z$ the reduced matrix of tree means. Thus for reduced drive $\delta$ we need $(N/Z)\delta$ in the convex hull of the $V_j\delta$. A common law is equivalent to $N/Z$ in the hull of the $V_j$, by testing coordinate drives. A mixture matching these drives reproduces all others by linearity. By [the full count](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/nine/proof.pdf), §§5–6, the 46 strict scores on 554 exhaust the unique families. This fact is used for necessity in Theorem 2.

\newpage

# 4. Controlling all but five directions

In row order put $U_j=(1,V_j)$, $T=(Z,N)$ and $L=\operatorname{span}\{U_j\}$. Enumeration gives 159 coefficient vectors of the degree-seven polynomial $T$ in the cycle weights. All are in $L$, of dimension 17. The cone in $L^*$ of forms nonnegative on all $U_j$ has 251 extreme directions $f_i$, indexed from zero in **554.json.xz**. Put $P_i=f_i(T)$. By duality, the common law exists exactly when every $P_i\ge0$.

The program checks nonnegative coefficients or weighted squares with nonnegative remainder for all but
$$
               44,\quad 101,\quad 102,\quad 131,\quad 236
$$
and one exceptional index 153. For this last index let $\Sigma=a+b+c+d+e$. Divide exactly to obtain
$$
 P_{153}/\Sigma=A b^2+B b+C,\qquad
 K=B^- -ac^2d\min(a,e),
$$
where $A,B,C$ do not involve $b$ and $B^-$ takes the negative part coefficient by coefficient, replacing $z$ by $\max(-z,0)$.

Both $A$ and $C$ have nonnegative coefficients. For $a\le e$ set $e=a+u$, and in the other case set $a=e+u$, $u\ge0$. On each side $B+K$ and $4AC-K^2$ have nonnegative coefficients. Hence $A b^2+C\ge |K|b\ge -Bb$ as required.

Among the five remaining indices, the verifier checks for 44:
$$
 \begin{aligned}
 R&=d[ac-e(c+e)]-a(c^2+ce+e^2)-e^2(c+e),\\
 P_{44}&=-(b+c)(b+d)e\Sigma R .
 \end{aligned}
$$

\newpage

# 5. Proof of the rate criterion

If $R>0$ then $P_{44}<0$, excluding a common law. To prove sufficiency it remains to check the five indices of §4 for $R\le0$. Use homogeneity throughout. Put $t=c/e$.

**First region.** If $ac<e(c+e)$, represent the five weights, up to scaling, by
$$
 (a,b,c,d,e)=\big(x(1+t),v(1+x),t^2(1+x),
                     y(1+x),t(1+x)\big).
$$
Indeed $ac/[e(c+e)]=x/(1+x)$; the free parameters $y,v$ set the other two weights. Include equality by continuity in the original five weights.

**Second region.** For $ac>e(c+e)$ put $x=ac/[e(c+e)]-1>0$. Scale so that
$$
 a=A_0=x(1+t)(1+x),\quad c=C_0=t^2x,\quad e=E_0=tx.
$$
Condition (1) becomes $d\le D_0=x(t^2+t+1)+(1+t)^2$. Thus use the weights
$$
     \big(A_0(1+y),v,C_0(1+y),D_0,E_0(1+y)\big),\quad y\ge0.
$$

**Calculation.** In both regions the program checks all five transformed polynomials in $t,x,y,v$. It uses 92 two-term estimates in total. As in S, §7, to eliminate $-h X^\alpha$ for a tuple $X$ of nonnegative variables, spend available positive coefficients $r,s$ at exponents $\beta,\gamma$ with $\beta+\gamma=2\alpha$ and $4rs\ge h^2$. Each removal is justified by AM-GM. All remaining coefficients are nonnegative. This proves Theorem 2.

\newpage

# 6. Four regions without a common law

Assume $R>0$, so $s=-P_{44}>0$. Use the second normalization of §5; now $d=D_0+y$, $y>0$. For the comparisons below either use these weights or rescale all five together.

| Region | Conditions | Active list | Form |
|:---|:---|:---|:---|
| I | $2b\le c$ | 44, 236 | 1 |
| II | $2b\ge c$, $b(a+e)\le cd$ | 44 | 2 |
| III | $cd/(a+e)\le b\le cd/e$ | 44, 102 | 3 |
| IV | $b\ge cd/e$ | 44, 101, 131 | 3 |

These cover, allowing overlap: after I and II, $b$ must exceed $cd/(a+e)$, so III or IV applies. For every row all five indices of §4 outside its active list have nonnegative coefficients after substitution.

**I.** Put $b=c/(2+v)$, $v\ge0$. Multiply the tuple by $2+v$ before expanding.

**II.** Use different local variables here. Normalize $e=1$, put $a=x$, $c=t$, $v=2b/c-1$, $y=2d-(1+v)(1+x)$. Both $v,y$ are nonnegative. Expand on the doubled tuple
$$
            (2x,(1+v)t,2t,(1+v)(1+x)+y,2).
$$

**III.** Write $l=cd/(a+e)$, $u=cd/e$. Put $b=(l+vu)/(1+v)$ for $v\ge0$, with $b=u$ already in IV. Since $l=t^2d/Z_0$, $u=td$, $Z_0=(1+t)(1+x)+t$, clear denominators by scaling by $Z_0(1+v)$.

**IV.** Use $b=td+v$, $v\ge0$.

\newpage

# 7. Three identities for a separator

By §3 a failure of E gives a linear form
$$
         z(h,H)=\lambda h-b_0^\top H\delta
$$
strictly positive on all $U_j$ and negative on $T$. Here $b_0$ is a seven-vector and the reduced drive $\delta$ has length four. As in S, §3, for each form number in §6 take a column $u(f)$ of 17 evaluations $f(U_j)$ and a symmetric integer matrix $D$. Set
$$
                 Q(f,g)=u(f)^\top D u(g).
$$
All three choices satisfy $Q(z,z)=0$ identically by expansion in $\lambda,b_0,\delta$. Use the choice in the table to prove strict positivity instead.

**Generators.** Use the cut lemma in [the minor note](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/minor/proof.pdf), §4. In the cone of §4 the part evaluating nonpositively on $T$ is generated by the rays with $P_i=-s_i<0$ and the crossings
$$
             C_{ij}=P_j f_i+s_i f_j
$$
for adjacent rays with $P_i<0$, $P_j\ge0$. Indeed a cut of a bounded base can introduce new vertices only on edges. A vertex evaluating to zero has a descending incident edge toward a negative vertex since the feasible directions are generated by edge directions.

Require $Q_{ik}=Q(f_i,f_k)>0$ for all pairs of active indices. If all remaining generator pairings are nonnegative, then every form evaluating strictly negatively has positive self-pairing: a negative generator must occur with positive coefficient. This will contradict the identity for $z|_L$.

\newpage

# 8. Rational shifts

For an ordered adjacent pair starting on the active list choose $r\ge0$ rational and put
$$
       F_{ij}=f_j+r f_i,\qquad p=P_j+rP_i .
$$
For $r>0$ check coefficientwise $p\ge0$ after the region substitution; for $r=0$ this holds at actual crossings. Require $Q(F_{ij},f_k)\ge0$ for every active $k$. Then
$$
               C_{ij}=p f_i+s_i F_{ij}
$$
settles every mixed pairing and every crossing pair with $Q(F_{ij},F_{km})\ge0$.

| Region | Edges | Positive shifts | Pairs | Extra |
|:---|---:|---:|---:|---:|
| I | 127 | 86 | 8128 | 24 |
| II | 93 | 85 | 4371 | 0 |
| III | 116 | 90 | 6786 | 19 |
| IV | 150 | 96 | 11325 | 0 |

We take unordered pairs of ordered edges with repetitions. In II, 51 shifts are nonintegral. The verifier clears denominators using positive integers.

**Remaining tests.** For a pair $(i,j),(k,m)$ of actual crossings put $u=P_j/s_i$, $v'=P_m/s_k$. Then $u,v'\ge0$ and we need
$$
             Q_{ik}uv'+Q_{im}u+Q_{jk}v'+Q_{jm}\ge0. \tag{2}
$$
In I we check $P_{236}\ge P_{44}$, and in III $P_{102}\ge P_{44}$. Hence in these regions $s_i,s_k\le s$ and
$$
                       u\ge P_j/s,\qquad v'\ge P_m/s.
$$
We use these bounds only for terms with the appropriate sign.

\newpage

# 9. The 24 pairs in I

**Endpoint 21.** We have $P_{21}\ge s$. Here is an explicit square used to prove it. In the scaled coordinates of I let $\Sigma$ be their sum and set
$$
      r=t^2 x+y,\quad
      h=t^3 x^3(1+t)(2+v)^4\Sigma.
$$
After subtracting $h t^2 r[(2+v)r-tx^2]^2$ from $P_{21}-s$ all coefficients are nonnegative. If $j=21$, then $u\ge1$. The two linear coefficients of (2) are at least one. The constant is at least $-1$ unless $m=21$, when it is at least $-2$ and $v'\ge1$ too. This suffices, exchanging the pair if necessary.

**Other endpoints.** In each case we can order the two edges so $j\in\{7,11,14\}$, $m\in\{45,46\}$ and (2) becomes
$$
                      4uv'+2u+v'-1\ge0.
$$
For four combinations $2P_j+P_m-s$ has nonnegative coefficients. For $(11,46)$ use seven more two-term estimates of §5. These suffice even without the product term.

**Last combination.** For $(11,45)$ put $K=A_0+D_0+E_0$. We verify $yP_{45}=sK$. Thus $y\le K$ implies $v'\ge1$. Otherwise use $y=K+z$, $z\ge0$. The polynomial
$$
                   4P_{11}P_{45}+s(2P_{11}+P_{45}-s)
$$
has nonnegative coefficients under this substitution. Use the last bounds of §8 on both ratios, then multiply by $s^2$, to see that this proves the desired inequality.

\newpage

# 10. The 19 pairs in III

All these pairs can be ordered with $(i,j)=(44,4)$. Here $Q_{ik}=2$, $Q_{jk}=0$, $Q_{jm}=-1$. Writing $w=Q_{44,m}$, (2) becomes
$$
                        u(2v'+w)\ge1 .
$$
The needed replacement is $v'\ge P_m/s$ since $u\ge0$. We have the **exact** value $u=P_4/s$. No estimate of $u$ is used, as $w$ can have either sign.

For efficiency a 98-term numerator $R_1$ and a seven-term denominator $R_2$ are supplied. Check their coefficients are positive and verify $R_2P_4=R_1s$ on III by direct multiplication. Since $t,x,y>0$ and a denominator term is independent of $v$, we have $R_2>0$ even at $v=0$. Now check coefficientwise
$$
                R_1(2P_m+ws)-R_2 s\ge0 .
$$
There are just 15 different tests because the other starting index no longer appears. This gives (2), including when the second crossing ends at a zero evaluation.

**Conclusion.** This completes §7 in all four regions. Outside them $R\le0$ gives a common law on exposed families by §§3–5. E holds on the whole positive orthant, proving Theorem 1.

The proof does not require that membership of the fixed-drive hull can generally be tested by quadratic identities, nor that one identity would work over the entire flow space.

\newpage

# 11. Reading (1) after edge replacements

The common-law test also works at **given expanded rates** after any finite sequence of directed subdivisions and labelled parallel duplications starting on 554. Undo the replacements in reverse order. For a subdivision keep the first rate; for parallel arcs sum their rates. Use the balanced flows of the resulting graph in (1).

Here are the details, following [the edge replacements in the minor note](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/minor/proof.pdf), §9. A common law is equivalent to matching the full tree inclusion matrix: equality modulo constants down each column is equality because the entry at the tail's root is zero.

**Subdivision.** Replace $i\to j$ with $i\to z\to j$ for a new vertex $z$. At old roots the second arc is forced; contraction gives a bijection with the old trees, with one common factor in all weights. At root $z$ take the tree at $i$ and add $i\to z$ without $z\to j$. This is a bijection because $i\to z$ is the only entrance. Thus matching all old tree marginals lifts to matching the new ones. Exposure lifts using the old score on the first arc and zero on the second. A unique family upstairs projects to a unique one at old roots: an alternative with the same totals would lift with the tree at $z$ kept fixed.

**Parallel arcs.** Choose a channel proportionally to its rate and use the same choice at every root. The weight expansion gives the required marginals, and exposure lifts by lowering the other channel scores. A unique family projects to a unique one: distribute the original channel counts over any alternative decomposition downstairs.

In both cases projection takes a common law upstairs to one downstairs. The existence direction uses exposed families on 554. This proves the extension in both directions without a restriction on the resulting cycle rank.

\newpage

# 12. Proof inputs and controls

**Required checks.** Use the previous ten checks in [the guide to S](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/switch/README.md), then from the same release root:

~~~text
python3 -B one/check1.py
~~~

These are parts of the proof. Use Python 3.10+ with lzma, standard library only. The new calculation verifies the integer identities, shifts and the exceptional inequalities. It encodes polynomial exponents in base 64; see **one/README.md**. The certificate requires no numerical optimization.

**Independent controls.** We used extreme slack vectors, 1,250 adjacency decisions by rank and eight Laplacian cofactors. We checked each quadratic on the 840 interpolation inputs described in S, §10. A separate polynomial library verifies the expansions with explicit exponent tuples. We also counted 1,474,560 families by full arc totals (1,671 distinct totals), tested the rate criterion by rational stationarity on 435 inputs including boundaries, checked inverse changes of variables and rejected 44 altered inputs. Some routines are shared. The proof is computer assisted, not formally verified.

**Sources.** See S, the [rank-five source notes](https://github.com/DelicateNorman/pc-90325-atlas/blob/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483/rank5/sources.md) and the [current FormalChem statement of open problems](https://github.com/FormalChem/FormalChem-Research/blob/4e2033774ece1542f07f35604a2df3e6b25a9db8/manuscripts/fancher-horowitz-tur-arxiv/main.tex#L845-L860). The new results concern 554, a reduction to 557 and an exact criterion at given rates, not a claim of priority for the general failure of common laws. We did not rebuild Lean.

Equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh); see the work log.
