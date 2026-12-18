# Three hubs and one law for all drives · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper](proof.pdf) · [Source](proof.md) · [Output](check_output.txt) · [Work log](log.md) · [Technical excerpts](trace.jsonl) · [Solution](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

Take a strong orientation of the complete bipartite graph with three hubs and n peripherals. Each peripheral either splits from one hub to both others, or merges from two into the remaining hub. We prove a common law matching **all arc marginals across all roots** whenever every peripheral splits. The number of hubs is fixed; the number of branching vertices, cycle rank and total size can all grow without bound.

At n ≥ 4, a split from one hub and a merge into a **different** hub force failure of a common law at some rates, even over all uniquely constructable families. Thus among strong orientations with two distinct split types, having no merges is necessary and sufficient. This says nothing negative about a mixture chosen for just one drive. For all merges or both kinds with a single common index we give a reduction, not a decision, in §§12–13.

## Reproduce the finite parts

From the repository root, Python 3.10+, standard library:

~~~sh
python3 -B hubs/hubs.py
~~~

The [primary program](hubs.py) uses the existing [cone](../rank5/cone.py) and [assertion](../rank5/cases.py) routines. No earlier census or proof computation is needed. It generates the local hull in §5, checks 13 identities, proves §9 and checks each obstruction in §10. For the local cube it expands the odds substitution by binomial coefficients; this covers the full continuum, not a finite grid.

[examples.json](examples.json) has SHA-256 `6232ae24316780c5a1a6d7ef5b80593dc60b85e82e0a60577060676980cf85ef`. Rows contain a search label, arc string (tail first), positive integer rates in that order, integer functional from §11 (mass then root differences in row order), signed numerator, common tree mass and number of unique families. Zero-based indexing. The label is for cross-reference only; the canonical masks computed in code identify the class. The output lists those masks followed by label, number unique, number of distinct totals, numerator and mass.

## Additional checks

~~~sh
python3 -B hubs/audit.py
python3 -B hubs/controls.py
~~~

[Second calculation](audit.py) uses SymPy 1.14 and earlier slack code. It compares the local hull with strict route orders, verifies all 14 joint mode patterns on the nine-state graph, and independently checks the full arc totals and rational responses for all negative examples. [Controls](controls.py) use standard Python. They include direct rational tree probabilities in both zero-reserve and positive-correction cases and 50 rejected corruptions. Programs share inputs and some routines. This is computer-assisted mathematics, not a formalization.

See §14, the [source list](../sources.md) and [solution thread](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168) for references. [Render](render.py) from this directory with Pandoc, pdfLaTeX, TikZ and the [layout](layout.tex). OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
