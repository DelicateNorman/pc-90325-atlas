"""Cross-check the hub reduction independently of the polynomial code."""

from itertools import product, permutations
from collections import Counter
from math import prod
import sys
import sympy as sp
import hubs
from hubs import require

sys.path.insert(0, str(hubs.ROOT.parent / "wagner"))
import auditw  # noqa: E402


def cube(H):
    # Use odds substitutions directly and a fixed common denominator.
    x, y, z = sp.symbols("x y z")
    t, p, q = [u / (1 + u) for u in (x, y, z)]
    a = t * p + (1 - t) * q
    b = 1 - a
    den = ((1 + x) * (1 + y) * (1 + z)) ** 4
    count = 0
    for J, K in [(0, 0), (0, b), (a, b)]:
        first = t * p / a
        second = t * (1 - p) / b
        h, g = first * (1 - p) / b, (1 - first) * (1 - q) / b
        v = [
            1,
            p,
            q,
            (a + K) * first + (b - K) * second,
            (a - J) * first + (b + J) * second,
            K * h,
            K * g,
            J * h,
            J * g,
            a - J,
            b - K,
            J,
        ]
        w = [sp.Poly(sp.cancel(r * a * b * den), x, y, z) for r in v]

        def val(f):
            return sum(t * r for t, r in zip(f, w, strict=True))

        for f in H:
            if f in hubs.CUTS:
                continue
            if f in hubs.REPEATS:
                j = hubs.REPEATS.index(f)
                t0 = (K, J)[j]
                rhs = sp.cancel(t0 * t * (1 - t) * (p - q) ** 2 * den)
                require(val(f).as_expr() == sp.expand(rhs), "repeated")
            else:
                pos = [val(f)]
                if f[9] > 0:
                    pos.extend([val(f) + f[9] * val(u) for u in hubs.CUTS])
                require(all(min(m.coeffs()) >= 0 for m in pos), "odds")
                count += len(pos)
    print("odds checks", count)


def scores():
    # Enumerate all strict orders on two routes to each of two destinations.
    # Build an explicit score table with a large or small gap at the top.
    types = {}
    for order in permutations([(slot, r) for slot in range(2) for r in (1, 0)]):
        v = [next(r for t, r in order if t == slot) for slot in range(2)]
        a, b = [next(t for t, r in order if r == d) for d in (1, 0)]
        top = order[0][1]
        for switch in (0, 1):
            x, y = (a, b) if switch else (order[0][0],) * 2
            G = [(1 - v[t]) * int(switch and x == t) for t in range(2)]
            D = [v[t] * int(switch and y == t) for t in range(2)]
            row = (
                1,
                *v,
                1 - x,
                1 - y,
                *G,
                *D,
                (1 - switch) * top,
                (1 - switch) * (1 - top),
                switch * top,
            )
            types[row] = order
    require(set(types) == set(hubs.rows()), "local realizations")
    labels = {(1, 0, 0): "F", (0, 1, 0): "G", (0, 0, 1): "P", (0, 0, 0): "Q"}
    options = {k: [] for k in labels.values()}
    for row, order in types.items():
        label = labels[row[-3:]]
        gap = 4 if label in "PQ" else 12
        d = 0
        w = {}
        for slot, r in order:
            if r != order[0][1] and d < gap:
                d = gap
            w[slot, r] = -d
            d += 1
        options[label].append((row, w))
    return options


def arbs(g, n, r):
    for t in product(
        *[[i for i, e in enumerate(g) if e[0] == a] for a in range(n) if a != r]
    ):
        S = {r}
        for _ in range(n - 1):
            S |= {g[e][0] for e in t if g[e][1] in S}
        if len(S) == n:
            yield t


def profiles():
    yield "FFF"
    yield "GGG"
    for i, kind, other in product(range(3), "PQ", "FG"):
        a = [other] * 3
        a[i] = kind
        a[(i + 1) % 3 if kind == "P" else i - 1] = "G" if kind == "P" else "F"
        yield "".join(a)


def glue(opts):
    # Explicit 9-state graph with two peripherals per hub.
    g = []
    for i, slot in product(range(3), range(2)):
        h = 3 + 2 * i + slot
        g.extend([(i, h), (h, (i + 1) % 3), (h, (i - 1) % 3)])
    trees = [list(arbs(g, 9, r)) for r in range(9)]
    counts = 0
    for profile in profiles():
        for cfg in product(*(opts[k] for k in profile)):
            scores = []
            for _, w in cfg:
                for slot in (0, 1):
                    d = max(w[slot, 1], w[slot, 0])
                    scores.extend([d, w[slot, 1] - d, w[slot, 0] - d])
            for r, L in enumerate(trees):
                v = [sum(scores[j] for j in t) for t in L]
                require(v.count(max(v)) == 1, "exposure")
                A = {g[j] for j in L[v.index(max(v))]}
                root = r if r < 3 else (r - 3) // 2
                for i, (row, _) in enumerate(cfg):
                    f = (root - i) % 3
                    for slot in range(2):
                        u = 3 + 2 * i + slot
                        if u != r:
                            direction = row[1 + slot] + (
                                row[5 + slot]
                                if f == 1
                                else -row[7 + slot]
                                if f == 2
                                else 0
                            )
                            require(
                                (u, (i + 1 if direction else i - 1) % 3) in A, "leaf"
                            )
                    if f:
                        require((i, 3 + 2 * i + 1 - row[2 + f]) in A, "selection")
                    elif r >= 3:
                        require((i, r) in A, "entry")
            counts += 1
    print("strict score tables", counts, "root comparisons", 9 * counts)


def negative(row):
    _, s, q, f, w, z, count = row
    g = [tuple(map(int, k)) for k in s.split()]
    # Count via full arc totals, including all reference arcs.
    R = [list(arbs(g, 7, r)) for r in range(7)]
    cols = [j for j, (a, b) in enumerate(g) if b != min(u for t, u in g if t == a)]

    def half(part):
        out = {}
        for choice in product(*part):
            key = sum(7**e for t in choice for e in t)
            out[key] = None if key in out else choice
        return out

    left, right = half(R[:3]), half(R[3:])
    allcodes = {}
    for i, u in left.items():
        for j, v in right.items():
            key = i + j
            allcodes[key] = None if key in allcodes or u is None or v is None else u + v
    found = 0
    for T in allcodes.values():
        if not T:
            continue
        co = sp.Matrix([int(j in t) - int(j in T[0]) for t in T[1:] for j in cols])
        require(f[0] + sp.Matrix(f[1:]).dot(co) >= 0, "all-arc bound")
        found += 1
    require(found == count, "unique count")
    B = sp.zeros(7, 12)
    L = sp.zeros(7, 7)
    for j, ((a, b), r) in enumerate(zip(g, q)):
        B[a, j] = r
        B[b, j] = -r
        L[a, a] += r
        L[b, a] -= r
    require(L * sp.ones(7, 1) == sp.zeros(7, 1), "flow")
    X = -L[1:, 1:].inv() * B[1:, cols]
    require(
        L[1:, 1:].det() == z
        and sp.Matrix(f[1:]).dot(sp.Matrix(list(X))) + f[0] == sp.Rational(w, z) < 0,
        "derivative",
    )
    return prod(map(len, R)), found


def patterns():
    seen = Counter()
    E = list(product(range(3), range(3, 7)))
    for flags in product(range(2), repeat=12):
        g = {e if v else e[::-1] for v, e in zip(flags, E)}
        if not all(
            any(x == i for x, y in g) and any(y == i for x, y in g) for i in range(7)
        ):
            continue
        has = any(
            (a, t) in g
            and (w, b) in g
            and sum(y == t for x, y in g) == 1
            and sum(x == w for x, y in g) == 1
            for a, b in permutations(range(3), 2)
            for t, w in permutations(range(3, 7), 2)
        )
        if has:
            v = min(
                tuple(
                    sorted(
                        sum(1 << p[a] for a in range(3) if (a, j) in g)
                        for j in range(3, 7)
                    )
                )
                for p in permutations(range(3))
            )
            seen[v] += 1
    require(seen == hubs.patterns(), "patterns")


if __name__ == "__main__":
    U = sorted(set(hubs.rows()))
    H = hubs.cone.rays(U)[1]
    require(
        {auditw.normalize([hubs.dot(u, f) for u in U]) for f in H}
        == auditw.slack_rays(U),
        "dual",
    )
    cube(H)
    glue(scores())
    patterns()
    print(
        "families and unique",
        tuple(map(sum, zip(*(negative(row) for row in hubs.read())))),
    )
