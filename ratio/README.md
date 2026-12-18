# Three tests at cycle rank five · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Work log](log.md) · [Selected technical excerpts](trace.jsonl)

On orientation 535 we prove the fixed-drive claim using exposed families, even though a common law for all drives can fail on that graph. Thus Conjecture C through cycle rank five is equivalent to C on **548, 554 and 557** in the [census](../rank5/index.txt). We leave those three tests open. The four additional candidates for subdivision types are explained in §2.

## Reproduce the calculation

Use Python 3.10+ with lzma; no third-party modules. The first eight commands are from the [four-test stage](../minor/README.md). Run from the root of the release.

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
~~~

The last command runs the [new proof check](checkr.py). Its expected output is the first result in [check_output.txt](check_output.txt). The 276 scalar tests count 61 base tests with negative coefficients, 107 shifts, six ratio bounds (three per cell), 56 further ratio inequalities and 46 product tests.

## Certificate

Read [535.json.xz](535.json.xz) as compressed JSON with unbounded integers. Compressed SHA-256: `16cbf3ae16190ac93b499687ecbc1f3a0b73a2436fe145b82af63e8d5674416d`. All indices start at zero. The first array gives the dual rays in the pivot convention of the preceding stage. The second array gives cells, each with these five fields:

1. Active cycle IDs in the order of §2.
2. The base tests in ray order: ray ID and scalar proof for each ray outside I whose polynomial has a negative coefficient.
3. Positive shifts: two ray IDs, shift and scalar proof. Omitted shifts are zero.
4. Ratio bounds: two ray IDs, a bit (0 for 15 over 65, 1 for 65 over 15, using arc labels), and scalar proof for the first inequality of (1).
5. Pair table. Form the ordered edges by increasing first ID from 35, 52, 168 and increasing adjacent second ID. Enumerate unordered pairs of these edges with repetitions in lexicographic order, skipping nonnegative shifted pairings. Each row gives the two edges followed by either **r**, swap bit and scalar proof of the second inequality of (1); or **m**, two possibly reduced shifts and scalar proof for the product test.

Scalar proofs follow the [earlier format](../rank5/format.md). The program checks rays, ordered pair coverage, signs and exact inequalities, without relying on a numerical solver.

## Additional checks

From the release root, run:

~~~sh
python3 -B ratio/auditr.py
python3 -B ratio/identities.py
python3 -B ratio/controls.py
~~~

[Alternative calculation](auditr.py) uses different methods for extreme directions, adjacency, the tree coefficients and the pair tests; some routines are shared. [Interpolation](identities.py) proves the extra factorizations by exact evaluations on the full degree-eight simplex grid. [Negative controls](controls.py) check that 30 corrupted inputs fail for the intended reasons. See §8 for limitations. The [renderer](render.py) runs in this folder with Pandoc, pdfLaTeX and [layout.tex](../rank5/layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
