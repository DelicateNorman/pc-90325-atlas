# Coupling tree families at high current · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, 50% each: supervision and computing resources.

[Fourteen-page paper](proof.pdf) · [Source](proof.md) · [Checks](check_output.txt) · [Work log](log.md) · [Timed technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

For all-merge networks on three hubs fix any positive reverse flows and route shares. At each sufficiently large net current one probability law on exposed families works for **all drives**. The law can change with current. Section 2 gives an explicit bound, §12 proves two sharp local conditions, and §14 gives an additional test for particular data. Unrestricted rates for the common-law question remain open here. For each drive separately the [vertex cover theorem](../twins/README.md) applies at every rate.

## Apply

From the repository root give [criterion.py](criterion.py) three nonempty lists of slots as JSON. Group i contains peripherals exiting to i. Indices run from 0 to 2 modulo three. Each slot gives its two **stationary entrance flows** from i+1 and i−1, respectively. Use positive integers or quoted fractions, a common scaling, and order the hubs so the current in direction i+1 to i is nonnegative. All three current differences must agree. For example:

~~~sh
python3 -B coupling/criterion.py --dual <<'END'
[[["8/3",1],["4/3",4]],[["27/5","1/20"],["3/5","19/20"]],[["36/5","3/20"],["4/5","57/20"]]]
END
~~~

This gives **proved** by local cones, order, order (current 3; reverse flows 1, 3, 5). Without the flag only the closed inequalities of §2 and the small-current criterion in [the previous paper J](../current/proof.pdf) are used, giving **undecided** here. With the flag replace the first group by `[["99/25","1/2000"],["1/25","9999/2000"]]` for an undecided example. Such an answer implies no counterexample. This is a sufficient condition, not a platform checker.

## Verify

Run **python3 -B coupling/paired.py** (Python 3.10+, standard library). This [verifier](paired.py) uses the basis initialization and integer quadratic subtractions from [J's verifier](../current/verify.py). See J §§3–8 for the underlying tree bijection, strict scores and marginal tables. At zero current see J §§1–3. The program prints the ray count after each cut, the two sharpness checks, the projected count and number needing one extra factor, the full-domain tally by number of quadratic subtractions, and the remaining ray count with the two substitution totals.

Optional, also from the repository root:

~~~sh
python3 -B coupling/audit_pair.py
python3 -B coupling/coupled_draw.py
~~~

[Alternative checks](audit_pair.py) use SymPy and [the earlier audit](../current/recheck.py) including [slack coordinates](../wagner/auditw.py). [Direct enumeration](coupled_draw.py) needs SciPy and SymPy and uses [J's tree and score routines](../current/draw.py). Each example prints the reverse flows, current, group sizes, total rooted trees, draws and marginal count. The numerical optimizer only proposes supports; all weights and marginal identities are checked as rationals. Draw counts can vary with solver version. A SciPy warning about passing the thread setting to HiGHS is harmless. Tested with SciPy 1.18.1, SymPy 1.14.0. [Render](render.py) in this directory with Pandoc, pdfLaTeX and the [layout](layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
