# One law for all drives on three hubs · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

[17-page proof](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Log](log.md) · [Selected technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

**All merges now allow arbitrary positive rates.** Together with the earlier results, this gives a complete classification on strongly oriented K₃,ₙ. Choose the three hubs. A split receives only from one hub; its index is that hub. A merge exits only to one hub; its index is that hub. At every assignment of positive rates, a single mixture of exposed families reproduces all rooted arc marginals if the orientation is all splits, all merges or mixed with all indices equal. In every other case there are rates where even unique families do not suffice for one common law.

The distribution can depend on the rates. For a fixed drive the [vertex cover result](../twins/README.md) applies on all these orientations. Unrestricted fixed-drive C remains open here. See §16 for direct connections, missing entrances and parallel channels.

## Verify the new theorem

From the repository root use Python 3.10+ with the standard library:

~~~sh
python3 -B allmerge/verify_law.py
~~~

The [verifier](verify_law.py) takes no solver output, score table or saved rays as input. [regions.py](regions.py) generates the local atoms and dual rays by polynomial operations, importing arithmetic from [paired.py](../coupling/paired.py) and [verify.py](../current/verify.py). The auxiliary proofs about tree choices and exposure use [J](../current/proof.pdf), §§3–8, and [K](../coupling/proof.pdf), §6. The new proof does not require their rate bounds. The classification also uses [the split theorem](../hubs/README.md) and [the mixed theorem](../aligned/README.md).

The two lists of ray counts give both signs (+ then −) in lexicographic order of permutations of the three marks 01, 10, 11. Each list ends with the total and the number of distinct tests. The six case lines give the range, width branch (0 small, 1 large), total and counts by method. Direct, square and shares refer to the first polynomial checks of §14. Domain uses the range condition. The other tags record the shift, ordered substitution, subdivisions and last separated polynomial of §§14–15. About one to two minutes on one CPU here.

## Independent checks and controls

~~~sh
python3 -B allmerge/audit_law.py
python3 -B allmerge/examples.py
~~~

[Audit](audit_law.py) uses SymPy and the [earlier symbolic and slack routines](../current/recheck.py). It compares alternate rational targets and local event tables, re-enumerates two specialized cones in slack coordinates, and rejects 58 negative examples. [Examples](examples.py) uses SciPy, SymPy and [the earlier score and tree functions](../current/draw.py). The optimizer proposes supports only. Actual laws, score comparisons and marginal checks use rational or integer arithmetic. Output gives reverse flows, current, group sizes, number of trees across roots, draws and marginals. The final controls remove T and H dependence respectively. Draw and control counts can depend on solver choices. A warning from SciPy about passing the thread option to HiGHS is harmless.

Tested with Python 3.12.3, SciPy 1.18.1 and SymPy 1.14.0. [Render](render.py) from this directory using Pandoc, pdfLaTeX and the [layout](layout.tex). Original text and data CC BY 4.0; code Apache-2.0. OpenAI Codex (gpt-6.3-astra xhigh).
