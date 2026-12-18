# Markov response at cycle rank five

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper](proof.pdf) · [558 orientations](index.txt) · [Source notes](sources.md) · [Computation](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

**Theorem.** For [PC-90325](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325), any failure of the fixed-drive conjecture with cycle rank at most five must be a directed subdivision of one of 18 types on seven or eight vertices. All contain a subdivision of the undirected complete bipartite graph K₃,₃. The result therefore covers every planar network in that range, with arbitrarily many states. The 18 are exceptions to our coverage, not counterexamples. The earlier [six-state result](../proof.pdf) has no cycle-rank or planarity restriction.

## Verify the proof

From the repository root, with Python 3.10+ and lzma, standard library only:

~~~sh
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
python3 -B rank5/check.py
~~~

The first three are the earlier proof inputs. The fourth checks this supplement. It must print “PASS: 538 direct types, two tail exclusions, 18 unclassified”. [Data](five.json.xz): XZ-compressed JSON, SHA-256 `d949b136328146bd78aca6d4cdb0c6d9c2cf676b94132acc0e2d523918655588`. [Format](format.md). Use exact integers.

- [Claim](result.md) · [Suppression](shorten.md) · [Rank argument](core.md) · [Residual list and paths](list.md). The [main verifier](check.py) checks the undirected paths on the question marks as well as the positive cases.
- [Coordinates](coordinates.md) · [Graph enumeration](cases.py) · [Trees, score tests and pivot recursion](trees.py) · [Comparisons](charts.py).
- [Grouped inequalities](group.md) · [Sign and subset argument](joint.md) · [Ordinary identities](identity.py) · [Blocks](groups.py) · [Products](quartic.py).
- [Matrix method](dual.md) · [Cone enumeration](cone.py) · [Scalar tests](matrix.py).

## Additional controls

~~~sh
python3 -B rank5/audit.py
python3 -B rank5/orbits.py
python3 -B rank5/controls.py
~~~

[Audit](audit.py) and [cofactors](minors.py) recalculate the coefficients by a different method, sharing graph labels and certificate parsing with the primary checks. [Orbit test](orbits.py) compares the labelled degree counts and all cut tests with the census. [Negative controls](controls.py) include an exhaustive independent coverage check for the merged products in ID 248. See [details](replay.md). The optional [path search](obstruction.py) explains how the short path witnesses were found. Run the [renderer](render.py) in this directory with Pandoc, pdfLaTeX and [these packages](layout.tex) for the PDF.

OpenAI Codex (gpt-6.3-astra xhigh), further tools in the log. Original text and data CC BY 4.0, code Apache-2.0.
