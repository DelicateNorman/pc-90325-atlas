# Six orientations of one graph

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
[PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. Fixed-drive Markov response

Take a finite loopless strongly connected directed network, with $m$ arcs and $n$ states. Count parallel and reverse arcs separately in $\beta=m-n+1$. For positive rates $W_e\exp(\lambda d_e)$, let $\pi$ be the stationary law at zero and $x$ its componentwise log derivative there. The drive $d$ is an arbitrary real vector.

A family chooses one spanning tree directed into each root. Let $M$ have the corresponding arc indicators as rows. A family is **unique** if the vector sum of its rows determines all its choices. It is **exposed** if a single real arc score makes its tree the sole maximum at every root. Summing score comparisons shows exposure implies uniqueness.

[C](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) asks whether for every $W,d$ one has
$$
               x\in\operatorname{conv}_M (I-\mathbf1\pi^\top)Md
$$
using unique families. E requires exposed families instead.

**Theorem.** The following statements are equivalent.

1. C holds on all networks with $\beta\le 5$.
2. E holds on all networks with $\beta\le 5$.
3. C holds on all strong orientations of the Wagner graph.
4. C holds on just the six specified orientations of §7.

Here (4) means validity on every member of the list, without claiming this list minimal. No bound on network size occurs in (1) or (2). We do not settle (4). We prove E on three further test graphs even though, on each, a single law for all drives is impossible at some rates.

\newpage

# 2. Why this graph appears

Use the IDs of our [rank-five paper R](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/proof.pdf) and [nine-test addendum N](https://github.com/DelicateNorman/pc-90325-atlas/blob/3970ea201880520f68224d337edded7789bcac49/nine/proof.pdf). We use both with their earlier inputs. By N, Theorem 1, statements (1) and (2) are equivalent to C on the following list:
$$
      286,\ 488,\ 531,\ 533,\ 534,\ 535,\ 548,\ 554,\ 557.
$$
The calculation in §§3–4 proves E for **286, 488, 534**. Each remaining graph is an orientation of the cycle
$$
                    0,2,6,5,1,4,7,3,0
$$
with all four pairs of opposite vertices joined. This is the Wagner graph, of rank $12-8+1=5$. Hence (1) implies (3), (3) implies (4), and the three new results with (4) give (1) and (2).

## An unconditional restriction on failures

A failure of E at these ranks, in particular any failure of C, must by R and N be a directed subdivision of one of 14 possible types. The three direct results remove those three types. Also, 349 cannot fail: a failure would persist under splitting its vertex 0 into a merge followed by a branch, giving 488 (N, §§2 and 4).

Thus there are **ten** remaining possible subdivision types: the six in §7 and 317, 321, 323, 331. Splitting their vertex 0 gives, respectively, 548, 557, 557, 548. The new arcs in these four splits are $30,30,15,26$, all rim edges of the displayed cycle. The underlying core must therefore be the Wagner graph or that graph with one rim edge contracted. In the latter case the orientation is restricted too. For example, 488 contains a subdivision of $K_{3,3}$ by R but is excluded here. It has a triangle; the Wagner graph has none.

\newpage

# 3. Adding auxiliary matrices

As in R, §5, subtract each tail's first outgoing drive from all drives there. Every tree at a fixed root loses the same amount, on both sides. Keep the other four arc columns. Subtract the row for root 0 and omit that row, which implements equality modulo constants before centering. Write $V_i$ for the resulting exposed matrices and $N_0/Z$ for the similarly reduced matrix of tree inclusion probabilities, with $Z>0$ the common tree partition sum in balanced rates. Here $N_0$ denotes a numerator, not the addendum N.

For a fixed reduced drive $\delta\in\mathbb R^4$ we need
$$
              (N_0/Z)\delta\in\operatorname{conv}_i V_i\delta .
$$
The stronger matrix inclusion can fail. Instead, enlarge the cone on $(1,V_i)$ by auxiliary points $(h,H)$, $h>0$, that pass the following test.

**Lemma.** Put $D_i=b^\top(H-hV_i)\delta$. Suppose there is an identity
$$
                    \sum_{i,j} a_{ij}D_i D_j=0
$$
in the commuting entries of $b,\delta$, with nonnegative integers $a_{ij}$ not all zero. Then $(H/h)\delta\in\operatorname{conv}_i V_i\delta$ for each $\delta$.

**Proof.** A strictly separating $b$ at a violating drive would make all $D_i$ positive. This contradicts the identity. $\square$

The identity test is [Titov's quadratic criterion](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md). Here we apply it to new generators, not necessarily to coefficients of the tree polynomial. If $(Z,N_0)$ is in the enlarged cone, divide by $Z$ and absorb each auxiliary mass into its nonnegative coefficient. The resulting convex combination uses matrices $V_i$ and $H/h$. After applying $\delta$, replace each latter term by its mixture from the lemma. This proves the required inclusion simultaneously at all roots. Only this last step needs the drive.

\newpage

# 4. Certifying the enlarged cone

Replace the original rates by $q_e=\pi_{\rm tail(e)}W_e$. This does not change the tree law at any root: every nonroot tail contributes once. The balanced rates have uniform stationary law and hence equal partition sums at all roots. Express them as nonnegative combinations of simple directed cycles, with parameters $t$. The cells use the cycle sets in **lifts.json.xz**, checked by the pivot recursion of R, §5. The two cells for 488 need not use the same cone.

In each cell expand $(Z,N_0)$ in cycle monomials by enumerating rooted trees. Check all coefficients are in the linear span of the generators. Enumerate the dual rays on that span as in R, §8, now including the auxiliary generators. This is valid because their positive mass preserves a strictly positive functional; the generators span the chosen space. For each dual ray $f$ check the scalar polynomial $P=f(Z,N_0)$ coefficientwise, or verify
$$
              sP=\sum_j c_j t^{k_j}Q_j(t)^2+R_0(t)
$$
with positive integers $s,c_j$, nonnegative exponents, integer polynomials $Q_j$ and coefficientwise nonnegative $R_0$. Thus every dual inequality holds for nonnegative parameters, which by separation proves cone membership. No division is made at a disconnected support.

| ID | Cell | Extra masses | Rays | Square tests |
|---:|---:|:---|---:|---:|
|286|1|7|83|23|
|488|1|205, 205|528|128|
|488|2|none|520|96|
|534|1|36|107|33|

In total there are 686 coefficient vectors, 958 direct scalar inequalities and 280 square certificates. The four quadratic identities are verified by collecting like products of two separator and two drive coordinates. Arc scores are checked against all trees, including the strict inequalities needed for exposure. See §6 for the proof inputs and additional controls.

\newpage

# 5. Why a drive-dependent mixture matters

For **each** of the three new positive cases there are rates for which no law on unique families works simultaneously for all drives, even after centering. This illustrates the distinction already known from FormalChem's work (R, reference 2). We make no novelty claim for the general negative answer to the stronger question.

Here are the three checks. Arcs are tail first. The line below each graph gives rates in the displayed order.

~~~text
286  01 02 03 12 26 36 40 45 51 53 64
     1 20 19 2 22 25 40 7 1 6 47

488  01 02 12 14 25 30 46 47 56 57 63 73
     35 646 33 2 679 681 1 1 197 482 198 483

534  01 02 14 15 24 26 30 47 53 65 67 73
     7 40 1 6 1 39 47 2 25 19 20 22
~~~

By N, §6, for each of these graphs the exposed matrices in the score list account for every unique family. One common law would give $N_0/Z$ as a convex combination of these $V_i$: apply the same law to the four coordinate drives and take row differences. For each example the data supply an integer linear form $f$ nonnegative on all $(1,V_i)$ but strictly negative on $(1,N_0/Z)$. The respective exact values are
$$
       -1/154000,\qquad -526/28661802015,\qquad -1/154000.
$$

For instance, on 286 the form applied to a mass and a row-major matrix vector $z$, numbered from 0 with mass at 0, is
$$
                    z_0+z_1+z_2-z_3+z_7+z_8-z_9-z_{10}.
$$
It cannot witness failure for a single prescribed drive. The proof in §3 uses precisely the freedom to change the law.

\newpage

# 6. Verification and sources

Use the release rooted at **pc-90325-atlas**. The earlier proof inputs are R and N with their dependencies. Run, in order:

~~~text
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
python3 -B rank5/check.py
python3 -B nine/check9.py
python3 -B wagner/checkw.py
~~~

The last program checks this paper. The proof uses the checks themselves, not just their recorded outputs. Python 3.10 or later with lzma suffices. See **wagner/README.md** for the certificate format.

**Additional controls.** A second enumeration works in the space of vectors of evaluations on generators. It row-reduces the transposed generator matrix, then imposes nonnegative coordinates by combining adjacent extreme rays. It recovers the same 1,238 extreme directions. A separate evaluation of the four quadratic identities uses all pairs of basis vectors with repetitions in each variable block. Tree coefficients are also recalculated by 31 directed Laplacian cofactors. Solving differentiated balance with one response pinned reproduces the three gaps of §5 by rational elimination. The two checks share graph labels, data and some earlier routines. Neither is a proof assistant.

**Sources.** See [R's bibliography](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/sources.md) for the question of Fancher and Horowitz, the fixed-drive formulation from FormalChem, Titov's criterion and our previous reductions. We use the directed tree formula and the precise fixed-drive reading there. R and N are linked in §2. This paper introduces the auxiliary-generator calculation and applies it to the three test graphs; R's original matrix test alone could not settle them.

**Credits.** Equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh). The guide links the work log and technical excerpts.

\newpage

# 7. The remaining tests

Rim arcs in navy, opposite pairs in green. Crossings are not vertices. Use arbitrary positive rates and real drives on each graph.

<!-- graphs -->

The 432 strong orientations of the labelled graph fall into 27 classes under its 16 symmetries. All but the six shown are covered by the positive results. See **check_output.txt** for the arc lists and **controls.py** for a separate count.
