"""Prove matrix inclusion using exact dual rays and polynomial squares."""

from collections import Counter
from itertools import product
from cases import graphs, enc, require, thin
from trees import winner, data, covers, coefficients
from charts import block
from cone import dot, rays, reduce


def squares(C, s, n, L):
    require(type(n) is int and n > 0, "square scale")
    R = Counter({m: c * n for m, c in C.items()})
    for a, k, p in L:
        require(type(a) is int and a > 0 and p, "square weight")
        require(all(type(x) is int and x in s for x in k), "monomial")
        for m, w in p:
            require(
                type(w) is int
                and len(k) + 2 * len(m) == 5
                and all(type(x) is int and x in s for x in m),
                "square",
            )
        for (m, w), (r, z) in product(p, repeat=2):
            key = tuple(sorted(k + m + r))
            R[key] -= a * w * z
    require(not any(R.values()), "polynomial remainder")


def inspect(record, c):
    i, name, scores, A, cells = record
    require(type(i) is int and 0 <= i < 200, "id")
    g = graphs()[i]
    require(enc(g) == name and not thin(g), "arcs")
    C, T = data(g)
    U = [(1,) + winner(T, s) for s in scores]
    require(len(U) > 0 and len(set(U)) == len(U), "score list")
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
                squares(P, s, *proof[1:])
                c["sos"] += 1
        require(not list(todo), "extra square")
    require(covers(C, [s for s, _ in cells]), "cover")
