# Tree families with three branching vertices · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper, 16 pages](proof.pdf) · [Source](proof.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Selected technical records](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

1. For at most three vertices with multiple distinct successors, the unique and simultaneously exposed families coincide, for arbitrary size. This identifies the two hulls without asserting the required point always belongs to them.
2. In an all-merge strong orientation of the complete bipartite graph with three hubs, with m₀, m₁, m₂ peripherals exiting to each hub and n their sum, there are exactly 7(n+1)·2^(n−4)·m₀m₁m₂ unique families.
3. When the induced triangle of total hub rates satisfies detailed balance, one exposed law matches all rooted marginals. Sections 11–15 prove a larger class with arbitrary core size and two-source merges into vertices of degree two within the relevant block. The expanded network need not itself satisfy detailed balance. The unrestricted rate question from the [earlier paper](../hubs/proof.pdf) is still open here.

## Primary calculation

Run `python3 -B branch/verify.py` from the repository root. Python 3.10+ standard library, no prior proof computation. This [verifier](verify.py) checks all 40 classes in §7, counting complete arc totals and verifying strictness one root at a time. The new common-law theorem is proved analytically, independently of this calculation.

[scores.json](scores.json), SHA-256 `8203a178f0b29c20dfd85c06b2084b3bfa2e852a0a838580fc6d426027b7900e`. Each record contains the hub triple from §6 and a list of integer score vectors. Use the least triple over permutations. Number the new vertices from 3 in increasing order of target hub; sort arcs lexicographically, tail first. Score zero on the first arc of each tail, and use the listed values on all remaining arcs in order. No search or numerical optimization is needed.

## Additional checks

~~~sh
python3 -B branch/audit.py
python3 -B branch/controls.py
python3 -B branch/balance.py
~~~

[Alternative enumeration and score lift](audit.py) checks labelled graphs by full permutations preserving the hub set and count vectors by partial products. On six unreduced networks it constructs the score of §8 and compares all possible trees. [Further controls](controls.py) count five all-merge cases by integer array updates and test damaged input. These require NumPy 2.5.5 only for controls.py. [Rational probability checks](balance.py) compare with tree distributions on four expanded cores, listing hub count, state count, arc count, core tree count, number of positive assignments, total rooted trees and number of checked marginals. The first and third programs use only standard Python. Some routines and data are shared; this is not a formalization.

References in §§2 and 16, including FormalChem and Titov. [Render](render.py) from this directory with Pandoc, pdfLaTeX, TikZ and the [layout](layout.tex). OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
