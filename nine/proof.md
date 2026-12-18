# Nine graphs for fixed-drive Markov response

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Addendum to [PC-90325, solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168), 18 December 2026

## 1. The equivalence

Use finite loopless strongly connected directed networks with positive rates $W_e$ and arbitrary real drive $d_e$, varying the rates as $W_e\exp(\lambda d_e)$. Count arcs with multiplicity, including reverse arcs, in the cycle rank $\beta=m-n+1$.

A family chooses a spanning in-tree for each root, with row matrix $M$ of tree indicators. It is **unique** if its aggregate arc counts determine it among all families. It is **exposed** if one arc score makes its tree at each root the sole maximizer of the score sum there. Exposure implies uniqueness by adding the strict inequalities over changed roots.

Write **C** for the assertion in [PC-90325](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325). For every $W,d$, the stationary response $x=(\log\pi)'(0)$ is a convex mixture of $(I-\mathbf1\pi^\top)Md$ over unique families, with $\pi=\pi(0)$. The law may depend on both $W$ and $d$. Write **E** for the same assertion using exposed families.

**Theorem 1.** The following three statements are equivalent:

1. C holds for every network of cycle rank at most five.
2. E holds for every network of cycle rank at most five.
3. C holds on the **nine fixed graphs** of §5.

This is a reduction, not a decision on those nine graphs. Unconditionally, we reduce the list of possible subdivision types for an actual failure at these ranks from 18 to **14**. The further step to nine changes graphs; it need not preserve subdivision type.

\newpage

# 2. An incoming split

Replace a nonempty selection of arcs entering $v$ by the corresponding arcs entering a new vertex $a$, and insert $a\to v$ as its only exit. The graph stays strong, and both arc and vertex counts increase by one.

**Lemma.** Either property, C or E, on the new graph implies that same property on the old graph.

**Proof.** Keep the rate and drive of every old arc, following its new endpoint if redirected. Give the extra arc any positive rate and zero drive. For every old root, the extra arc is forced. The trees are in bijection: redirect and insert the forced exit, or contract it back. Indeed every old successor path is just expanded at the redirected steps and the new vertex itself leads into an old path.

For a given root the directed tree formula weights each in-tree by the product of its rates. The expectation of its drive sum is the log derivative of the tree partition function. Normalization of the stationary law subtracts a common constant. At old roots the added factor is constant in $\lambda$, so their response differences are exactly preserved. Thus one may restrict any successful new mixture to the old roots and then center using the **old** stationary law. This does not require equal stationary probabilities in the two networks.

For exposure, simply restrict the score vector to the old arcs: the extra score is common at each old root. For uniqueness, if the projected family had another decomposition with the same totals, lift those other trees at all old roots and keep the original tree at $a$. This preserves all arc counts including the forced copies of $a\to v$, contradicting uniqueness upstairs. This proves the lemma. $\square$

The direction matters. A law downstairs need not specify the extra marginal required at root $a$.

\newpage

# 3. A general reduction for E

**Theorem 2.** Fix any integer $b\ge 2$. To prove E through cycle rank $b$, it suffices to test the strong simple orientations of ranks $2$ through $b$ with every vertex of one of the following forms, in (in-degree, out-degree) notation:
$$
                       (2,1),\qquad (1,k),\quad k\ge 2.
$$
There are at most $2b-2$ vertices in any such test. No bound on the size of the original networks is needed.

**Proof.** If there is a failure, take the least failing rank. A directed cycle has forced trees and settles rank one. Parallel and opposite arcs are excluded by the reductions in [B, §§2 and 5](https://github.com/DelicateNorman/steady-response-hull/blob/b786eef184a90d185c74a68d498f55d5844aeb3a/proof.pdf): merging parallel channels, removing the common opposite flow on a spanning support, or contracting the opposite pair all lower the rank. The disconnected constant term for opposite flows is zero; the two-vertex opposite pair by itself is a cycle. These arguments lift exposed families.

Suppress vertices of type $(1,1)$ as in [R, §2](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/proof.pdf), preserving failure and rank. The reductions are local and use no rank-five bound except when invoking smaller ranks, available here by minimality. Any parallel or opposite arcs encountered would again contradict minimality.

At each remaining vertex with both degrees at least two, apply §2 to **all** incoming arcs. The old vertex now has in-degree one and the new one has out-degree one. For any vertex of type $(j,1)$ with $j>2$, split off $j-1$ incoming arcs, leaving type $(2,1)$ and creating type $(j-1,1)$. Iterating terminates and preserves a simple orientation and failure. The degree sum gives $3n\le 2m=2n+2\beta-2$. $\square$

We do not need a uniqueness-preserving suppression lemma for C. In the next steps we work with E and transfer back only on the nine tests.

\newpage

# 4. Four direct cases and five implications

Use the numbering of our [rank-five census](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/index.txt). R denotes the rank-five paper linked in §3, including its computations and the earlier results it uses. By R, §§2–4, any failure of E through rank five must reduce by suppression to a failure of E among its 18 outstanding types.

**Direct calculation.** For 302, 312, 313 and 332 we now verify E. The file **more.json.xz** includes the four new records in the grouped format of R. Its §§5–7 apply verbatim, including the joint test with alternative lists for each common exponent. We check six cells. Of 669 terms, 589 have linear and 21 quadratic certificates. The other 59 are covered in six groups. There are 567 nonempty subset entries before branching on coordinate signs, with 21 binary splits. These checks have integer coefficients and apply to all positive rates and real drives, without discretizing either.

Thus 14 types remain for an actual subdivision: the five old IDs below and the nine in §5. This includes any failure of C because it would fail E.

**Splits.** Move both incoming arcs of vertex 0 to a new vertex $a$ as in §2. The last column lists the new names of old vertices 0 through 6, in order.

| Old | Test | $a$ | Old images |
|---:|---:|---:|:---|
|317|548|3|0152746|
|321|557|3|0152746|
|323|557|1|5306472|
|331|548|2|6745031|
|349|488|2|5016734|

A failure of E on any left-hand graph forces a failure of E on its indicated test graph. The converse for an individual pair is unnecessary.

\newpage

# 5. The nine tests

Arcs are written tail first. These are nine individual graphs, with all positive rates and all real drives to be considered on each.

~~~text
286   01 02 03 12 26 36 40 45 51 53 64
488   01 02 12 14 25 30 46 47 56 57 63 73
531   01 02 14 15 24 26 30 35 47 56 67 73
533   01 02 14 15 24 26 30 47 53 56 67 73
534   01 02 14 15 24 26 30 47 53 65 67 73
535   01 02 14 15 24 26 30 47 53 65 73 76
548   01 02 14 15 26 30 42 47 53 65 67 73
554   01 02 15 24 26 30 37 41 53 65 74 76
557   01 02 15 24 30 41 47 53 56 62 73 76
~~~

| ID | Families | Distinct totals | Unique = exposed |
|---:|---:|---:|---:|
|286|75,600|720|35|
|488|4,718,592|2,208|40|
|531|983,040|1,316|40|
|533|2,752,512|1,860|40|
|534|1,966,080|1,765|43|
|535|6,291,456|2,341|40|
|548|3,225,600|1,987|40|
|554|1,474,560|1,671|46|
|557|2,764,800|2,074|43|

The last column counts individual families. The two sets coincide graph by graph; see §6. There is no need to solve the general question of whether uniqueness forces exposure.

**Proof of Theorem 1.** Clearly (2) implies (1) and (1) implies (3), since every test graph has rank five. Assume (3). By the family equality, E holds on each test. The five implications in §4 give E on the other five outstanding graphs, and the four direct certificates complete the list from R. This proves (2). $\square$

In particular, any failure of E through rank five would yield an actual failure of C on one of the nine graphs, though possibly at a different graph and different rates.

\newpage

# 6. Checking family equality

Delete the first outgoing arc at each tail from the **count coordinates** only, leaving $m-n=4$. Across an entire family a given tail contributes $n-1$ arcs, so its deleted count is determined. Let $v(T)$ be the four retained indicators of tree $T$. Start with one count at zero, process the roots once each and use the recurrence
$$
    C_{\rm next}(z)=\sum_{T\ \text{at this root}} C_{\rm old}(z-v(T)).
$$
The counts enumerate all families by aggregate vectors. The number of entries equal to one is the number of unique families.

For each supplied integer score of length four put zero on the deleted coordinates. Verify a unique winning tree at each root by complete enumeration. Check distinctness of the resulting matrices after retaining the four columns and subtracting root zero. Distinct reduced matrices imply distinct families. This yields as many exposed families as there are unique ones in each case. Since each is unique, this proves equality. No completeness hypothesis about score searches is needed.

## Reproduction

Run the checks of R and its inputs, then **python3 -B nine/check9.py** from the release root. This last step checks the new certificates, the partition of the 18 IDs, all five arc maps and the counts on the nine tests. These are parts of the proof.

As a separate control, **nine/audit9.py** enumerates successor maps, sums full arc counts in two batches of roots and compares the actual sets of totals. It verifies each old-root tree bijection. It also recalculates the four certificates' coefficients by Laplacian cofactors and evaluates the identities as in R, §9. The controls share the graph census and data. See the guide for reproduction details.

The question, prior results, references and computational dependencies are as in [R's sources](https://github.com/DelicateNorman/pc-90325-atlas/blob/90a28979ec661f301a9291c567beee7d1a2fe60b/rank5/sources.md). Equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh); see the work log.
