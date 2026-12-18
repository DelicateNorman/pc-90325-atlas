# 6. First stage: the finite calculation

Run **verify.py** with the supplied compressed JSON. Arcs are sorted tail first, then head. Cycles are indexed from zero by length, then by their directed vertex words starting at their smallest vertex. Trees are checked by following successors from all vertices. For each five-arc tree, choosing any allowed cycle containing each arc generates one term of the tree product. Its sorted cycle indices identify the monomial, repetitions retained.

The verifier checks the graph, strict tree winners and cell cover, expands the polynomials, applies §4, and reconstructs the target tuples $(h_m,H_m)$, matrix entries in row order. Only then are identical tuples within the same graph merged and sorted lexicographically. The supplied lists must match these targets in order and pass §5.

## Three examples of the changes

**ID 2** has arcs $02,03,04,13,15,24,35,41,50,52$. Expanding on all seven cycles gives 389 monomials. Instead take the three cells $01236$, $01246$, $02456$ (digits denote cycle IDs). These have 85, 87 and 99 monomials. All 183 distinct targets combined have linear witnesses.

**ID 30** splits cell $01236$ by comparing $t_2$ and $t_6$. Its other two cells compare $t_0$ and $t_5$.

**ID 48** uses $t_0+t_1+t_2+t_4$ on cell $01234$, $t_0+t_2$ on $01236$, and $t_1+t_4$ on $12345$.

For the 67 additional graphs there are 173 cells, 51 binary splits and 11 multiplications, giving 224 final charts. The 19,642 terms require 12,411 distinct linear and 579 quadratic checks. The 83 comparison graphs use all cycles directly and pass 7,756 linear and 35 quadratic checks. By §§2–5 this proves (1) on all 150 types.
