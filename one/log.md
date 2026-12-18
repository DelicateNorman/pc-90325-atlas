# Work log · 18 December 2026 · UTC

[Previous version](https://github.com/DelicateNorman/pc-90325-atlas/tree/06ba2bd5d0ad97b3bd1adcb289c8e96135a23483) · [Solution thread](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168) · [77 technical excerpts](trace.jsonl). A selected, clipped and redacted record of technical inputs, outputs, tests, failures and drafts, with call or return times. Local paths and invocation prefixes abbreviated. The exploratory searches are not proof dependencies and this is not a full transcript.

**20:17–20:20.** Compared ray signs on 554 and 557. On 554 all sampled failures of a common law involved 44. Factored its tree polynomial and derived an exact parametrization of its negative set and two regions for the complement. Separated the other four potentially negative directions according to b. Verified preliminary two-term estimates in the complement and searched for quadratic relations on evaluations.

**20:20–20:24.** In the first region the 24 residual pairs have few endpoints. Extracted a square in the top terms of the inequality for 21. The earlier cutoff b=c caused trouble on the pair (11,45), so changed it to c/2 and introduced the split at K. The ordinary square search failed on direction 153. Dividing by the total cycle weight exposes a quadratic in b.

**20:24–20:28.** Kept the correction term in the negative-part estimate for that quadratic, checked both orders of a and e, then split the middle region using b(a+e) versus cd. Found that 19 pairs in III share the endpoint 4, with 15 distinct tests after using the ray 44 bound. The intermediate region II admits rational shifts. Converted the linear-program solution to integers; the small negative floating residual disappeared on exact recomputation.

**20:28–20:33.** Packed the certificate. Computed the three identities again in the score coordinates, checked all four regions with integers and added a guard for the ratio denominator. Recovered the tree coefficients from cofactors. Tested pair signs and polynomial bounds with another implementation. Checked that the 46 exposed families exhaust the unique ones via full arc totals. Solved stationarity on 435 rational examples, including the threshold in §2. The verifier rejected 44 corruptions. Rechecked the solution form, related submissions and FormalChem open problems.

**20:34–20:37.** Wrote the proof, including the two quantifier orders and projection and lifting at specified rates. Checked region cover, denominator signs, boundary weights, table counts, figures and typeset layout. The theorem leaves 557 undecided.

OpenAI Codex (gpt-6.3-astra xhigh), Python, NumPy, SciPy, HiGHS, SymPy, python-flint, GitHub CLI, Ruff, Pandoc, pdfLaTeX, TikZ and Poppler. Reproduction, credits and licenses in the [guide](README.md).
