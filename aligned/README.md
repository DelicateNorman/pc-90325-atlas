# A common law for mixed orientations · PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Paper with both graphs](proof.pdf) · [Markdown](proof.md) · [Output](check_output.txt) · [Work log](log.md) · [Technical excerpts](trace.jsonl) · [Solution #3168](https://github.com/OpenRSI-Foundation/physics-commons/issues/3168)

**Theorem 1.** For a strong orientation of the complete bipartite graph with three hubs and n peripherals, suppose both splits and merges occur. At every positive rate assignment there is a law on unique families matching all tree marginals if and only if every split starts from and every merge returns to the same hub. In the positive case we use exposed families. In the negative case a single directed six-state subgraph suffices. Theorem 2 gives an inclusive rate threshold on that subgraph, including the case where the upper bound disappears. This proves the fixed-drive statement on the aligned class. No failure of the fixed-drive conjecture is claimed.

## Primary checks

Run from the repository root, Python 3.10+ with lzma, standard library only. No earlier large computation is needed.

~~~sh
python3 -B aligned/verify.py
python3 -B aligned/six.py
~~~

[Seven states](verify.py) checks all 336 root and arc identities by exact cross multiplication in four regions. [Six states](six.py) enumerates trees and families, verifies the rate criterion and uses the [rank-five cone routines](../rank5/cone.py). The proof uses the smaller graph for the negative direction, the larger for the positive one.

[aligned.json.xz](aligned.json.xz), SHA-256 `e5f4c1ece3a29b5a914a4ed630273f3e991fd352e266fc4aeef888db2f6ed376`, contains two JSON fields compressed with XZ. Indices start at zero. First are the 124 score vectors in arc order (§2). Second are the four tables (00, 01, 10, 11). A record [m, d, L] has the six exponents in order x,y,z,u,v,w and a list L of [score index, positive numerator] with common denominator d. Combine the lists to get the polynomials in §7. Neither a numerical solver nor a score search is used by the verifiers.

## Additional calculations

~~~sh
python3 -B aligned/audit.py
python3 -B aligned/controls.py
python3 -B aligned/audit_six.py
~~~

[Route calculation](audit.py), python-flint 0.9.0, compares 21 coordinates for every coefficient. These are the mass, two split defaults (exit to 1 at root 0), the selection of split 3 and the two changes from those defaults at roots 1 and 2, the two preferences for merge 5 at root 0, then the selection, two changes and two merge indicators at each of roots 5 and 6. At a merge root, choose its incoming path through 1 with posterior U or V from §5. Conditional on that choice the remaining decisions are those at the chosen hub root, with its exit fixed toward the merge. These formulas reproduce the same data by route conditioning. The script rejects 496 changes that preserve total probability.

[Controls](controls.py) check 44 rational inputs and 528 unit drives, including simultaneous comparison ties. Eight direct mutations are rejected, including a transfer of mass between two scores. [Alternative six-state calculation](audit_six.py), SymPy 1.14, uses full arc totals, Laplacian minors and derivatives, slack directions and a direct scan of the 34 conflicting supports of peripheral types with no source or sink. It checks the transition through equality at 13/3 in §8. The calculations share inputs and some routines; this is not a proof-assistant formalization.

See the [previous three-hub paper](../hubs/proof.pdf), §11 of the new paper and the [sources](../sources.md). [Renderer](render.py) from this folder with Pandoc, pdfLaTeX, TikZ and [layout](layout.tex). OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0; code Apache-2.0.
