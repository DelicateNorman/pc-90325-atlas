# Fixed-drive Markov response through cycle rank five · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper, 14 pages](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Work log](log.md) · [Technical excerpts](trace.jsonl) · [Solution thread](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

The last test from [the previous paper](../one/proof.pdf) is now proved. For any number of states and **arc cycle rank at most five**, one distribution over simultaneously exposed tree families works for every root, given the rates and a single fixed drive. More generally, simplify the underlying undirected graph. In **each block** it suffices to have either cycle rank at most five or at most six vertices with at least three neighbors in that block. Directions and channel multiplicities are arbitrary subject to strong connectivity. This does not settle unrestricted C, or require one distribution to work for different drives.

## Reproduction

From the repository root, Python 3.10+ with lzma, standard library only. The first eleven commands are the [previous computations](../one/README.md) without changes. The last [program](check5.py) proves the remaining orientation 557 in the [census](../rank5/index.txt). Its counters are per chart, followed by totals.

~~~sh
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
python3 -B rank5/check.py
python3 -B nine/check9.py
python3 -B wagner/checkw.py
python3 -B minor/checkm.py
python3 -B minor/common.py
python3 -B ratio/checkr.py
python3 -B switch/checks.py
python3 -B one/check1.py
python3 -B five/check5.py
~~~

## Integer certificate

[557.json.xz](557.json.xz), SHA-256 `9e4d8c048f794e4a31b68ddcdf310a126b083d153fc6831309b0c0f4d858d7b4`, is XZ-compressed JSON. All indices start at zero. Its four fields are:

1. The 360 primitive dual rays in pivot coordinates (29 entries with nonpivot entries zero); the order defines the labels in the paper.
2. Indices of 17 independent lifts, in the score order for 557 in the [nine-test stage](../nine/README.md).
3. The 44 symmetric integer matrices on these evaluations.
4. Two tables, charts I then II. Each has a list of [ray index, square proof] in the [earlier format](../rank5/format.md), and a list of cells ordered by lexicographic permutation of local indices. Only in I, replace (0,4,2,3,1) by the two cells in §6 order.

Each cell stores [D, F, R]. D is the ordered active list of §7. F is empty, one matrix index, or five matrix indices multiplying the gaps in **natural index order**. R stores [numerator, denominator] for each shift, first by index in D and then by increasing neighboring ray. Of 7,006 entries, 6,066 are positive and 1,161 nonintegral. Adjacency and complete pair coverage are computed. For the 3,237 pairs needing the second test, expand the two refined combinations with integer polynomial arithmetic. Neither a floating-point solver nor a search is used to verify the tables.

The sparse exponent encoding uses base 64. Each cycle coordinate has degree at most two in each substituted variable. Tree products have seven factors; even a product of two tree polynomials and a linear entry has individual degrees at most 29, so there is no carry. The earlier square tests use sorted monomial lists.

## Additional checks

~~~sh
python3 -B five/audit5.py
python3 -B five/controls.py
python3 -B five/flows.py
~~~

[Alternative computation](audit5.py) uses python-flint 0.9.0 and prints cumulative counts. It checks full arc totals (2,764,800 families, 2,074 totals, 43 unique), coefficient matrices by cofactors, directions by slacks, adjacency by rank, identities by interpolation and polynomial signs by FLINT. [Mutation tests](controls.py) check corrupted witnesses and the failed constant choice in §10. [Flow tests](flows.py) check each substitution on exact examples, including limit cases separately, compute trees from vertex paths and check differentiated stationarity for all twelve arc drives. The latter two use only standard Python. These calculations share data and some routines with the main verification.

[Sources](../sources.md), [base reductions](../base/proof.pdf), [cut lemma](../minor/proof.pdf), [nine-test theorem](../nine/proof.pdf), [preceding reduction](../one/proof.pdf). [Renderer](render.py) uses Pandoc, pdfLaTeX, TikZ and the [census layout](../rank5/layout.tex) from this folder.

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
