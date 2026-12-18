# Seven tests for fixed-drive response · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

[16-page paper](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Log](log.md) · [Technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

For any network with a vertex cover of size at most three we reduce fixed-drive Conjecture C to seven strong orientations on seven vertices. For each particular graph it suffices to check just the listed orientations occurring as directed subgraphs. Sections 3–8 extend the result to blocks and degree-two chains. We prove the all-merge case at all rates and three further mixed cases, including families of unbounded size. The test list is sufficient, not claimed minimal. The seven orientations and the unrestricted problem remain open here.

## Use the criterion

From the repository root give [recognize.py](recognize.py) one JSON object on standard input. Use integers 0 through n−1 for the vertices; arcs are ordered tail first. The input must be strongly connected and loopless. Neither rates nor perturbations are needed. Example: the representative of 1336.

~~~sh
python3 -B threecover/recognize.py <<'END'
{"n":7,"arcs":[[0,3],[0,4],[0,5],[1,3],[1,4],[1,6],[2,5],[3,2],[4,2],[5,1],[6,0],[6,2]]}
END
~~~

- **proved**: the criterion gives E and hence C for all positive rates and every fixed drive. This is the result for the example.
- **conditional**: proving C on the listed codes suffices. See §2 for the digits.
- **outside scope**: one or more blocks are not covered; any listed codes refer only to the covered blocks.

No output claims failure. This is an application of the theorem, not an official checker for the open problem.

## Verify the paper

Run `python3 -B threecover/verify.py` from the repository root with Python 3.10 or later, standard library only. The [program](verify.py) checks the new finite calculations of §§9–13. It needs [data.json](data.json), SHA-256 `9a187a7a4fa2bd598d4907df06d7749076f4873922f39bdfdf3a5caa40b04898`. Each canonical key gives the ordered masks, ordered cycle list, integer score table, optional index of a cycle to omit in the constant-term calculation and coefficient witnesses. Arcs are lexicographic, tail first; indices start at zero. Each witness has a sorted list of cycle indices with multiplicity, followed by weighted rows or weighted pairs of rows as in §12. There is no optimization in the checks.

Earlier proof inputs: [rank five](../five/README.md) including its prior dependencies, [three hubs](../hubs/README.md), [aligned orientations](../aligned/README.md) and [currents](../current/README.md), where only the one-exceptional-group theorem is needed. See those guides for their separate verification commands. The current note does not require the new equal-reverse-flows calculation. See §§4, 10, 12 and 16 for references.

Optional independent computations and controls:

~~~sh
python3 -B threecover/audit.py
python3 -B threecover/controls.py
python3 -B threecover/examples.py
~~~

[audit.py](audit.py) counts full totals, computes cofactors and checks identities by polarization (python-flint 0.9.0). [controls.py](controls.py) exercises damaged inputs and [examples.py](examples.py) checks the graph criterion, both standard library. These programs share data and some routines. [Render](render.py) from this directory with Pandoc, pdfLaTeX and [layout.tex](layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
