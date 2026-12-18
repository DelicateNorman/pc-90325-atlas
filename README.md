# Local cycle coordinates for Markov response · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) · [Nine-page proof](proof.pdf) · [Graph list](census.txt) · [Sources](sources.md) · [Run output](check_output.txt) · [Work log](log.md) · [Selected trajectory](trace.jsonl)

**Partial result.** We prove the fixed-drive assertion for 67 six-state types marked “?” in [Titov's census](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/checks.txt). Use smaller sets of cycle rays, compare two ray coordinates or change a common polynomial denominator before testing coefficients. Exact witnesses certify every rate assignment on the specified graphs, without a common-law assumption across drives. We independently supply witnesses for 83 previous types. The earlier structural reductions, used only for the combined count, leave 33 of 200 candidates for a least six-state obstruction to the exposed version.

## Check the proof

Use Python 3.10 or later with the standard library (tested on 3.12.3, with lzma). From this directory:

~~~sh
python3 -B verify.py
~~~

This is the required finite calculation. No network or optimization solver is used. It must finish with “all graph records, covers and integer identities verified”. [verify.py](verify.py) checks all 150 direct cases, all 17 tail masks and the generated census against the printed one. The tail masks use an earlier theorem about **minimality**; the direct cases do not depend on it.

- [Statement](result.md), [response reduction](response.md), [coverage](cover.md): [cases.py](cases.py) enumerates orientations, [trees.py](trees.py) generates trees and cycles, checks score winners and proves the cover.
- [Chart changes](charts.md), [witnesses](identity.md), [finite proof](examples.md): [charts.py](charts.py) expands every leaf and [identity.py](identity.py) checks integer identities.
- [Combined count](reduction.md), [additional checks](audit.md). The prior group is the M-only list [comparison.txt](comparison.txt) from Titov; both DM cases are counted under the tail test.

[cert.json.xz](cert.json.xz) is an XZ-compressed JSON array, SHA-256 `6712f57e416ca18b79af61ad11834d6b87f550618aa92d736ba41b118e357a76`. Each record is [ID, arc string, scores, charts, witnesses]. All indices start at zero. Each chart lists its cycle indices followed by an operation: [] for no change, ["b", i, j, [], []] for the two comparisons, ["r", B, []] for the multiplier on B. A witness is a list of [score index, weight] or [first index, second index, weight]. See §6 for ordering. All checks use arbitrary precision integers; weights reach 55 bits, so avoid floating-point JSON conversion.

## Supplementary checks

~~~sh
python3 -B facets.py
python3 -B crosscheck.py
python3 -B tamper.py
python3 -B orbits.py
~~~

- [facets.py](facets.py): test both sides of all interior facets, without recursive subtraction.
- [crosscheck.py](crosscheck.py) with [minors.py](minors.py): cofactor products instead of tree sums, successor maps instead of five-arc subsets, polarization instead of symbolic coefficient collection. Shares the input reader and graph list with the primary calculation.
- [tamper.py](tamper.py): reject sixteen corruptions including bad weights, ties, broken covers, an omitted multiplier and altered target order.
- [orbits.py](orbits.py): match all 137,340 labelled strongly connected orientations across 537 eligible skeletons against disjoint full permutation orbits.

Optionally download the exact [checks.txt](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/checks.txt) from #3137 as plain text and run `python3 -B compare.py checks.txt`. [compare.py](compare.py) verifies its digest, all 200 IDs and groups, and the 67 additional cases against both earlier branching and layer conditions. This is the last line of the supplied output. Use `python3 -IB render.py` with Pandoc, pdfLaTeX and [these packages](layout.tex) to rebuild the paper from its [sources in order](render.py).

OpenAI Codex (gpt-6.3-astra xhigh); search tools and scope in the work log. Original text and data CC BY 4.0; code Apache-2.0.
