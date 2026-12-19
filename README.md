# Stationary Markov response through cycle rank five and at vertex cover three · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, 50% each: supervision and computing resources.

**Nested routes over a reversible core.** [13-page paper](fork/proof.pdf) · [Guide](fork/README.md) · [Checks](fork/check_output.txt). With three hubs, forced continuations to a different hub and reversible reduced connections, a common law exists at every such rate assignment exactly when no two disjoint mixed sets at one destination have a further mixed set strictly inside one of them. See §2 for more hubs. The proof is analytic; run `python3 -B fork/star.py` for the exact rate threshold on the six-state example. This stronger requirement can fail even on a reversible reduced star where fixed-drive C holds.

**Complete common-law classification on strong orientations of K₃,ₙ.** [17-page paper](allmerge/proof.pdf) · [Guide](allmerge/README.md) · [Checks](allmerge/check_output.txt). At every positive rate assignment one law works for all drives precisely for the all-split, all-merge and aligned mixed classes. Run `python3 -B allmerge/verify_law.py` for the last case of the proof: all merges with arbitrary positive rates. Section 16 allows more general routes. The unrestricted fixed-drive conjecture remains open here. Earlier guides and papers record the status at their respective dates.

**Earlier high-current theorem.** [Fourteen-page paper](coupling/proof.pdf) · [Guide](coupling/README.md) · [Output](coupling/check_output.txt). On all-merge networks any fixed positive reverse flows and route shares admit a single law for all drives at each sufficiently high current. See §2 for the explicit bound. [Test rational flows](coupling/criterion.py) or run `python3 -B coupling/paired.py` to check the proof. The law can depend on the current. The new theorem above supersedes these restrictions.

**Vertex cover three is settled for each fixed drive.** [Ten-page paper](twins/proof.pdf) · [Guide](twins/README.md) · [Output](twins/check_output.txt). This includes arbitrary rates on every strong orientation of K₃,ₙ, and extends to blocks and subdivisions. Run `python3 -B twins/response.py` for the last three cases and use [classify.py](twins/classify.py) for the sufficient graph condition. The unrestricted conjecture remains open here.

**Earlier reduction to three tests.** [Ten-page paper](fields/proof.pdf) · [Updated criterion and verification](fields/README.md) · [Output](fields/check_output.txt). First variation at a hypothetical separating maximum proves 1234, 1255, 1256 and 1356. This stage left 1126, 1136 and 1366. Use `python3 -B fields/directions.py` for this stage and [classify.py](fields/classify.py) for that stage’s condition on input graphs.

**Earlier reduction to seven tests.** [16-page paper](threecover/proof.pdf) · [Guide](threecover/README.md) · [Output](threecover/check_output.txt). For arbitrary rates the fixed-drive result holds on all-merge networks of any size and on three more mixed classes. Sections 3–8 include blocks and directed paths through degree-two vertices. Run `python3 -B threecover/verify.py` for this step. For laws simultaneous in the drive see the separate results below.

**Cycle rank five.** [Fourteen-page proof](five/proof.pdf) · [Full reproduction instructions](five/README.md) · [Integer verifier](five/check5.py) · [Output](five/check_output.txt). The last Wagner test, **557**, is proved. At any size and arc cycle rank at most five, every fixed drive has a law over simultaneously exposed families. Theorem 2 also allows any number of blocks in the underlying simple graph, each with cycle rank at most five or at most six vertices of degree at least three within the block. This includes all six-state networks. The general problem remains open here.

**Three hubs, arbitrary size.** [Paper](hubs/proof.pdf) · [Guide](hubs/README.md) · [Output](hubs/check_output.txt). For strong orientations of the complete bipartite graph on three hubs and n peripherals we prove a common law across drives when all peripherals split. Verify separately with `python3 -B hubs/hubs.py`.

**Mixed orientations.** [Eleven-page classification](aligned/proof.pdf) · [Guide](aligned/README.md) · [Output](aligned/check_output.txt). If both splits and merges occur, a common law exists at every rate assignment exactly when all splits start from and all merges return to the same hub. Theorem 2 gives the full rate test on a six-state obstruction. This resolves the mixed test of the three-hub paper; the all-merge test is settled above. Run `python3 -B aligned/verify.py` and `python3 -B aligned/six.py`.

The following papers are successive stages. Shorter lists of outstanding tests supersede longer ones; the last paper above completes the rank-five proof. The separate rate criteria for a law working across drives still apply.

## All merges with a circulating current

[20-page paper](current/proof.pdf) · [Guide](current/README.md) · [Output](current/check_output.txt). A common law exists when the larger of the two core flows on every pair is at most three times the smaller. It also exists at arbitrary core flows when at least two groups each have constant incoming proportions. The factor three is sharp for the local construction; §§17–19 allow arbitrary current and independent slot shares at any size when all three reverse flows coincide. Run `python3 -B current/verify.py`, `python3 -B current/orbit.py` and `python3 -B current/triangle.py` separately. General rates are handled above.

## Uniqueness at three branching vertices and reversible core rates

[Sixteen-page paper](branch/proof.pdf) · [Guide](branch/README.md) · [Integer check](branch/verify.py) · [Output](branch/check_output.txt). At any size, with at most three vertices having multiple successors, all uniquely constructable families are exposed. We count them for all-merge three-hub graphs. We also prove a common law at reversible core rates; see §§11–15 for the precise hypotheses on shared routes. Run `python3 -B branch/verify.py` separately. See the new paper above for unrestricted rates.

## Through six states

[Question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) · [16-page proof](proof.pdf) · [All 200 types](index.txt) · [Sources](sources.md) · [Research log](log.md)

**Partial solution to the general problem.** For arbitrary positive rates and each fixed perturbation on a strongly connected loopless network of at most six states, the centered log response comes from a single probability distribution over simultaneously exposed tree families. This proves the required uniqueness-based statement in that size range, including parallel channels. Any counterexample needs at least seven states. The general fixed-drive conjecture remains open here.

We cover all 100 previously unresolved types in [Titov's table](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/checks.txt). The [initial atlas](https://github.com/DelicateNorman/pc-90325-atlas/tree/1790d485899d052004c5a921214a30b934653130) dealt with 67 of them; this revision supplies the other 33. We also recertify 83 earlier types. The other 17 of the 200 are ruled out by minimality, without counting them as direct calculations.

## Supplement: arbitrary size at cycle rank five

[Further result](rank5/README.md) · [Ten-page paper](rank5/proof.pdf) · [All 558 types](rank5/index.txt). Any failure with cycle rank at most five must be a directed subdivision of one of 18 explicit types. This proves the fixed-drive assertion for planar graphs in that range. For the supplemental theorem run `python3 -B rank5/check.py` after the three commands below.

## Addendum: nine graphs suffice to test cycle rank five

[Six-page proof](nine/proof.pdf) · [Guide](nine/README.md) · [Nine graphs and family counts](nine/check_output.txt). The addendum covers four of the 18 types directly. Of the 14 remaining possible subdivision types, five reduce by incoming splits to other members of the list. On each of the final nine tests the exposed and uniquely constructable family sets coincide. Conjecture C through cycle rank five is therefore equivalent to C on these nine graphs. We do not settle all nine. Run `python3 -B nine/check9.py` after the four prerequisite checks.

## Six orientations of the Wagner graph suffice

[Seven-page paper with diagrams](wagner/proof.pdf) · [Guide](wagner/README.md) · [Remaining tests](wagner/check_output.txt). Of the preceding nine, 286, 488 and 534 are now proved. Splitting also gives 349. All six remaining tests have the same undirected graph. C through rank five is equivalent to C on these six. On the three new direct cases we exhibit positive rates where the law cannot be chosen independently of the drive. Run `python3 -B wagner/checkw.py` after the five earlier checks.

## Four-test stage and the three-square criterion

[Paper and diagrams](minor/proof.pdf) · [Guide](minor/README.md) · [Output](minor/check_output.txt). The separator argument proves 531 and 533, reducing the tests to 535, 548, 554 and 557 at this stage. We separately classify all 27 strong Wagner orientations for **one law at each set of rates working for all drives**. Exactly those with three directed squares have that universal property. See the guide for the extension under edge replacements. Run `python3 -B minor/checkm.py` and `python3 -B minor/common.py` after the six preceding checks.

## Three-test stage at cycle rank five

[Eight-page proof](ratio/proof.pdf) · [Guide](ratio/README.md) · [Output](ratio/check_output.txt). Using two arc flows to bound crossing pairs proves the fixed-drive statement on 535. This reduces the tests at rank five to 548, 554 and 557. Run `python3 -B ratio/checkr.py` after the eight earlier checks.

## Two-test stage at cycle rank five

[Ten-page paper and diagram](switch/proof.pdf) · [Guide](switch/README.md) · [Output](switch/check_output.txt). Switching between quadratic identities according to the flow proves the fixed-drive statement on 548, which also gives 317 and 331 by splitting. This reduces the tests to 554 and 557. Run `python3 -B switch/checks.py` after the nine earlier checks.

## One-test stage at cycle rank five

[Twelve-page paper and graphs](one/proof.pdf) · [Guide](one/README.md) · [Output](one/check_output.txt). On 554 the fixed-drive claim holds at all positive rates. Equation (1) also classifies exactly which rates allow one law for all drives. This stage reduced C through cycle rank five to **557** alone, now resolved in the [last paper](five/proof.pdf). Run `python3 -B one/check1.py` after the ten earlier checks, then `python3 -B five/check5.py`.

## Required computation

Use Python 3.10 or later, standard library with lzma, from the release root. Tested on Python 3.12.3. Run all three commands:

~~~sh
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
~~~

1. [Base proof](base/proof.pdf), [program](base/prove.py), [output](base/output.txt): our [earlier note](https://github.com/DelicateNorman/steady-response-hull/blob/b786eef184a90d185c74a68d498f55d5844aeb3a/proof.pdf) and the calculation it uses, included verbatim at its original pin. This is the prior five-state and cycle-rank-four input. The open range described there predates this paper.
2. [First stage](verify.py), [output](check_output.txt). This regenerates all 150 direct cases in the initial atlas and the 17 tail masks. The 33 question marks in [census.txt](census.txt) are deliberately the first-stage result.
3. [Second stage](extension.py), [output](extension_output.txt). The last line of this command must be “all 33 remaining IDs verified”. Two calculations cover 30 and 21 types with overlap 18. The [support argument](least.md) and [rank test](finish.md) complete the proof.

## First stage

- [Statement](result.md), [response reduction](response.md), [coverage](cover.md): [cases.py](cases.py) enumerates orientations, [trees.py](trees.py) generates trees and cycles, checks score winners and proves the cover.
- [Chart changes](charts.md), [witnesses](identity.md), [finite proof](examples.md): [charts.py](charts.py) expands every leaf and [identity.py](identity.py) checks integer identities.
- [Combined count](reduction.md), [additional checks](audit.md). The prior group is the M-only list [comparison.txt](comparison.txt) from Titov; both DM cases are counted under the tail test.

[cert.json.xz](cert.json.xz) is an XZ-compressed JSON array, SHA-256 `6712f57e416ca18b79af61ad11834d6b87f550618aa92d736ba41b118e357a76`. Each record is [ID, arc string, scores, charts, witnesses]. All indices start at zero. Each chart lists its cycle indices followed by an operation: [] for no change, ["b", i, j, [], []] for the two comparisons, ["r", B, []] for the multiplier on B. A witness is a list of [score index, weight] or [first index, second index, weight]. See §6 for ordering. All checks use arbitrary precision integers; weights reach 55 bits, so avoid floating-point JSON conversion.

## Second stage

- [Residuals](residual.md), [product allocation lemma](pairing.md), [pair tests](products.md). The grouped method proves inclusion after fixing a drive. It can handle monomials which the separate coefficient test does not resolve. [groups.py](groups.py) verifies the combinatorics and [quartic.py](quartic.py) the formal identities.
- [Matrix proof](matrix.md). On 21 types the centered mixture can even be independent of the drive. [cone.py](cone.py) regenerates the full list of dual rays for the supplied score set. [squarecheck.py](squarecheck.py) tests spans and nonnegative polynomials.
- [Formats and hashes](format.md) for [groups.json.xz](groups.json.xz) and [squares.json.xz](squares.json.xz). No search or external solver is required.

## Additional checks

~~~sh
python3 -B facets.py
python3 -B crosscheck.py
python3 -B tamper.py
python3 -B orbits.py
python3 -B second.py
python3 -B corrupt.py
~~~

- [facets.py](facets.py): test both sides of all interior facets, without recursive subtraction.
- [crosscheck.py](crosscheck.py) with [minors.py](minors.py): cofactor products instead of tree sums, successor maps instead of five-arc subsets, polarization instead of symbolic coefficient collection. Shares the input reader and graph list with the primary calculation.
- [tamper.py](tamper.py): reject sixteen corruptions including bad weights, ties, broken covers, an omitted multiplier and altered target order.
- [orbits.py](orbits.py): match all 137,340 labelled strongly connected orientations across 537 eligible skeletons against disjoint full permutation orbits.

- [second.py](second.py) and [corrupt.py](corrupt.py): 522 directed cofactors, 218,250 evaluations of the product identities, 57,078 checks on the integer simplex, and 14 further fault injections. See [test details](tests.md).

Optionally download the exact [checks.txt](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/checks.txt) from #3137 as plain text and run `python3 -B compare.py checks.txt`. [compare.py](compare.py) verifies its digest, all 200 IDs and groups, and all 100 additional cases against both earlier branching and layer conditions. The comparison and updated two-stage facet counts are in extension_output.txt; check_output.txt records the initial stage only. Use `python3 -IB render.py` with Pandoc, pdfLaTeX and [these packages](layout.tex) to rebuild the paper from its [sources in order](render.py).

[First-stage excerpts](trace.jsonl) · [Second-stage excerpts](extension_trace.jsonl). OpenAI Codex (gpt-6.3-astra xhigh); search tools and scope in the work log. Original text and data CC BY 4.0; code Apache-2.0.
