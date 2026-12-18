"""Recompute extremal slacks, lift identities and the stationary equations."""

from collections import Counter
from fractions import Fraction
from math import gcd
from checkw import read, check9, census, require
import audit


def normalize(x):
    g = gcd(*x)
    return tuple(a // g for a in x) if g else tuple(x)


def slack_rays(U):
    # Work in the space of evaluations on generators, not the original
    # coordinates. Row-reduce the columns of the generator matrix.
    C = [tuple(row) for row in zip(*U)]
    m = len(U)
    d = 0
    seen = 0
    for j in range(m - 1, -1, -1):
        k = next((k for k in range(d, len(C)) if C[k][j]), None)
        if k is None:
            continue
        C[d], C[k] = C[k], C[d]
        p = normalize(C[d])
        if p[j] < 0:
            p = tuple(-x for x in p)
        for k, q in enumerate(C):
            if k != d and q[j]:
                C[k] = normalize([p[j] * x - q[j] * y for x, y in zip(q, p)])
        C[d] = p
        d += 1
        seen |= 1 << j
    require(all(not any(x) for x in C[d:]), "rank")

    def bits(p):
        return sum(1 << k for k, v in enumerate(p) if v)

    R = {x: bits(x) for x in C[:d]}
    for _ in range(m - d):
        j = min(
            (i for i in range(m) if not (seen >> i) & 1),
            key=lambda i: sum(x[i] < 0 for x in R),
        )
        high = [(x, b & seen) for x, b in R.items() if x[j] > 0]
        low = [(x, b & seen) for x, b in R.items() if x[j] < 0]
        new = {x: b for x, b in R.items() if x[j] >= 0}
        masks = [b & seen for b in R.values()]
        for x, X in high:
            for y, Y in low:
                # Adjacent iff their smallest common face has no third ray.
                B = X | Y
                if (seen ^ B).bit_count() < d - 2:
                    continue
                if any(z != X and z != Y and z & B == z for z in masks):
                    continue
                w = normalize([x[j] * b - y[j] * a for a, b in zip(x, y)])
                new[w] = bits(w)
        R = new
        seen |= 1 << j
    require(all(min(x) >= 0 for x in R), "nonnegative")
    return set(R)


def response(g, q):
    # Positive balanced rates. Fix the logarithmic response of root 0 to
    # zero. Solve the remaining stationarity rows for four drives at once.
    n = len(g) - 4
    M = [[Fraction(0) for _ in range(n + 4)] for r in range(n)]
    free = [e for e, (x, y) in enumerate(g) if any(a == x and b < y for a, b in g)]
    for e, ((x, y), w) in enumerate(zip(g, q, strict=True)):
        for r, sgn in ((x, 1), (y, -1)):
            M[r][x] += sgn * w
            if e in free:
                M[r][n + free.index(e)] -= sgn * w
    require(all(sum(row[:n]) == 0 for row in M), "balance")
    for j in range(1, n):
        a = M[j][j]
        require(a, "pivot")
        M[j] = [x / a for x in M[j]]
        for k in range(1, n):
            if j != k:
                b = M[k][j]
                M[k] = [x - b * y for x, y in zip(M[k], M[j])]
    return [1] + [x for row in M[1:] for x in row[n:]]


def run():
    G = census()
    scores = dict(check9.read()[1])
    c = Counter()
    for i, q, f, gap, cells in read():
        n, g = G[i]
        V = audit.exposed(g, scores[i], c)
        z = response(g, q)
        require(
            sum(a * b for a, b in zip(z, f, strict=True)) == Fraction(*gap) < 0, "gap"
        )
        for s, extra, A, table in cells:
            U = [[1] + v for v in V]
            for u, w in extra:
                for col in zip(*map(audit.evaluations, [u[1:]] + V)):
                    x = [col[0] - u[0] * z for z in col[1:]]
                    require(sum(x[a] * x[b] * v for a, b, v in w) == 0, "quadratic")
                    c["quadratic evaluations"] += 1
                U.append(u)
            expected = {
                normalize([sum(a * b for a, b in zip(h, z, strict=True)) for z in U])
                for h in A
            }
            require(
                slack_rays(U) == expected and len(A) == len(expected), "facet mismatch"
            )
            c["extreme slack vectors"] += len(A)
            (K,) = audit.compare(g, s, [], c)
            D = dict(table)
            for j, h in enumerate(A):
                P = {
                    m: sum(a * b for a, b in zip(h, v, strict=True))
                    for m, v in K.items()
                }
                audit.square(P, D.get(j, []), s, c)
        print(i, "stationary equations", Fraction(*gap), flush=True)
    print(dict(sorted(c.items())))


if __name__ == "__main__":
    run()
