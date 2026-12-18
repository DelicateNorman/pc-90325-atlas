# Two tests at cycle rank five · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper and switching diagram](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Work log](log.md) · [Selected technical excerpts](trace.jsonl)

We prove the fixed-drive assertion with exposed families for **548**, using a choice between two quadratic identities. This also gives 317 and 331 by splitting. C through cycle rank five is equivalent to C on **554 and 557**. These tests remain open here. The four possible subdivision types are 321, 323, 554 and 557. Graph numbers refer to the [rank-five census](../rank5/index.txt).

## Proof computation

Use Python 3.10 or later with lzma, standard library only. From the root of the release run the nine prerequisites of [the preceding result](../ratio/README.md), followed by the [new calculation](checks.py):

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
~~~

Compare the last output to the first result in [check_output.txt](check_output.txt). In the new step, 215 is the sum of 85 and 130 ordered edges; the first 85 are checked with both forms. The 344 scalar tests in the ordinary bounds consist of 103 base, 160 shift and 81 product tests. The special cases in §§7–8 are separate checks. The 15,825 total pair tests include the special cases.

## Data

[548.json.xz](548.json.xz) is XZ-compressed JSON. SHA-256 of compressed file: `413bf6c6a55e951ce586b8e4d8640d834c8389982eed3f765f8686f2976c6c33`. All indices start at zero. Use exact integers. Six top-level entries:

1. Complete list of dual rays in the previous pivot convention. This order fixes the ray IDs.
2. Cell I: 16 score indices, matrix for A, base list, shift list, product table.
3. Cell II: same layout, matrix for B. We also use this matrix in cell I for the low range.
4. High range: five endpoint pairs (starting index 30 implicit) with lists of two-term estimates. Each gives the midpoint exponent vector, first endpoint exponent vector and two amounts to spend. The second endpoint is determined by symmetry. Use variable order t,x,y,v.
5. Quotient J: exponent vectors in t,x,y,d with their signed coefficients.
6. Low-range square proof using variable indices 0 through 3 for t,x,y,v. The monomials here are sorted lists of variable IDs with repetitions. The positive scaling and weighted squares have the [usual layout](../rank5/format.md), but need not be homogeneous after substitution.

Base and shift lists follow the [minor calculation](../minor/README.md). Order edges by increasing active index and then increasing second index. Take unordered pairs with repetitions in lexicographic order. In the product table include each pair for which the shifted pairing is negative and which is not one of the seven special cases. Rows give both edges, tag 1 or 5, two possibly reduced shifts and a scalar proof. The active lists, special pairs and conditional shift are fixed by the code. Cell I with B uses no product records.

## Additional checks

~~~sh
python3 -B switch/audits.py
python3 -B switch/controls.py
~~~

[Alternative calculation](audits.py) uses python-flint 0.9.0. It reconstructs directions, tests adjacency by rank, compares cofactors, checks the identities by interpolation and repeats the polynomial checks with a separate library, including the full low-range identity after clearing all denominators. It shares the input and some routines with the primary verifier. [Controls](controls.py) needs only the standard library. It tests the wrong choices in §9 and 34 altered inputs. The [renderer](render.py) runs from this folder with Pandoc, pdfLaTeX, TikZ and the [earlier layout](../rank5/layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
