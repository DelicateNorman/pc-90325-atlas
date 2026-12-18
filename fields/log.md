# Work log · 18 December 2026 · UTC

[Preceding paper](https://github.com/DelicateNorman/pc-90325-atlas/tree/9cf10230f6d4564da01075374f045a106ff68547/threecover) · [Thread](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168) · [41 timed technical excerpts](trace.jsonl). Selected inputs, search outputs, failures and drafts; local paths removed and invocations abbreviated. Not a full transcript. The exploratory code, approximations and failed searches in the excerpts are not premises of the proof.

**23:32–23:35.** Revisited the seven tests and the first-variation equations for a separating maximum. Tried linear fields. Combining a quadratic direction with extra pairs certified by the fixed-drive quadratic tests gave a first exact region for 1255. Recovered integer mixtures by nullspaces. Normalizing individual right sides before support search helped numerical scaling. An early assumption about covering by symmetric regions was too strong: cycles with opposite signs in a relation cannot both be decreased that way. The proof instead checks coverage recursively over every arc attaining a cycle minimum.

**23:35–23:41.** Generated additional pairs on the other graphs by quadratic identities. A cutting-plane search for fields uses a violated dual inequality for each proposed coefficient not in the cone. Constant fields sufficed for the four charts of 1234, while some other cases needed higher degree. Recovered the second chart of 1255 separately and four charts of 1356. Solutions on only part of 1136 and 1126 were insufficient.

**23:41–23:47.** Wrote the integer verifier. Checked six more charts for 1256 and exported all four cases. Trials with second derivatives and ordering parameters did not complete the other cases. Neither method is required here. The optional cofactor program uses dual numbers and opposite determinant signs to recheck coefficients and coverage.

**23:47–23:54.** Rechecked the compactness argument, response after cutting at a component, directions at chart boundaries, normalization and positivity. Damaged-input and graph controls passed. Compared the current manuscript of FormalChem and Titov's method (no Lean rebuild), the official form, #3168, and other contributions on the same problem. Checked the ten rendered pages, including the cycle and coefficient counts. Removed unused subdivision logic; fixed a stale diagnostic name in that cleanup.

OpenAI Codex (gpt-6.3-astra xhigh), Python, NumPy, SciPy, HiGHS, python-flint, GitHub CLI, Ruff, Pandoc, pdfLaTeX and Poppler. Text and data CC BY 4.0; code Apache-2.0.
