# Directional certificates for Markov response · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

[Ten-page paper](proof.pdf) · [Source](proof.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

We prove fixed-drive response on 1234, 1255, 1256 and 1356. Thus **1126, 1136, 1366** remain for the class in [the previous paper](../threecover/proof.pdf). These are tests, not claimed counterexamples. The proof uses a first variation at a hypothetical separating maximum. It does not claim the law is independent of the drive.

## Apply or verify

- To apply the improved graph criterion use [classify.py](classify.py) with the same input format as [the earlier criterion](../threecover/README.md): `python3 -B fields/classify.py` from the repository root, passing one JSON object with n and arcs on standard input. It removes the four proved orientations from the earlier test list and preserves any out-of-scope warning. It is not a platform checker.
- To verify the finite part of the new theorem run `python3 -B fields/directions.py` from the repository root. The [program](directions.py) uses Python 3.10+ with the standard lzma module and the preceding [seven-state routines](../threecover/verify.py) and [score lists](../threecover/data.json). See the earlier guide for the other proof dependencies including [rank five](../five/README.md).

[fields.json.xz](fields.json.xz), SHA-256 `a4381c73419f2095def4b0403c4314e884ac9a3037781a6a15872f87099026be`. For each graph the file lists cycles (zero-based arc indices), extra pairs with their quadratic identities, then charts. Pairs are flattened mass first, with the root differences in row-major order. Products in §6 list two indices into the score list and their positive weight. A chart records six cycle indices, an empty list reserved for subdivisions, the polynomial direction, and the conic combinations for derivative coefficients. Each direction entry gives a component, a monomial as sorted cycle indices with multiplicity, and a signed integer. Each combination gives a monomial, denominator and pairs of generator index and positive numerator. Number generators from zero with the score list first, then the extra pairs. See §§7–8 for coverage and output conventions.

## Further checks

Run `python3 -B fields/controls.py` for [damaged inputs and classification](controls.py), and `python3 -B fields/cofactor.py` for the [alternative calculation](cofactor.py) using python-flint 0.9.0 and the previous [audit](../threecover/audit.py). Its output lists the graph, distinct chart facets, shared interior facets, polarization tests, and derivative coefficients. These checks share some data and routines. References in §§1, 3, 6 and 10. [Render](render.py) in this directory with Pandoc, pdfLaTeX and the [layout](layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
