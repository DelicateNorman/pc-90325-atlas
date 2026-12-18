"""Independent checks with route probabilities, exact arithmetic and FLINT."""

from itertools import product
from flint import fmpz_mpoly_ctx
import verify as v


def trees(r):
    arcs = [tuple(map(int, e)) for e in v.EDGES]
    for t in product(
        *[[j for j, (a, b) in enumerate(arcs) if a == i] for i in range(7) if i != r]
    ):
        reach = {r}
        for _ in range(6):
            reach.update([a for j in t for a, b in [arcs[j]] if b in reach])
        if len(reach) == 7:
            yield tuple(int(i in t) for i in range(12))


def row(F):
    a, b = F[0][2], F[0][4]

    def group(i):
        return [F[i][0], F[i][2] - a, F[i][4] - b]

    return [
        1,
        a,
        b,
        *group(1),
        *group(2),
        F[0][6],
        F[0][8],
        *group(5),
        F[5][6],
        F[5][8],
        *group(6),
        F[6][6],
        F[6][8],
    ]


def family(G, s):
    U = []
    for trees0 in G:
        z = sorted((sum(a * b for a, b in zip(t, s)), t) for t in trees0)
        v.require(z[-1][0] > z[-2][0], "tie")
        U.append(z[-1][1])
    return U


def polynomial(i, j):
    ctx = fmpz_mpoly_ctx.get(tuple("xyzuvw"))
    x, y, z, u, v1, w = ctx.gens()
    h = x + y
    p, r = (1 + u + v1, 1 + u) if i else (1 + u, 1 + u + v1)
    q, s = (1 + z + w, 1 + z) if j else (1 + z, 1 + z + w)

    # Each entry corresponds to a split (upstream) or a merge (downstream).
    def part(m, n):
        a = m * h - y
        b = x
        den = a * n - b * m
        first = (n - 1) * a
        second = x * (n - 1)
        return a, b, den, first, second

    a, b, d, X, Y = part(p, q)
    c, f, e, R, S = part(r, s)
    Z = d * e * p * q * r * s * h * h

    def scaled(P, Q):
        u = Z * P
        T = u // Q
        v.require(T * Q == u, "division")
        return T

    A = scaled(X, d)
    B = scaled(Y, d)
    G = [
        A,
        scaled(X * (p * h - a), d * p * h),
        scaled((d - X) * (q * h - b), d * q * h),
    ]
    H = [B, -scaled(Y * a, d * p * h), -scaled((d - Y) * b, d * q * h)]
    L = [Z, scaled(a, p * h), scaled(b, q * h), *G, *H, scaled(R, e), scaled(S, e)]
    for num, den, z0 in [(c, r * h, 1), (f, s * h, 0)]:
        for uu, vv in zip(G, H):
            val = num * uu + (den - num) * vv
            v.require((val // den) * den == val, "mixture")
            L.append(val // den)
        L.extend(
            [
                scaled((den - num) * R + num * z0 * e, den * e),
                scaled(num * S + (den - num) * z0 * e, den * e),
            ]
        )
    return [m.to_dict() for m in L]


def assess(rows, N, rec):
    v.require(len(rec) == len(N[0]), "record length")
    for m, d, W in rec:
        lhs = [int(t.get(tuple(m), 0)) * d for t in N]
        rhs = [sum(r[k] * w for i, w in W for r in [rows[i]]) for k in range(21)]
        v.require(lhs == rhs, "route mismatch")


def run():
    scores, records = v.read()
    G = [tuple(trees(i)) for i in range(7)]
    F = [family(G, s) for s in scores]
    rows = [row(f) for f in F]
    v.require(len(set(map(tuple, rows))) == 124, "distinct")
    c = 0
    for (i, j), R in zip(product(range(2), repeat=2), records):
        N = polynomial(i, j)
        assess(rows, N, R)
        c += 21 * len(R)
        for k in range(124):
            m, d, W = R[k]
            W2 = [
                [(idx + 1) % 124 if t == 0 else idx, w] for t, (idx, w) in enumerate(W)
            ]
            altered = [*R]
            altered[k] = [m, d, W2]
            try:
                assess(rows, N, altered)
            except ValueError as exc:
                v.require(str(exc) == "route mismatch", "reason")
            else:
                raise RuntimeError("bad witness passed")
    print("coefficient checks", c, "same-mass changes rejected", 4 * 124)


if __name__ == "__main__":
    run()
