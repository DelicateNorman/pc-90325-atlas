from itertools import product, combinations_with_replacement
from collections import Counter
from math import prod
from cases import census, require
from trees import data, coefficients
from minors import setup, coordinates, determinant
from charts import larger
from check import read


def exposed(g, scores, stats):
    cols, _ = setup(g)
    options = []
    for r in range(len(g) - 4):
        rows = []
        for f in product(
            *[
                ([v] if v == r else [b for a, b in g if a == v])
                for v in range(len(g) - 4)
            ]
        ):
            t = f
            for _ in range(3):
                t = tuple(t[i] for i in t)
            if set(t) == {r}:
                rows.append(tuple(int(f[g[j][0]] == g[j][1]) for j in cols))
        options.append(rows)
    V = []
    for w in scores:
        A = []
        for rows in options:
            seq = sorted((sum(x * y for x, y in zip(row, w)), row) for row in rows)
            require(len(seq) == 1 or seq[-1][0] > seq[-2][0], "tie")
            A.append(seq[-1][1])
            stats["maxima"] += 1
        V.append([u - v for a in A[1:] for u, v in zip(a, A[0])])
    return V


def evaluations(x):
    # Evaluate on (e_i+e_j,e_p+e_q), including diagonal pairs.
    for i, j in combinations_with_replacement(range(len(x) // 4), 2):
        a, b, c, d = [u + v for u, v in zip(x[4 * i : 4 * i + 4], x[4 * j : 4 * j + 4])]
        yield from (
            2 * a,
            a + b,
            a + c,
            a + d,
            2 * b,
            b + c,
            b + d,
            2 * c,
            c + d,
            2 * d,
        )


def compare(g, s, op, stats):
    c, r = setup(g)
    C, T = data(g)
    K = coefficients(T, C, s)
    plans = [K] if not op else [larger(K, i, j) for i, j in [op[1:3], op[1:3][::-1]]]
    for (p, mult), H in zip(coordinates({i: r[i] for i in s}, op), plans, strict=True):
        D = [determinant(g, c, p, mult, x) for x in range(len(T))]
        stats["minors"] += len(T)
        stats["terms"] += len(H)
        require(all(d.keys() == H.keys() for d in D), "cofactor support")
        for m, h in H.items():
            require(all(d[m][0] == h[0] for d in D), "mass")
            require(
                h[1:]
                == tuple(d[m][k] - D[0][m][k] for d in D[1:] for k in range(1, 5)),
                "derivative",
            )
        yield H


def test(code, L, r, pairs, point, stats):
    if code[0] == "s":
        _, k, left, right = code
        test(left, L + [point[k]], r, pairs, point, stats)
        test(right, L + [-point[k]], r, pairs, point, stats)
        return
    edges, w = code
    rhs = 0
    if edges:
        rhs = w[-1][2] * (
            4 * sum(r[j] * r[k] for j, k in edges)
            - sum((1 + int(m != n)) * r[m] * r[n] for m, n in pairs)
        )
        w = w[:-1]
    require(sum(L[a] * L[b] * z for a, b, z in w) == rhs, "pair evaluation")
    stats["pair tests"] += 1


def group(V, K, leaf, stats):
    W, regular, blocks = leaf
    M = [K[k] for k in sorted(K)]
    D = [list(evaluations(v)) for v in V]
    vals = [list(evaluations(z[1:])) for z in M]
    for j, w in enumerate(W):
        if w is not None and len(w[0]) == 2:
            require(
                all(
                    sum(c * (x - M[j][0] * V[i][a]) for i, c in w) == 0
                    for a, x in enumerate(M[j][1:])
                ),
                "linear",
            )
            stats["matrix entries"] += len(V[0])
    pairs = [(j, w) for j, w in enumerate(W) if w is not None and len(w[0]) == 3]
    if not blocks and not pairs:
        return
    coords = [
        list(evaluations([int(i == j) for j in range(len(V[0]))]))
        for i in range(len(V[0]))
    ]
    for k in range(len(D[0])):
        u = [v[k] for v in D]
        for j, w in pairs:
            a = [vals[j][k] - M[j][0] * x for x in u]
            require(sum(c * a[i] * a[t] for i, t, c in w) == 0, "quadratic")
            stats["quadratic tests"] += 1
        if not blocks:
            continue
        point = [v[k] for v in coords]
        for y in (-1, 0, 1):
            r = [a[k] - z[0] * y for a, z in zip(vals, M)]
            for B, table, *flag in blocks:
                if flag:
                    from groups import buckets

                    match = [pairs for _, pairs in buckets(sorted(K), B, True)]
                else:
                    match = [[(a, b)] for a, b in combinations_with_replacement(B, 2)]
                for pairs1, code in zip(match, table, strict=True):
                    ids = (
                        sorted({j for p in pairs1 for j in p})
                        if flag
                        else list(dict.fromkeys(pairs1[0]))
                    )
                    L = (
                        [y - v for v in u]
                        + [r[j] for j in ids]
                        + [-r[i] for i in regular]
                    )
                    test(code, L, r, pairs1, point, stats)


def square(P, w, s, stats):
    if not w:
        require(min(P.values()) >= 0, "scalar polynomial")
        return
    if w[0] == "b":
        _, i, j, L, R = w
        for a, b, child in [(i, j, L), (j, i, R)]:
            z = larger({k: (v,) for k, v in P.items()}, a, b)
            square({k: v[0] for k, v in z.items()}, child, s, stats)
        return
    n, T = w
    # Recover the nonnegative remainder independently by binomial expansion.
    R = Counter({m: n * x for m, x in P.items()})
    for c, tag, t in T:
        for i, (m, x) in enumerate(t):
            R[tuple(sorted(tag + m + m))] -= c * x * x
            for k, y in t[:i]:
                R[tuple(sorted(tag + m + k))] -= 2 * c * x * y
    require(min(R.values()) >= 0, "square remainder")
    R = {m: x for m, x in R.items() if x}
    # Spot-check substitution at interior and boundary points.
    for t in [
        {j: 1 + (j * j + 7 * j) % 11 for j in s},
        {j: int(k != 0) for k, j in enumerate(s)},
    ]:

        def val(k):
            return prod(t[i] for i in k)

        require(
            n * sum(x * val(k) for k, x in P.items())
            == sum(x * val(k) for k, x in R.items())
            + sum(c * val(m) * sum(x * val(k) for k, x in z) ** 2 for c, m, z in T),
            "point",
        )
    stats["square tests"] += 1


def audit(G, r, c):
    i, name, S, method, A = r
    n, g = G[i]
    if method == "tail":
        return
    V = exposed(g, S, c)
    if method == "group":
        for s, op, leaves in A:
            for K, w in zip(compare(g, s, op, c), leaves, strict=True):
                group(V, K, w, c)
    else:
        F, cells = A
        for f in F:
            require(
                all(f[0] + sum(a * b for a, b in zip(v, f[1:])) >= 0 for v in V), "ray"
            )
        for s, table in cells:
            (K,) = compare(g, s, [], c)
            for j, w in table:
                square(
                    {m: sum(a * b for a, b in zip(F[j], v)) for m, v in K.items()},
                    w,
                    s,
                    c,
                )
    c["graphs"] += 1


if __name__ == "__main__":
    G = census()
    counts = Counter()
    for r in read():
        audit(G, r, counts)
    print(dict(sorted(counts.items())))
