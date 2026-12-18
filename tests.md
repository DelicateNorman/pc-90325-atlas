# Reproducing the calculation

From the release root run **python3 -B base/prove.py**, then **python3 -B verify.py**, then **python3 -B extension.py** (standard library, Python 3.10 or later). All three checks are required. The 33 question marks reported by the middle step are exactly the input still to be covered by the last step. The table and numbering in the first stage are kept fixed to make comparisons easy.

For the grouped proof order monomials by sorted lists of cycle indices, lexicographically. Treat each chart separately without collapsing duplicate coefficient vectors. Each regular term uses §5; a null entry means exceptional. Verify every unordered pair of indices within each block exactly once. Match the concatenated sorted index lists, color the edge graph and check disjoint vertex sets across blocks. The matrix proof uses all cells without subdivisions and checks the supplied normal lists against fresh enumeration. Both methods regenerate tree maximizers and verify their cell covers by §3.

## Additional checks of the second stage

The separate script **second.py** recomputes all 6,139 monomial vectors using 522 directed cofactors. For each of the 485 product identities it tests the 150 inputs from §8 at $y=-1,0,1$, hence 218,250 exact evaluations. These determine all coefficients since the degree in $y$ is at most two and the bidegrees in $b,\delta$ are at most two in each, homogeneous for fixed powers of $y$.

It also checks 453 square identities at all 126 nonnegative integer points with coordinate sum five in five variables. These suffice by homogeneity: eliminate the fifth coordinate on that hyperplane and use the basis of products of binomial polynomials of total degree at most five in the remaining four. Evaluation on the integer simplex is triangular, with diagonal one. The scripts and fault-injection controls are described in the guide. The argument is computer-assisted, not a formalization in a proof assistant.
