# Work log · 18 December 2026 · UTC

[Previous release](https://github.com/DelicateNorman/pc-90325-atlas/tree/44e2dd8ae6c1e27b442a282761c0ec1a92ba3c4b) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168) · [36 timed technical excerpts](trace.jsonl). A selected and clipped record of technical inputs, trials, failures and checks, with abbreviated invocation prefixes. Not a full transcript. Exploratory calculations are not proof dependencies; use the [guide](README.md) and [final output](check_output.txt).

**21:29–21:32.** Rechecked the previous version and the two-copy reduction. Listed the possible choices in the aligned case by tracking both split defaults, the two selected slots, the preferred destination, merge choices and root paths. This gave 124 distinct rows. Sorting raw probabilities and splitting on one more comparison left negative tests in each region. Tried dual enumeration, then changed to ratios relative to the shared mean. In four regions every coefficient admitted a proposed mixture.

**21:32–21:36.** Reconstructed the integer weights, then turned the route descriptions into explicit scores. Replaced the initial search encoding by these scores, checking every rooted tree directly and comparing all polynomial coefficients after multiplying by the actual tree partition functions. Compared with a second computation in conditional coordinates. Rejected 496 transfers of weight. The two coordinate systems use different denominators; no empirical search determines a sign in the proof.

**21:36–21:39.** Separately explored the remaining all-merge question. No decision here. On A, checked inverse substitutions and derivatives of stationarity at 44 inputs, including exact ties. Confirmed a wrong mixture with unchanged total is rejected by the direct test.

**21:39–21:42.** On the smaller obstruction, a reused exploratory cycle routine stopped too early: it omitted the full six-cycle, producing only eight monomials. Discarded that result. With all four cycles there are 40 monomials and a failing coefficient. Factoring the one exceptional evaluation produced the rate threshold. Compared every family by full arc totals and matched all 13 singletons to strict scores. Confirmed bipartition exchange. In a separate Laplacian calculation removed a spurious zero coefficient reported for zero polynomials by the symbolic monomial iterator and corrected the hand-entered example threshold to 13/3. Recomputed signs on both sides and at equality. Rechecked the literature and the open question.

**21:42–21:45.** Wrote the proof, including lifting of zero-amount peripherals, exact cover, inheritance and full graph scope. Inspected the score and functional order, threshold and powers, both drawings and PDF layout.

OpenAI Codex (gpt-6.3-astra xhigh), Python, NumPy, SciPy, HiGHS, SymPy, python-flint, GitHub CLI, Ruff, Pandoc, pdfLaTeX, TikZ and Poppler. Original text and data CC BY 4.0; code Apache-2.0.
