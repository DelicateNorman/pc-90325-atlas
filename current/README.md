# Tree mixtures with a circulating current · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[20-page paper](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Log](log.md) · [Selected technical records](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

For an all-merge orientation of K₃,ₙ, group peripherals by exit destination and add stationary flows along routes with the same ordered hub pair. We give a single law matching every rooted arc marginal under any one of the following conditions:

- The larger flow on each core pair is at most **three times** the smaller.
- In each of at least two groups, the ratio of the two entrance flows is constant across slots. The two groups need not have the same ratio. In particular, one group can be arbitrary with the other two singletons, with no restriction on core flows.
- After orienting the current, all three reverse core flows are equal. This permits arbitrary ratios, arbitrary group sizes and independent sets of slot shares. See §§17–19.

The factor three is sharp for the local conditions used for the first result (§15). It is not an impossibility threshold for the original problem: §16 gives exact certificates for all nonnegative currents on an additional nine-state family where even all three local tests can fail. The unrestricted all-merge problem and general Conjecture C remain open here.

## Reproduce the finite proof

From the repository root, Python 3.10 or later, standard library only:

~~~sh
python3 -B current/verify.py
python3 -B current/orbit.py
python3 -B current/triangle.py
~~~

[verify.py](verify.py) reconstructs the two local cones, enumerates the dual rays, eliminates the extra scalar in part 1 and proves nonnegativity with integer arithmetic. In the output each pair lists a number of quadratic subtractions and the number of tests using that many. The one-group calculation has 188 tests. The two intervals in §14 have 6,612 tests each. [orbit.py](orbit.py) is only for §16. It checks all scores and interpolates the cross products from eight values, with [orbits.json](orbits.json), SHA-256 `ca77b5daeff0d8c2a9d387f43d85630c85ce336959bac3bf7f84a8b9780d50cb`. Each of five lists contains pairs of a positive rational mass coefficient and an integer score vector; see §16 for the convention.

[triangle.py](triangle.py) and [triangle.json](triangle.json), SHA-256 `bcfec4c615a956a36dd2baf93f7b92927973947c884fe7d85c5d9831dbbfcb36` for the data, prove the equal reverse flow theorem above ratio three. Below and at three use the first result. The orbit file for §16 uses slot before source; **the triangle file uses source before slot** in each group. Rotations permute groups cyclically, including the corresponding roots and entrance columns. The two-slot check allows all three groups to vary at the same time.

## Optional checks

~~~sh
python3 -B current/recheck.py
python3 -B current/draw.py
python3 -B current/cross.py
python3 -B current/rotation.py
~~~

[recheck.py](recheck.py) uses [another ray calculation](../wagner/auditw.py) on the generated rows, compares the rational expressions symbolically, checks both interval substitutions by interpolation, verifies the two separating inequalities for the local test, and exercises negative controls. [draw.py](draw.py) checks all tree maxima and rational marginals directly for six networks. Rows report three reverse flows, current, group sizes, tree count, draws and marginal count. SciPy proposes supports; rational linear algebra checks them. An optimizer warning about passing the thread count to HiGHS is harmless. The support size may change with solver versions. [cross.py](cross.py) checks the §16 coefficients by direct enumeration with the common denominator of the core tree sum times both slot totals and tests score ties and mass transfers. [rotation.py](rotation.py) independently expands original tree sums by python-flint, compares 108 polynomial coordinates and nine masses, checks every rotated score and tests 100 transfers between different families. These routines share some inputs and functions. Tested with Python 3.12.3, SymPy 1.14.0, NumPy 2.5.5, SciPy 1.18.1, python-flint 0.9.0.

See §§2 and 20 for sources. [Render](render.py) in this directory with Pandoc, pdfLaTeX and the [layout](layout.tex). OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
