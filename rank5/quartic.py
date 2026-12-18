"""Exact polynomial test in y, b[0:r], d[0:4]."""

from collections import Counter
from cases import require


def gap(h):
    # Negative residual for one already verified monomial.
    return (h[0],) + tuple(-x for x in h[1:])


def residual(h):
    return (-h[0],) + h[1:]


def product_key(i, j):
    if i * j == 0:
        return (i + j,)
    r, a = divmod(i - 1, 4)
    s, b = divmod(j - 1, 4)
    return tuple(sorted([r, s]) + sorted([a, b]))


KEY = [[product_key(i, j) for j in range(29)] for i in range(29)]


def check_products(F, G, pairs, edges, terms):
    require(type(terms) is list and terms, "empty relation")
    R = Counter()

    def add(w, p, q):
        for a, x in enumerate(p):
            if x:
                for b, y in enumerate(q):
                    if y:
                        R[KEY[a][b]] += w * x * y

    def triple(t):
        require(
            type(t) is list
            and len(t) == 3
            and all(type(x) is int for x in t)
            and t[2] > 0,
            "triple",
        )
        return t

    if edges:
        a, b, w = triple(terms[-1])
        require(a == b == -1, "scale")
        terms = terms[:-1]
        for m, n in pairs:
            add(w * (1 if m == n else 2), residual(G[m]), residual(G[n]))
        for i, j in edges:
            add(-4 * w, gap(G[i]), gap(G[j]))
    for term in terms:
        i, j, t = triple(term)
        require(0 <= i < len(F) and 0 <= j < len(F), "factor")
        add(t, F[i], F[j])
    require(not any(R.values()), "product coefficients")
