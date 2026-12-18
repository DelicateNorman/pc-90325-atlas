# A common law for mixed orientations

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. The classification

Orient $K_{3,n}$ strongly. Call the three vertices on the first side hubs. A peripheral is a split $S_i$ if its only entrance is from hub $i$, and a merge $M_i$ if its only exit leads to $i$. Call the orientation **mixed** when both kinds occur, and **aligned** when all labels have the same index.

At each root, give spanning in-trees probabilities proportional to products of positive arc rates. A family picks one in-tree per root. It is **unique** if its aggregate arc counts determine it, **exposed** if one score vector on arcs makes every choice strictly best at its root. Adding strict comparisons proves that exposure implies uniqueness.

**Theorem 1.** For every mixed strong orientation, the following are equivalent:

1. At every positive rate assignment a law over unique families reproduces all the tree arc marginals.
2. The same holds with exposed families.
3. The orientation is aligned.

There is no lower bound on $n$ beyond existence of the orientation. A single six-state obstruction suffices for **all** the negative cases. Theorem 2 decides that obstruction at specified rates.

The [previous paper H](https://github.com/DelicateNorman/pc-90325-atlas/blob/44e2dd8ae6c1e27b442a282761c0ec1a92ba3c4b/hubs/proof.pdf), §§10–13, gave ten negative tests for $n\ge4$ and left the aligned case undecided. Here we solve its seven-state test. For general $K_{3,n}$ only the all-merge question in H remains open here.

\newpage

# 2. Two small graphs

<!-- graphs -->

**Left: aligned graph A.** The two splits 3 and 4 are entered from 0. The two merges 5 and 6 return to 0. Arcs in certificate order:

~~~text
03 04 31 32 41 42 15 16 25 26 50 60
~~~

**Right: obstruction B.** Its peripherals 3, 4 and 5 have types $S_0,M_1,S_1$. The nine arcs in order are

~~~text
03 04 15 24 31 32 41 50 52
~~~

Digits are tail first. Only labelled points are vertices.

## What this says about the open problem

If $P$ is the matrix of tree arc marginals and $\pi$ the stationary law, the directed tree formula gives the stationary log response
$$
             x=(I-\mathbf1\pi^\top)P d
$$
for rates $W_e\exp(\lambda d_e)$ at zero. Matching this by the same law of families for all drives $d$ is equivalent to matching $P$: equality on coordinate drives determines each column up to a constant and its entry at the tail root is zero.

[Conjecture C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) permits the law to depend on $d$. Thus the positive statement proves C in the indicated class. A negative instance in this paper does **not** refute C.

\newpage

# 3. Why two copies suffice

We recall the aligned case of H, §§12–13, including the role of zero amounts. At positive balanced flows $q_{uv}=\pi_u W_{uv}$ the tree laws are unchanged, since each nonroot tail occurs once. The response modulo constants is uniquely determined by zero divergence of
$$
                       q_{uv}(x_u+d_{uv}) .
$$
This follows by differentiating stationarity; irreducibility gives uniqueness modulo constants.

Each peripheral $w$ supports two hub-to-hub paths. Write $r$ for its total flow. Keep its two path proportions fixed and, separately for each of the two types, keep the two total path flows fixed. The amounts $r$ can be mixed from allocations with at most two nonzero per type: any three active columns of proportions admit a dependence along which one may move both ways up to a first zero. At least one of each type remains.

**Affinity.** Write $\bar d_w$ for the flow-weighted mean of exit drives. At $w$,
$$
 x_w=\sum_{u\to w}(q_{uw}/r)(x_u+d_{uw})-\bar d_w .
$$
For a path $u\to w\to v$, assign its flow times $x_u+d_{uw}+d_{wv}-\bar d_w$ for a split, and its flow times $x_u+d_{uw}$ for a merge. Summing at the peripheral gives precisely the required entrance and exit currents. Thus the hub equations have a fixed balanced operator with affine right side. Pinning $x_0=0$ gives affine responses at hubs, then at peripherals by the display. At zero amount use the same fixed proportions in that display.

\newpage

# 4. Lifting the law

At an endpoint, delete zero peripherals. The remaining graph inherits a common exposed law from A as soon as it is proved there. Indeed give any extra copies in A fixed positive exit rates and send their entering rates to zero. At retained roots, limiting trees are trees of the smaller graph with free exits at the extras, by products. Take a subsequential limit of the laws in the finite simplex. Zero marginals rule out new entrances at retained roots; restricting scores preserves strict optima since old trees may be compared with identical free exits.

Restore each deleted $w$ by choosing an entrance $u\to w$ and an exit according to the proportions in §3. At each old root add the chosen exit. At $w$ use the tree at $u$ plus the chosen entrance. To expose this family minimize first the number of entrances to $w$, then favor the chosen entrance if one is necessary. Finally optimize the old score and favor the chosen exit. These priorities combine into a scalar score by finiteness. At root $w$ exactly one entrance suffices; with that fixed, removing it leaves a tree at its tail.

The difference from the sums at root $u$ is the entrance drive minus the exit drive. Averaging gives the formula at the end of §3, simultaneously for all drives. Iterate and mix over the endpoint allocations. By §2 the resulting law matches every arc marginal.

Thus it suffices to treat A with arbitrary positive rates.

\newpage

# 5. Two conditional probabilities per side

In A normalize each tail's outgoing rates to sum to one. Set
$$
 (t,P,Q,R,S)=(W_{03}, W_{31}, W_{41}, W_{15}, W_{25})
$$
after normalization. Relabel 3 and 4 to make $P>Q$ and 5 and 6 to make $R>S$. We treat ties in §6. Define
$$
 \begin{aligned}
 a&=tP+(1-t)Q,\qquad b=1-a,\\
 w_0&=aR+bS,\qquad U=\frac{aR}{w_0},\quad V=\frac{a(1-R)}{1-w_0}.
 \end{aligned}
$$
Starting from 0, $a$ is the probability of passing through 1. Conditional on then passing through 5 or 6, the probabilities of having come from 1 are $U,V$. Consequently
$$
 Q<a<P,\qquad V<a<U,\qquad a=w_0 U+(1-w_0)V .
$$
The common mean links the two sides.

**Coordinates.** Choose $x,y>0$ with $x/(x+y)=a$, put $h=x+y$ and write
$$
 p=\frac b{1-P},\quad q=\frac aQ,\quad
 r=\frac b{1-U},\quad s=\frac aV .
$$
All four exceed one. Their use rather than unscaled differences from the mean is what permits a coefficientwise mixture below.

\newpage

# 6. Polynomial rates on four regions

Let
$$
 D=x(q-1)p+y(p-1)q,\qquad E=x(s-1)r+y(r-1)s.
$$
Use these possibly unnormalized rates:
$$
 \begin{array}{c|rr}
 \text{tail}&\text{first exit}&\text{second exit}\\\hline
 0&x(q-1)p&y(p-1)q\\
 3&hp-y&y\\
 4&x&hq-x\\
 1&(s-1)(hr-y)&y(r-1)\\
 2&x(s-1)&(r-1)(hs-x)
 \end{array}
$$
The order is as in §2. Both single exits have rate one. The tail sums are $D,hp,hq,E,E$. Normalization gives §5: use $t=(a-Q)/(P-Q)$, $w_0=(a-V)/(U-V)$, $R=w_0 U/a$ and $S=w_0(1-U)/b$.

Use six variables $(x,y,z,u,v,w)$. For bit $i=0$ put $(p,r)=(1+u,1+u+v)$ and for $i=1$ interchange them. For bit $j=0$ put $(q,s)=(1+z,1+z+w)$ and for $j=1$ interchange those. Thus $z,u>0$, $v,w\ge0$. These four regions cover all the strict cases, including equality of the two upper or lower coordinates.

**Ties at the start.** For $P=Q$ or $R=S$, approximate by strict inputs in the original probabilities. The finite hull of all exposed matrices is closed and independent of rates. Root means are continuous on the positive domain, so these ties are included as well.

\newpage

# 7. The polynomial mixture on A

For each pair of bits, set $Z=pqrs h^2 D E>0$. The certificate **aligned.json.xz** gives 124 arc scores and the coefficients of 124 polynomials $B_\ell$ in the six variables. The score checks compare all trees, of counts $16,8,8,8,8,16,16$ in root order. Each score has a strict winner at every root; write $M^\ell$ for its matrix.

Every coefficient supplied is nonnegative. For each monomial its listed weights are positive integers divided by a common integer from 1 to 9, with unlisted entries zero. After clearing by 2,520, the verifier checks $\sum_\ell B_\ell=Z$. It then uses the actual root partition polynomials $Z_t$ from products of the rates of §6, and $N_{te}$ from the same products restricted to trees using arc $e$. It checks
$$
               Z N_{te}=Z_t\sum_\ell M^\ell_{te} B_\ell
$$
for every root and arc, 336 identities across the four regions. All comparisons are of integer coefficients after clearing denominators.

| Region $ij$ | Monomials of $Z$ | Positive weights |
|:--|--:|--:|
| 00 | 575 | 2,640 |
| 01 | 587 | 2,687 |
| 10 | 587 | 2,686 |
| 11 | 575 | 2,660 |

Thus $B_\ell/Z$ supply the common law. No claim that the scores exhaust all possible families is needed for this direction. Sections 3–4 now give the positive part of Theorem 1.

\newpage

# 8. The rate threshold on B

At rates $W$ let $q_{uv}=\pi_uW_{uv}$ be the balanced flows; any common scaling is immaterial. The four simple cycles of B, written starting at the smallest vertex, are
$$
 03150,\quad 04150,\quad 15241,\quad 0324150 .
$$
Their indicator vectors with weights
$$
              a=q_{31},\quad b=q_{04},\quad c=q_{52},\quad d=q_{32}
$$
sum to $q$: use flow conservation at each vertex, or successively remove cycles, noting the four indicated arcs each occur just once in the list. Here the variables are local to B.

**Theorem 2.** At the given rates on B, a common law exists over unique families if and only if
$$
             c[ab-d(a+d)]\le (a+d)(ab+d^2)+bd^2. \tag{1}
$$
When it exists it can use exposed families. In particular there is no restriction on $c$ if $ab\le d(a+d)$, and otherwise there is an inclusive upper threshold.

**Example.** Put $a=d=1$, $b=8$. The threshold is $13/3$. At $c=8$, the rates in §2 order can be taken as
$$
                  2,\ 8,\ 18,\ 9,\ 1,\ 1,\ 17,\ 10,\ 8 .
$$
The functional below, written on a matrix of marginals, is nonnegative on every unique family but takes value $-11/1530$ here:
$$
 \begin{aligned}
 F(P)={}&1-P_{1,04}+P_{2,04}-P_{2,52}\\
        &\quad+P_{0,52}-P_{4,32}+P_{0,32}.
 \end{aligned}
$$

\newpage

# 9. Proof of the threshold

The following small computation is in **six.py**. List the trees at each root (counts $2,8,5,1,7,4$). Form all 2,240 families and group by the full vector of nine arc totals. Among 108 groups, exactly 13 are singletons. These 13 are also the complete set obtained from scores on $04,32,52$ given by all signed permutations of $(1,2,4)$, zero elsewhere. The code checks strict optima. Of those families, eleven give $F=0$ and two give $F=1$.

Take the cone generated by the mass-one lifts $(1,M)$ of these families, flattening all entries in row order. At balanced rates the partition sum $L$ is root independent. Expand $T=(L,LP)$ using the cycle weights of §8. There are 40 monomials and each coefficient vector lies in the ten-dimensional span of the lifts.

In the dual of that span there are 23 extreme directions nonnegative on the lifts. We use the integer enumeration of [H, §9](https://github.com/DelicateNorman/pc-90325-atlas/blob/44e2dd8ae6c1e27b442a282761c0ec1a92ba3c4b/hubs/proof.pdf): start from the dual of a basis and intersect successively with the remaining halfspaces, generating crossings of opposite-sign pairs and retaining inclusion-maximal tight sets. This suffices since new extreme rays arise on two-faces and a non-extreme direction has fewer tight constraints than a ray of its smallest face.

Of the 23 evaluations on $T$, 22 have nonnegative coefficients. The remaining direction agrees up to positive scale with the homogenization of $F$, checked on the spanning lifts. Direct expansion gives
$$
 \begin{split}
 L F(P)= d(a+b+c+d)\big[&(a+d)(ab+d^2)+bd^2\\
                              &-c[ab-d(a+d)]\big].
 \end{split}
$$
All outside factors are positive. By cone duality and normalization to mass one, (1) is necessary and sufficient. $\square$

\newpage

# 10. Why a single obstruction suffices

In any strong mixed orientation some index occurs in both roles. Otherwise either the split index set or the merge index set is a singleton, since the two sets are disjoint subsets of three hubs. A sole split index without a matching merge would have no incoming arc. A sole merge index without a matching split would have no outgoing arc.

Take a matched pair. If the graph is not aligned, add a peripheral of a different index. Up to relabelling this gives $S_0,M_1,S_1$ as in B, or $S_0,M_1,M_0$. The latter is also B: with the listed types on vertices $3,4,5$ respectively, the images of vertices $0,\ldots,5$ of B are $3,5,4,2,1,0$. Swapping the two sides here is allowed.

**Inheritance.** More generally, suppose a finite strong network contains B as a directed subgraph. Give those arcs the bad rates in §8. From each outside vertex select one exit leading closer to the subgraph in directed distance, of rate one. Send every other arc rate to zero. At old roots the limiting tree law is exactly that on B with the fixed outside forest attached, since those tree products survive and have positive sum.

If there were common laws over unique families all along such a sequence, take a subsequential limit in the finite simplex. At old roots, zero marginals exclude every omitted arc. Restrict each positive-mass family to old roots and delete the forest. The result is unique on B: any competing decomposition with the same totals could be lifted by putting back the forest and keeping all trees at outside roots unchanged. This contradicts Theorem 2.

Hence a common law fails at some strictly positive rates. This proves Theorem 1. $\square$

\newpage

# 11. Verification and scope

Run these from the repository root with Python 3.10+ and lzma, standard library only:
~~~sh
python3 -B aligned/verify.py
python3 -B aligned/six.py
~~~
No earlier large computation is needed. Verification on A takes longer than on B. See the guide for the data format and secondary calculations.

**Independent checks.** A second expansion on A uses the conditional routes in §5 and explicit exponent tuples in FLINT. It checks 48,804 coefficient entries and rejects 496 changes preserving total mass. At 44 rational inputs we recover the original rates up to tail scaling and check the differentiated stationarity equations for all twelve drives. On B we recompute all 54 marginal numerators from Laplacian cofactors, check the rays in slack coordinates, and reproduce the functional values $1/650,0,-11/1530$ at $c=4,13/3,8$ in §8. The programs share some inputs and routines. These are computer-assisted proofs, not formalizations.

**Scope.** In $K_{3,n}$ the all-split case follows from H, Theorem 1. With all merges and $n=3$, each merge label occurs once and exchanging the sides gives all splits. Thus the results also decide the universal common-law question on every strong orientation of $K_{3,3}$. The all-merge case at general size remains undecided here; H reduces its universal exposed version to two merges of each index.

**Sources.** See H, §14, [Fancher and Horowitz](https://arxiv.org/abs/2607.12096v1), Eqs. (5)–(8) and supplement, and [FormalChem](https://doi.org/10.5281/zenodo.25106436), [manuscript](https://github.com/FormalChem/FormalChem-Research/blob/4e2033774ece1542f07f35604a2df3e6b25a9db8/manuscripts/fancher-horowitz-tur-arxiv/main.tex), for the question and distinction between the quantifiers. The contribution here is the mixed classification and rate test, not the previously known general failure of a law independent of the drive. Equal contributions.
