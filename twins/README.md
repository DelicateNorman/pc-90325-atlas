# Markov response at vertex cover three · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers, equal contributions (50% each): supervision and computing resources.

[Ten-page paper](proof.pdf) · [Source](proof.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

For any fixed drive and any positive rates, a single distribution on strictly exposed tree families suffices at all roots on every strongly connected loopless network with a vertex cover of size at most three. This includes arbitrary size and all strong orientations of K₃,ₙ. See §9 for the more general block criterion. Unrestricted C remains open here. The distribution may depend on the drive.

## Reproduce

Run from the repository root with Python 3.10+:

~~~sh
python3 -B twins/response.py
python3 -B twins/controls.py
python3 -B twins/trees.py
~~~

The [main proof check](response.py) uses the standard library including lzma. It uses [scores](../threecover/data.json), [tree and identity routines](../threecover/verify.py) and the [mixture comparison](../fields/directions.py). Output: code, scores, input terms, added pairs, product weights, output terms, terms surviving the tie, mixture weights. Earlier proof dependencies: [four orientations](../fields/README.md), [eight orientations](../threecover/README.md) including the proof inputs listed there, and [rank five and minors](../five/README.md).

[twins.json.xz](twins.json.xz) SHA-256 `dd0bd3f5ce31dba94e5d4f0509c247d0f7fa6e7ad2e49d16195fdcb35be9fe21`. Each graph gives four lists. Monomials are exponent vectors in order u,v,b,a,c. Pairs are mass first, then the 6 by 5 matrix in row order. Indices start at zero.

1. Monomials and coefficients of the response pair.
2. Additional pairs and identities, with triples of two score indices and a positive integer weight.
3. Operator terms: differentiation index (−1 for the identity), multiplier monomial, signed coefficient.
4. Output monomial, positive denominator, then index and numerator pairs for the mixture. Use the scores first, then additional pairs.

[Controls](controls.py) require rejection of damaged data and check the graph criterion. [Direct products](trees.py) additionally needs python-flint (tested with 0.9.0) and the [polarization check](../threecover/audit.py). Output: code, number of terms in the actual tree mass, output terms and polarization points. [Render](render.py) from this directory with Pandoc, pdfLaTeX and the [layout](layout.tex).

## Apply

Give [classify.py](classify.py) a JSON object on standard input with n and arcs as in [the earlier guide](../threecover/README.md). Example:

~~~sh
python3 -B twins/classify.py <<'END'
{"n":7,"arcs":[[0,3],[0,4],[0,5],[1,3],[1,4],[2,5],[2,6],[3,2],[4,2],[5,1],[6,0],[6,1]]}
END
~~~

This gives **proved** for 1366. The only other status is **outside scope**, with a count of uncovered blocks. This sufficient criterion is not a platform checker.

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
