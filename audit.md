# 8. Independent checks

We give three additional ways of detecting errors. These are not needed as assumptions in the theorem.

**Coverage.** The circulation subspace has dimension $10-6+1=5$ by connectedness. In each additional case, project to five arc coordinates with a nonzero determinant on the first cell. This is an isomorphism there and on the whole subspace. For every cell and every choice of four of its five rays, test the side of the fifth ray against the four by a determinant, requiring a nonzero value. Either every graph cycle is on that side or in the hyperplane (645 incidences), or a listed cell shares the four rays with its fifth strictly opposite (220 incidences).

This also suffices: a generic segment inside the full cone from a cell interior to an uncovered interior point would first exit the finite closed union through the relative interior of some facet. The segment can avoid every face of codimension at least two. Such an exit cannot cross a boundary facet and an opposite neighbor fills a neighborhood on the other side. Closure then covers the boundary as well.

**Coefficient calculation.** Build the out-Laplacian with diagonal outgoing sums and negative off-diagonal rates. Take principal cofactors by signed permutations directly in final ray coordinates. Mark each contributing reference-free arc column in a product to compute the corresponding log-rate derivative before substitution, including on diagonal terms. Each tail appears at most once. This computes the tree numerator by differentiating the tree formula without enumerating trees. We independently find strict optimizers by iterating successor maps.

**Identity calculation.** Recheck (2) on every pair of inputs $b=e_i+e_j$, $\delta=e_p+e_q$, including repeated indices. A homogeneous quadratic is determined by those evaluations in its own variables: repeated indices give the squares and distinct ones then give the mixed coefficients. Applying this twice gives an exact test.
