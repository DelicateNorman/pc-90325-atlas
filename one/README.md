# One test at cycle rank five · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper with both orientations](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Log](log.md) · [Selected technical excerpts](trace.jsonl)

On **554** we prove the fixed-drive statement using exposed families at every positive rate assignment. We also determine exactly which rates allow a single law for all drives. The explicit test is (1) on p. 2; §11 extends it to sequences of edge replacements. Together with our preceding results this reduces the question through cycle rank five to **557** alone. We do not solve 557. The possible subdivision types are 321, 323, 557 in the [census](../rank5/index.txt).

## Verification

From the root of the release, run the ten prerequisites in the [previous guide](../switch/README.md) followed by the [new integer computation](check1.py). Python 3.10+ with lzma, standard library only:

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
~~~

The last output starts with region index (from 0), ordered edge count, positive shifts, exceptional pairs. See [reference output](check_output.txt). These are computer-assisted proofs. In particular, the common-law necessity uses the count in the nine-test stage.

## Format

[554.json.xz](554.json.xz) is XZ-compressed JSON, SHA-256 `0f27e9687aa66f19efb70f2ede1eb66a825e1f423c02d8fbaa5c1694bb3d776a`. Use exact integers and zero-based indices. The seven fields are:

1. The 251 extreme directions in the pivot convention of the earlier stages. Their order sets the indices in the paper.
2. Scalar checks [index, proof] for the 62 directions needing ordinary squares in §4. These follow the [earlier format](../rank5/format.md). Ray 153 has its own discriminant test in code.
3. Two lists in the region order of §5, one entry per index in the order 44, 101, 102, 131, 236. Each entry is a list of two-term estimates in the [switch format](../switch/README.md). Coordinates are t,x,y,v.
4. Three quadratic forms in order of first use: a list of 17 strict-score indices and a symmetric integer matrix.
5. Four lists of shifts in §6 order. Each entry gives the two ordered ray IDs and a positive numerator and denominator. Unspecified shifts are zero. Pair coverage is computed, not read.
6. Seven two-term estimates for the linear bound on (11,46) in §9.
7. The two polynomials in §10 as lists of [exponent vector, positive coefficient].

The earlier sparse multiplication routine uses base 64 for exponents. The five original variables have degree at most seven in each tree expression. The four-variable substitutions use individual degrees at most four per cycle coordinate. The product in §9 uses at most 14 cycle factors, and §10 adds at most ten per variable to a transformed degree-seven expression. All fit without carries. The two-term deductions check endpoint exponents separately.

## Additional controls

~~~sh
python3 -B one/audit1.py
python3 -B one/rates.py
python3 -B one/controls.py
~~~

[Alternative calculation](audit1.py) uses python-flint 0.9.0 for polynomials; all other checks here use the standard library. It recovers directions from slacks and adjacency by rank, checks cofactors, evaluates rank-one interpolation points and repeats the inequalities using explicit exponent tuples. [Rate checks](rates.py) use full arc totals and rational stationarity, including boundary cases and the inverse changes of variables. [Mutation tests](controls.py) reject 44 altered inputs. These programs share some infrastructure and are not a proof assistant. [Renderer](render.py) uses Pandoc, pdfLaTeX, TikZ and [the same layout](../rank5/layout.tex) from this folder.

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
