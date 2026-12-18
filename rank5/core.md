# 3. Bounding the core

Continue until no suppression applies. Any parallel or opposite arcs encountered exclude failure by §2. The final core is a simple orientation with minimum undirected degree three. Reversing the suppressions replaces arcs by directed paths with pairwise disjoint internal vertices. Thus it is the original graph that must be a subdivision of the core, not just an arbitrary graph having that core as a minor.

Since $3n\le2m=2n+8$ on the core, $n\le8$. S handles $n\le6$. At $n=7$ the degrees must be one four and six threes; at $n=8$ they are all three.

## Tail exclusions at fixed rank

The tail test of S, §§13–14 applies here even without minimizing over different cores. To check the only subtlety, fix a strict separator for a failure and maximize the separated value over positive balanced flows of sum one. A limiting proper support cannot retain strict separation:

A spanning strong support loses at least one arc. Otherwise choose a nontrivial strong component of the limiting nonnegative circulation. Its cycle rank is at most four: every original arc lies on a cycle, so deleting any single omitted edge of the underlying multigraph leaves it connected and lowers its cycle rank. Taking a connected subgraph cannot increase that rank. The quotient of the original graph by this component also loses at least one unit of rank, since a strong component on $k$ vertices contains at least $k$ internal arcs.

Thus the earlier rank-four theorem applies both internally and at every prelimit quotient flow. The uniform tree bound and gluing argument of S, §13 exclude that boundary. At the resulting interior maximum the independent-column argument of S, §14 gives at most $k+a-2$ outgoing arcs on any $a$ tails with $k$ endpoints. Our IDs 0 and 1 both have five arcs out of tails 0 and 1 with four endpoints. This excludes both.
