# A forbidden pattern for one response law · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, 50% each: supervision and computing resources.

[Paper (13 pages)](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Work log](log.md) · [Selected technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

**Classification.** Choose three hubs. Nonhubs have one exit, routes from hubs lead to other hubs, and the reduced connections occur in both directions with reversible totals. Mark each nonhub by the set of first arcs passing through it. Call the set mixed if there are two sources. At every such rate assignment one common law reproduces all rooted arc marginals **if and only if** there is no pair of disjoint mixed sets at the same destination with one containing a strictly smaller mixed set. The answer is the same for unique and exposed families. See §2 for the extension to more hubs with restrictions within blocks.

Here reversibility is only on the core. The obstruction already occurs over a two-edge star. At some positive rates this blocks every common law, while the [fixed-drive assertion](../five/README.md) holds on the six-state example. Unrestricted fixed-drive C remains open.

## Reproduction

The classification in §§1–10 is analytic. It uses [Titov §2](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/proof.md) and extends [the single merge layer](../branch/proof.pdf). See also §13 on [Hu](https://doi.org/10.5281/zenodo.25106436) and [Fancher–Horowitz](https://arxiv.org/abs/2607.12096v1).

From the repository root, with Python 3.10+ and the standard library:

~~~sh
python3 -B fork/star.py
python3 -B fork/audit.py
python3 -B fork/layers.py
~~~

- [star.py](star.py) proves the additional necessary and sufficient rate test in §§11–12 by exact cone enumeration using [earlier arithmetic](../current/verify.py). For graph §9 pass ten positive rationals in the displayed arc order to `criterion`. A negative return value rules out a common law; zero or positive certifies existence. For instance `[40,7,1,1,22,17,6,1,1,1]` returns −1/38640.
- [audit.py](audit.py) re-enumerates trees by subsets, counts by dynamic programming and uses [slack coordinates](../wagner/auditw.py) for the full matrix. It tests raw rates including tail rescalings, an equality case and 31 corrupted targets. It shares graph data and some routines with the main calculation.
- [layers.py](layers.py) implements the two-primary construction on four stars, including Titov's binary allocation for the one-primary step. The bottom has two slots, with up to four added outer labels. Each order gives scores checked against all trees; all 486 marginal checks use rationals. Omitting the insertion lottery causes all four examples to fail. These are cross-checks, not a general algorithm for testing individual rate assignments on larger graphs.

Tested with Python 3.12.3. Render [proof.md](proof.md) with [render.py](render.py) from this directory, using Pandoc, pdfLaTeX, TikZ and [layout.tex](layout.tex). OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
