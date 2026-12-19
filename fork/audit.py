"""Independent tree generation, slack cone, interpolation and controls."""

from itertools import combinations, product
from math import prod
from fractions import Fraction as Q
from pathlib import Path
import sys
import star

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wagner"))
from auditw import slack_rays, normalize  # noqa: E402
from star import ARCS, require  # noqa: E402


def subsets(root):
    for pick in combinations(range(10), 5):
        go = dict(ARCS[k] for k in pick)
        if root in go or len(go) < 5:
            continue
        for x in go:
            for _ in range(5):
                x = go.get(x, x)
            if x != root:
                break
        else:
            yield pick


def singles(trees):
    counts = {0: (1,)}
    for row in trees:
        new = {}
        for pick in row:
            h = sum(6**k for k in pick)
            v = tuple(int(k in pick) for k in range(10))
            for key, prefix in counts.items():
                new[key + h] = prefix + v if prefix and key + h not in new else None
        counts = new
    return sorted(v for v in counts.values() if v)


def direct(T, q):
    row = [1]
    for trees in T:
        y = [prod(q[k] for k in t) for t in trees]
        row.extend(
            Q(sum(w for w, t in zip(y, trees) if j in t), sum(y)) for j in range(10)
        )
    return row


def sep(v):
    return v[0] + v[4] + v[31] - v[33] - v[41] - v[44] + v[53]


def test():
    T = [list(subsets(r)) for r in range(6)]
    V = singles(T)
    R = [list(star.trees(r)) for r in range(6)]
    require(V == star.exposed(R) and min(map(sep, V)) == 0, "independent census")
    U = [star.restrict(v) for v in V]
    slacks = {normalize([star.dot(f, v) for v in U]) for f in star.facets(U)}
    require(slack_rays(V) == slacks and len(slacks) == 62, "full slack cone")
    print("full-coordinate slacks checked:", len(slacks))

    M, phi, _ = star.matrix(R)
    require(all(sum(k) == 5 for m in M + [phi] for k in m if m[k]), "degree")
    count = 0
    for z in product(range(6), repeat=5):
        if sum(z) != 5:
            continue
        q = [1 + i for i in z]
        a, b, c, d, e = q
        x, y = a + c + d, b + e
        rates = [x, y, 3 * a, 5 * b, 3 * c, 3 * d, 5 * e, 11, 13, 17]
        p = direct(T, rates)
        D = x * y * (a + b) * (a + b + c) * (d + e)

        def val(m):
            return sum(v * prod(t**n for t, n in zip(q, k)) for k, v in m.items())

        require(all(val(m) == D * w for m, w in zip(M, p, strict=True)), "matrix")
        require(val(phi) == D * sep(p) == D * star.criterion(rates), "value")
        count += 1

    require(count == 126, "simplex grid")
    print("interpolation points, matrix entries:", count, count * len(M))
    for c in [Q(21), Q(674, 31), Q(22), Q(10**6)]:
        q = [18 + c, 7, 1, 1, c, 17, 6, 1, 1, 1]
        p = direct(T, q)
        signs = [
            sum(x * y for x, y in zip(f, star.restrict(p))) for f in star.facets(U)
        ]
        require(sep(p) == star.criterion(q), "boundary")
        require((min(signs) >= 0) == (c <= Q(674, 31)), "membership")
        print("c, value, negative facets:", c, sep(p), sum(y < 0 for y in signs))

    # Force a corrupted equality by moving mass from an included label.
    for v in V:
        w = list(v)
        w[next(k for k in range(3, 8) if w[k])] = 0
        try:
            star.check_span(V, list(map(star.Poly, w)))
        except ValueError as err:
            require(str(err) == "target span", "control")
        else:
            raise ValueError("corrupt target accepted")
    print("invalid targets rejected:", len(V))


if __name__ == "__main__":
    test()
