# Work log · 18 December 2026 · UTC

[Previous version](https://github.com/DelicateNorman/pc-90325-atlas/tree/0be2f885139c55dc8f2ac8eddf393f71a6092fbc) · [Thread](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168) · [47 timed technical excerpts](trace.jsonl). Selected and clipped records of technical inputs, outputs, unsuccessful trials, code and drafts. Invocation prefixes abbreviated. Not a full session transcript; exploratory LP tests are not proof dependencies.

**21:49–21:52.** Returned to the all-merge test. Compared all-arc multiplicity counts with strict scores and found 1,568 unique families. Checked boundary rates. An attempted independent assignment of the local choices failed even where the unrestricted numerical LP succeeded.

**21:52–22:03.** Tried several local coordinates, slot orderings, linear inequalities and conditioning on the three possible switching hubs. The exploratory misses in these more constrained programs were failures of sufficient conditions only. No general rate conclusion is based on them. The case where the aggregate currents balance pairwise permits a direct coupling.

**22:03–22:08.** Examined the conditional undirected tree law at a receiving hub. On deleting a leaf, attachment probabilities are in proportion to conductances. With two attachments, sorted incoming proportions give a monotone coupling. Rechecked the reachability and gluing hypotheses against FormalChem's detailed-balance and cut-vertex results and Titov's two-branch theorem.

**22:06–22:11.** Separately, the count problem led to removing forced exits and tracking the last labelled entrance at a nonhub root. Tested exchanges of labels across ordinary trees and comparisons. Opposite challenges would produce alternate families; one retained comparison per basin gave a finite census. Found integer scores with absolute values at most four. Standalone verification checked the complete inventory. Wrote a second enumeration and a lift to larger examples. Corrected two trial graphs that lacked a return path.

**22:11–22:14.** Checked all 643 lifts against direct tree maxima. Classifying three-hub preferences gave the formula, with an extra choice of precedence in one projected family per double target. Compared to five exact counts including the full nine-state case. Rejected 119 corruptions. Used rational probabilities to enumerate the reversible construction on four expanded cores including ties, private slots, a chord and an articulation.

**22:14–22:19.** Checked the two nonhub-tree maps, order extension for return labels, restoration of the hub optimum, double-target counting without multiplicity, both attachment cases and score consistency. Wrote the proofs, checked the rendered pages and compared the tables to the reference output.

OpenAI Codex (gpt-6.3-astra xhigh), Python, NumPy, SciPy, HiGHS, SymPy, GitHub CLI, Ruff, Pandoc, pdfLaTeX, TikZ and Poppler. Original text and data CC BY 4.0; code Apache-2.0.
