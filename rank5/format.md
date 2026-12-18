# Rank-five certificate format

Read [five.json.xz](five.json.xz) as XZ-compressed JSON. All indices start at zero. The [table](index.txt) is regenerated before success. Use the primary code and [proof](proof.pdf) for details.

Each record gives ID, space-separated two-digit arc words (tail first), score list, method, and method-specific data. Orientations have four nonreference columns as in §5. Scores have length four; the first outgoing arc per tail in sorted order has score zero. Use cycle order from §9 and sorted lists of cycle IDs as monomials. Sort the monomials lexicographically, keeping all repeated IDs within a monomial.

- **tail**: the data is a bit mask of tails, least significant bit at vertex zero.
- **matrix**: a list of primitive normals and a list of cells. A cell has cycle IDs, then certificates [normal index, proof] for scalar tests with a negative coefficient in normal order. A proof is [] for nonnegative coefficients, ["b", i, j, left, right] for comparing parameters (left takes i at least j), or [scale, terms]. Terms are [positive weight, monomial, polynomial] with a polynomial a list of [monomial, signed coefficient]. The empty monomial is one. After subtracting the indicated weighted squares from the scaled polynomial the remaining coefficients must be nonnegative.
- **group**: each cell gives cycle IDs, operation ([] or ["b", i, j, [], []]) and leaves in branch order. Each leaf gives a list of §6 witnesses by monomial, a sublist of ordinary indices for extra factors and a list of exceptional blocks. Ordinary witnesses are [score index, weight] pairs or [score index, score index, weight] triples, as in the original atlas. Null marks an exception.

Blocks give exceptional indices and tables. Process unordered pairs with repetition in list order. Normally each is a bucket. With a third field "joint", group by equal exponent sum in order of first appearance. For each bucket process every nonempty subset of its pairs by decreasing size, then combinations in list order.

Each entry is ["s", k, positive, negative] branching on row-major coordinate k of the separator times drive, or [edges, relation]. Relation triples refer to factors in order: score gaps, positive exceptional residuals (pair order, once each; sorted index order for joint blocks), ordinary negative residuals taken with reversed sign in sublist order, then signed coordinate products in path order. Positive multiples of products of two factors are encoded by [factor, factor, weight]. A final [-1, -1, scale] is required when the edge list is nonempty. Without edges, a nonempty relation proving exclusion is mandatory.

The edge endpoints are ordinary indices. A product may be reused in different alternatives of a single bucket. Every branch is checked; all edges in a block together must pass the bipartite test and different blocks must have disjoint supports.
