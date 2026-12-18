"""Check the two-slot certificate at equal reverse flows. Standard library only."""

from collections import Counter
from math import prod
import json
from pathlib import Path
import orbit
from verify import require


# Degrees in any variable are at most 8. Four bits per exponent,
# low to high u0,u1,u2,v0,v1,v2,y. No multiplication wraps a digit.
class P(dict):
    def __init__(self, x):
        super().__init__({0: x} if isinstance(x, int) else x)

    def __add__(self, x):
        c = P(self)
        for k, a in P(x).items():
            c[k] = c.get(k, 0) + a
        return c

    __radd__ = __add__

    def __mul__(self, x):
        x = P(x)
        c = P({})
        for j, a in self.items():
            if a:
                for k, b in x.items():
                    if b:
                        c[j + k] = c.get(j + k, 0) + a * b
        return c

    __rmul__ = __mul__


def polys():
    u0, u1, u2, v0, v1, v2, y = [P({1 << (4 * i): 1}) for i in range(7)]
    U = [u0, u1, u2]
    V = [v0, v1, v2]
    c = 3 + y
    Z = 1 + c + c * c
    d = [1 + a + b for a, b in zip(U, V)]
    a = [z for j in range(3) for z in [c * (U[j] + V[j]), c]]
    b = [z for j in range(3) for z in [U[j], 1 + V[j]]]
    f = [x + z for x, z in zip(a, b)]

    def omit(w, k):
        return prod(t for i, t in enumerate(w) if i != k)

    # Arc order: group, source, slot. G[root][e] is d[group]
    # times the unnormalized hub-tree marginal numerator.
    G = []
    for i in range(3):
        row = []
        for j in range(3):
            h = (i - j) % 3
            first = [c + c * c, P(0), c * c][h]
            second = [1 + c, P(1), P(0)][h]
            row.extend(
                [first * (U[j] + V[j]), first, second * U[j], second * (1 + V[j])]
            )
        G.append(row)
    C = [Z * prod(d) * prod(f)]
    for row in G:
        for j, k in enumerate(row):
            C.append(k * omit(d, j // 4) * prod(f))
    for slot in range(6):
        i = slot // 2
        h = 4 * i + slot % 2
        for j in range(12):
            n = a[slot] * G[(i + 1) % 3][j] + b[slot] * G[(i + 2) % 3][j]
            if j == h:
                n += a[slot] * Z * d[i]
            if j == h + 2:
                n += b[slot] * Z * d[i]
            C.append(n * omit(d, j // 4) * omit(f, slot))
    require(len(C) == 109 and all(p.keys() <= C[0].keys() for p in C), "support")
    return C


def winners(scores):
    T = [orbit.trees(r) for r in range(9)]
    require(sum(map(len, T)) == 180, "tree count")
    E = [
        (j // 6) * 4 + (j % 3) * 2 + (j % 6) // 3 if j % 3 != 2 else None
        for j in range(18)
    ]
    ans = []
    for sc in scores:
        require(len(sc) == 12 and all(type(x) is int for x in sc), "score type")
        row = [0]
        for r, trees in enumerate(T):
            weights = [sum(sc[E[k]] for k in t if E[k] is not None) for t in trees]
            z = max(weights)
            require(weights.count(z) == 1, "strictness")
            row.extend(
                1 + 12 * r + E[k] for k in trees[weights.index(z)] if E[k] is not None
            )
        ans.append(row)
    return ans


def rotate(j, h):
    if j == 0:
        return 0
    r, e = divmod(j - 1, 12)
    root = (r + h) % 3 if r < 3 else 3 + (r - 3 + 2 * h) % 6
    return 1 + 12 * root + (e + 4 * h) % 12


def combine(terms, F):
    w = [0] * 109
    for idx, b in terms:
        require(
            type(idx) is int and 0 <= idx < len(F) and type(b) is int and b > 0,
            "weight",
        )
        for i in F[idx]:
            w[i] += b
    return w


def check(C, F, records):
    seen = set()
    count = 0
    for key, den, terms in records:
        require(
            len(key) == 7 and all(type(n) is int and 0 <= n <= 8 for n in key), "key"
        )
        require(type(den) is int and den > 0 and terms, "denominator")
        w = combine(terms, F)
        count += len(terms)
        for h in range(3):
            m = sum(key[i] << (4 * ((i + h) % 3 + (i // 3) * 3)) for i in range(6)) + (
                key[6] << 24
            )
            require(m in C[0], "monomial")
            require(
                all(a == den * C[rotate(j, h)].get(m, 0) for j, a in enumerate(w)),
                "coefficient",
            )
            seen.add(m)
    require(seen == set(C[0]), "coverage")
    print(
        "scores, representatives, weights, terms:",
        len(F),
        len(records),
        count,
        len(seen),
    )
    print("degree census:", sorted(Counter(k >> 24 for k in seen).items()))


def read():
    return json.loads(Path(__file__).with_name("triangle.json").read_text())


if __name__ == "__main__":
    scores, records = read()
    check(polys(), winners(scores), records)
