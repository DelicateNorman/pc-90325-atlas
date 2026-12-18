"""Independent determinant and derivative calculation in leaf coordinates."""

from itertools import permutations, product
from collections import Counter, defaultdict
from cases import require


def setup(g):
    refs = {a: min(b for u, b in g if u == a) for a in range(6)}
    columns = [e for e, (a, b) in enumerate(g) if b != refs[a]]
    rays = []
    for n in range(3, 7):
        for p in permutations(range(6), n):
            if p[0] != min(p):
                continue
            walk = list(zip(p, p[1:] + p[:1]))
            if all(e in g for e in walk):
                rays.append(Counter(map(g.index, walk)))
    return columns, rays


def coordinates(R, op):
    if not op:
        yield R, [None]
    elif op[0] == "b":
        _, i, j, left, r = op
        plus = R[i] + R[j]
        yield {**R, j: plus}, [None]
        yield {**R, i: plus}, [None]
        require(left == r == [], "expected one step")
    else:
        _, w, end = op
        require(end == [], "expected one step")
        yield R, w


def determinant(g, cols, R, mult, r):
    nodes = [v for v in range(6) if v != r]
    # Polynomial entries of the deleted out-Laplacian. Keep an arc tag
    # for the derivative of each monomial in the Leibniz expansion.
    A = defaultdict(list)
    for t, ray in R.items():
        for e, scale in ray.items():
            a, b = g[e]
            A[a, a].append((t, e, scale))
            A[a, b].append((t, e, -scale))
    out = defaultdict(lambda: [0] * 5)
    for p in permutations(nodes):
        rows = [A[i, j] for i, j in zip(nodes, p)]
        if not all(rows):
            continue
        sign = (-1) ** sum(a > b for a, b in combinations_in_order(p))
        for term in product(*rows):
            n = sign
            mask = 0
            key = []
            for t, e, scale in term:
                n *= scale
                mask |= 1 << e
                key.append(t)
            for t in mult:
                m = tuple(sorted(key + ([] if t is None else [t])))
                h = out[m]
                h[0] += n
                for j, k in enumerate(cols, 1):
                    if (1 << k) & mask:
                        h[j] += n
    return {m: h for m, h in out.items() if any(h)}


def combinations_in_order(p):
    return ((a, b) for i, a in enumerate(p) for b in p[i + 1 :])


def derived(g, charts, counts):
    cols, rays = setup(g)
    for s, op in charts:
        for R, mult in coordinates({i: rays[i] for i in s}, op):
            D = [determinant(g, cols, R, mult, r) for r in range(6)]
            counts["minors"] += 6
            counts["monomials"] += len(D[0])
            require(all(d.keys() == D[0].keys() for d in D), "minor support")
            for m, h in D[0].items():
                require(h[0] > 0 and all(d[m][0] == h[0] for d in D), "cofactor")
                yield (h[0],) + tuple(
                    d[m][j] - h[j] for d in D[1:] for j in range(1, 5)
                )
