"""Independent determinant and derivative calculation in leaf coordinates."""

from functools import lru_cache
from itertools import permutations, product
from collections import Counter, defaultdict
from cases import require


@lru_cache(2)
def setup(g):
    refs = {a: min(b for u, b in g if u == a) for a in range(len(g) - 4)}
    columns = [e for e, (a, b) in enumerate(g) if b != refs[a]]
    rays = []
    for n in range(3, len(g) - 3):
        for p in permutations(range(len(g) - 4), n):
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
    nodes = [v for v in range(len(g) - 4) if v != r]
    # Polynomial entries of the deleted out-Laplacian. Keep an arc tag
    # for the derivative of each monomial in the Leibniz expansion.
    A = defaultdict(list)
    for t, ray in R.items():
        for e, scale in ray.items():
            a, b = g[e]
            A[a, a].append((t, e, scale))
            A[a, b].append((t, e, -scale))
    out = defaultdict(lambda: [0] * 5)

    # Only generate potentially nonzero permutations.
    def visit(p):
        if len(p) == len(nodes):
            yield p
            return
        for j in nodes:
            if j not in p and (nodes[len(p)], j) in A:
                yield from visit(p + (j,))

    for p in visit(()):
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
