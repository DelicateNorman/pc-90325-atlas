"""Independent family count, rate criterion and chamber boundary controls."""

from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import lcm, prod as prod0
import check1 as main
from check1 import old, require
import audit9
import auditw


def classify(w):
    a, b, c, d, e = map(F, w)
    margin = a * (c * c + c * e + e * e) + e * e * (c + e) - d * (a * c - e * (c + e))
    if margin >= 0:
        return margin, "common"
    t = c / e
    x = a * t / (e * (t + 1)) - 1
    scale = t * x / e
    h = (1 + x) * (1 + t) ** 2 - t * x
    y = scale * d - h
    require(x > 0 and y > 0, "negative locus")
    if b * 2 <= c:
        region = 0
        v = c / b - 2
    elif b * (a + e) <= c * d:
        region = 1
        t = c / e
        x = a / e
        v = 2 * b / c - 1
        y = 2 * d / e - (1 + v) * (1 + x)
    elif b < t * d:
        region = 2
        v = (b - c * d / (a + e)) / (t * d - b)
    else:
        region = 3
        v = scale * (b - t * d)
    require(min(t, x, y, v) >= 0, "parameters")

    def value(poly):
        return sum(
            q * prod0(z ** ((m // (64**j)) % 64) for j, z in enumerate((t, x, y, v)))
            for m, q in poly.items()
        )

    out = list(map(value, main.regions()[region]))
    require(all(o * e == i * out[4] for i, o in zip(w, out)), "reconstruction")
    return margin, region


def run():
    A = main.read()[0]
    g = old.census()[554][1]
    scores = dict(old.prior.check9.read()[1])[554]
    print("full arc counts", audit9.all_arcs(g, scores))
    C, _ = old.data(g)
    exclusive = [
        [i for i in range(12) if all((i in h) == (k == j) for j, h in enumerate(C))]
        for k in range(5)
    ]
    print("exclusive arcs", [[g[i] for i in t] for t in exclusive])
    count = Counter()
    tests = set(product([1, 2, 4], [1, 2, 4, 12], [1, 2, 4], [1, 7, 8, 25], [1, 2, 4]))
    tests.update((4, b, 1, 10, 1) for b in (F(1, 2), 2, 10))
    for w in sorted(tests):
        q = [sum(w[j] for j, h in enumerate(C) if i in h) for i in range(12)]
        v = auditw.response(g, q)
        den = 1
        for z in v:
            den = lcm(den, z.denominator)
        u = [int(z * den) for z in v]
        vals = [sum(a * b for a, b in zip(r, u, strict=True)) for r in A]
        margin, label = classify(w)
        require((min(vals) >= 0) == (margin >= 0), "common law")
        require(
            (vals[44] > 0) - (vals[44] < 0) == (margin > 0) - (margin < 0), "margin"
        )
        count[str(label)] += 1
        if w[:3] == (4, 1, 1) and w[4] == 1 and w[3] in (7, 8):
            print("threshold", w, F(vals[44], den))
    print("rate controls", len(tests), dict(sorted(count.items())))


if __name__ == "__main__":
    run()
