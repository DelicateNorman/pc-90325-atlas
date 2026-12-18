# Six orientations of the Wagner graph · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Seven-page paper with diagrams](proof.pdf) · [Source](proof.md) · [Six arc lists and output](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

**Result.** The fixed-drive conjecture through cycle rank five is equivalent to the conjecture on six particular orientations of the Wagner graph: IDs 531, 533, 535, 548, 554, 557 of the [census](../rank5/index.txt). These tests remain open here. A failure at these ranks would be a directed subdivision of one of the six or of 317, 321, 323, 331. The new proof covers 286, 488, 534 and hence 349. On each of the three direct cases it also shows why requiring one common law for all drives would be too strong.

## Reproduce

Use Python 3.10+ with lzma, standard library only. The [nine tests](../nine/README.md) are the previous stage including the rank-five supplement, the six-state result and their dependencies. From the release root run:

~~~sh
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
python3 -B rank5/check.py
python3 -B nine/check9.py
python3 -B wagner/checkw.py
~~~

The [last check](checkw.py) must end with “PASS: three direct results, 349 by splitting, six Wagner tests”. The [data](lifts.json.xz) have SHA-256 `8adbfcc77f6674a279287e48944647b6c849d0c824f8786f7f86d2146ad2c57d`. The checks are proof inputs.

## Data

Decompress with XZ and read JSON. Use integers of arbitrary precision. Each record contains an ID, example rates in arc order, an integer linear form (mass first, then reduced matrix entries in row order), expected negative value as a numerator and denominator, and a list of cells. Scores are from [the earlier data](../nine/more.json.xz). The rate examples concern only the common-law question.

Each cell has four fields, in order:

1. Cycle indices as in the [rank-five format](../rank5/format.md).
2. Auxiliary generators with their quadratic certificates. Each is a pair: mass followed by row-major matrix entries in one vector, then a list of triples (two score indices and a positive weight).
3. Complete dual ray list in the pivot coordinates of [cone.py](../rank5/cone.py), padded with zeros. Form the cone with the original generators first, then the auxiliaries in order.
4. Square certificates (ray index, proof) in increasing order of index for precisely the inequalities with a negative coefficient, using the prior matrix format without further subdivision.

## Additional checks

Run `python3 -B wagner/auditw.py` for [slack enumeration, stationary equations and cofactor checks](auditw.py), then `python3 -B wagner/controls.py` for [orientation orbits and negative controls](controls.py). To render the paper, run [render.py](render.py) from this folder using Pandoc, pdfLaTeX, TikZ and the [earlier layout](../rank5/layout.tex); the renderer takes arcs from the recorded output.

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0, code Apache-2.0.
