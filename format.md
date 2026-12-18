# Supplementary certificate format

Both files are JSON arrays compressed with XZ. All indices start at zero. Read numbers as arbitrary precision integers. Vertices, scores, arc strings, cells and monomial order follow §§2–6 of [the paper](proof.pdf).

## [groups.json.xz](groups.json.xz)

SHA-256: `2db1a75d9a8d08cc07336ed41178ae9f48065e7629d689694ba93756b464615f`

Each record lists graph ID, arc string, scores and cells. A cell lists its cycle IDs, operation as in the [first stage](README.md) and leaf data. For a comparison, the first leaf takes the first coordinate at least as large as the second. Each leaf has three fields:

1. A list indexed by sorted monomials with repetitions of variables retained, **no** collapsing of equal coefficient matrices. A regular monomial gets its §5 witness; a null entry indicates an exception.
2. A list of regular indices used as extra positive factors in §11.
3. Blocks, each listing exceptional indices and a table in combinations-with-replacement order on this list (including diagonals). Each table entry has an edge list and a relation. Endpoints are regular indices. Relations list [p,q,weight] in the factor order of §11. For a nonempty edge list the last triple is [-1,-1,scale]. For an empty edge list the relation certifies exclusion.

## [squares.json.xz](squares.json.xz)

SHA-256: `d96546163d6901404e68aadf3f1bf7e9af63bc4f50d7e3ca330bb1f34bc68e6f`

Records give graph ID, arc string, scores, ordered normals and cells. Each normal acts first on mass then on the row-major matrix. The verifier independently constructs the unordered set of primitive normal rays using the pivot columns in [cone.py](cone.py). Each cell lists cycle IDs and proofs in normal order, skipping scalar polynomials with no negative coefficients. Each proof gives normal index, positive scale and a list of [weight, monomial, polynomial]. A polynomial consists of [monomial, signed coefficient] pairs. The empty monomial is one.
