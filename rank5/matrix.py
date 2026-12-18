"""Test nonnegativity on independent subdivisions for each dual ray."""

from collections import Counter
from itertools import product
from cases import require
from cone import dot, rays, reduce
from charts import larger, block
from trees import covers, coefficients


def squares(C, s, n, L):
    require(type(n) is int and n > 0, "square scale")
    R = Counter({m: c * n for m, c in C.items()})
    for a, k, p in L:
        require(type(a) is int and a > 0 and p, "square weight")
        require(all(type(x) is int and x in s for x in k), "monomial")
        for m, w in p:
            require(
                type(w) is int
                and len(k) + 2 * len(m) == len(next(iter(C)))
                and all(type(x) is int and x in s for x in m),
                "square",
            )
        for (m, w), (r, z) in product(p, repeat=2):
            key = tuple(sorted(k + m + r))
            R[key] -= a * w * z
    require(all(x >= 0 for x in R.values()), "polynomial remainder")


def certify(P, s, w, c):
    if not w:
        require(min(P.values()) >= 0, "negative")
    elif w[0] == "b":
        _, i, j, left, right = w
        require(
            type(i) is type(j) is int and i in s and j in s and i != j, "comparison"
        )
        for a, b, p in [(i, j, left), (j, i, right)]:
            v = larger({m: (x,) for m, x in P.items()}, a, b)
            certify({m: x[0] for m, x in v.items()}, s, p, c)
        c["cuts"] += 1
    else:
        squares(P, s, *w)
        c["sos"] += 1


def inspect(C, T, V, proof, c):
    A, cells = proof
    U = [(1,) + v for v in V]
    rows, F = rays(U)
    require(
        all(type(x) is int for f in A for x in f)
        and set(map(tuple, A)) == F
        and len(F) == len(A),
        "ray list",
    )
    c["facets"] += len(F)
    for s, proofs in cells:
        block(s, range(len(C)))
        H = coefficients(T, C, s)
        require(H and all(not any(reduce(v, rows)) for v in H.values()), "span")
        c["span"] += len(H)
        c["cells"] += 1
        todo = iter(proofs)
        for j, f in enumerate(A):
            P = {m: dot(v, f) for m, v in H.items()}
            if min(P.values()) >= 0:
                c["direct"] += 1
            else:
                proof = next(todo, None)
                require(proof and proof[0] == j, "missing square")
                require(len(proof) == 2, "polynomial")
                certify(P, s, proof[1], c)
        require(not list(todo), "extra square")
    require(covers(C, [s for s, _ in cells]), "cover")
