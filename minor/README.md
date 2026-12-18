# Four tests and the three-square criterion · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[11-page paper and diagrams](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Calculation record](log.md) · [Timed excerpts](trace.jsonl)

We prove the fixed-drive statement on 531 and 533 of the [census](../rank5/index.txt). C through cycle rank five is therefore equivalent to C on **535, 548, 554, 557**. The four tests are open here. In contrast, the property of admitting one law for all drives at every rate assignment is classified on all 27 classes of strong Wagner orientations: it holds exactly for the two classes with **three directed squares**. This criterion extends to arbitrary sequences of subdivisions and parallel duplications applied to the original orientation. See §9 for the two directions.

## Verification

Use standard Python 3.10+ with lzma. The first six steps are the [prior paper W](../wagner/README.md) and its dependencies. Run these commands from the root of the release:

~~~sh
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
python3 -B rank5/check.py
python3 -B nine/check9.py
python3 -B wagner/checkw.py
python3 -B minor/checkm.py
python3 -B minor/common.py
~~~

The last two commands check [the minor argument](checkm.py) and [the common-law classification](common.py), respectively. Compare to the first two sections of the output. These are part of the proof.

## Data format

Use zero-based indices. [proof.json.xz](proof.json.xz) decompresses to JSON; SHA-256 of the compressed file is `cd7a95cfd9861d36789cede010dac762b2ba55582aee061d5787124fb45b88fb`. Use exact integers. Each record contains:

1. Graph ID and complete list of extreme dual rays in the earlier pivot convention (padded with zeros). Order fixes all subsequent ray references.
2. The list I of possibly negative indices. Enumerate the directed adjacent pairs in this list's order, with second index increasing, including both directions for adjacent members of I.
3. The base table: ray index and scalar proof for each ray outside I with a negative coefficient, in index order.
4. A shift table (two indices, positive shift, scalar proof), with omitted shifts zero.
5. An ordered list of cross tests when the value g of §5 is positive, enumerating unordered edge pairs with repetition. Each entry gives the two directed pairs, tag, optional envelope (only tag 6), and scalar proof. The envelope is a list of monomials and signed coefficients.

Monomials are sorted lists of cycle indices, with repetitions. Scalar proofs use the [prior format](../rank5/format.md); an empty proof means coefficientwise nonnegative. The labels 1, 5 and 6 denote the three bounds of §6. Scores are reused from the previous releases.

[rates.json](rates.json) supplies the 25 counterexamples to the common-law strengthening. Each row gives ID, positive rates in lexicographic arc order, linear form (mass first, then retained columns after subtraction, in row-major order), and the negative evaluation as numerator and denominator. SHA-256: `e23d65593981887572e8648b325c204d1fec2fbe6e58db521ef4569c10f382d9`.

## Controls

Run [auditm.py](auditm.py), [damage.py](damage.py), [squarecount.py](squarecount.py) with `python3 -B minor/<file>`. These check adjacency by exact rank, reconstruct coefficients and expressions independently, test 45 corrupted inputs and check square counts by closed walks. The [renderer](render.py) runs from this folder with Pandoc, pdfLaTeX, TikZ and the [prior layout](../rank5/layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
