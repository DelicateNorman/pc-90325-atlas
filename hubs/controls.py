"""Exact tests of the probabilities and corruptions of the witnesses."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
from copy import deepcopy
import hubs
from hubs import require


def trees(g, r):
    for t in product(
        *[[e for e, (a, b) in enumerate(g) if a == i] for i in range(9) if i != r]
    ):
        support = {r}
        for _ in range(8):
            support.update([g[e][0] for e in t if g[e][1] in support])
        if len(support) == 9:
            yield t


def check(C, T, g, H):
    a = [t * p + (1 - t) * q for t, p, q in C]
    b = [1 - x for x in a]
    rates = [v for t, p, q in C for v in (t, p, 1 - p, 1 - t, q, 1 - q)]
    J = []
    K = []
    E = []
    predicted = [[0] * len(g) for _ in T]
    for i, (t, p, q) in enumerate(C):
        j = (i + 1) % 3
        k = (i - 1) % 3
        u, v = a[i], b[i]
        m = u * v * b[j] / (1 - u * b[j])
        n = u * v * a[k] / (1 - v * a[k])
        d = t * (p - u) / (u * v)
        h = t * p * (1 - p) / (u * v)
        f = (1 - t) * q * (1 - q) / (u * v)
        z = [1, p, q, t + n * d, t - m * d, n * h, n * f, m * h, m * f, u - m, v - n, m]
        e = max(0, -min(hubs.dot(z, r) for r in hubs.CUTS))
        z[9] -= e
        require(min(hubs.dot(z, r) for r in H) >= 0, "polytope")
        J.append(m)
        K.append(n)
        E.append(e)
        for r, out in enumerate(predicted):
            root = r if r < 3 else (r - 3) // 2
            prob = z[3] if root == j else z[4]
            for slot, y in enumerate((p, q)):
                w = 3 + 2 * i + slot
                q1 = prob if slot == 0 else 1 - prob
                out[6 * i + 3 * slot] = q1 if root != i else int(r == w)
                if w != r:
                    z1 = y + (n if root == j else -m if root == k else 0) * (
                        h if slot == 0 else f
                    )
                    out[6 * i + 3 * slot + 1] = z1
                    out[6 * i + 3 * slot + 2] = 1 - z1
    R = 1 - sum(J) - sum(K)
    require(min(E) >= 0 and 4 * max(E) <= R, "budget")
    for i in range(3):
        j = (i + 1) % 3
        k = i - 1
        free = a[i] - J[i] - E[i] - (K[j] + E[j]) - (R - sum(E))
        require(0 <= free <= J[j] + K[k] + E[k], "glue")
    for A, out in zip(T, predicted, strict=True):
        Z = 0
        row = [0] * len(g)
        for t in A:
            w = prod(rates[j] for j in t)
            Z += w
            for j in t:
                row[j] += w
        require(Z > 0 and all(w == Z * y for w, y in zip(row, out)), "marginals")
    return sum(e > 0 for e in E), int(R == 0)


def run():
    g = []
    for i, slot in product(range(3), range(2)):
        h = 3 + i * 2 + slot
        g.extend([(i, h), (h, (i + 1) % 3), (h, (i - 1) % 3)])
    T = [list(trees(g, r)) for r in range(9)]
    H = hubs.cone.rays(sorted(set(hubs.rows())))[1]
    choices = [
        [(F(1, 2), F(1), F(0))] * 3,
        [(F(1, 4), F(1, 2), F(1, 2))] * 3,
        [
            (F(1, 2), F(3, 4), F(999, 1000)),
            (F(1, 2), F(999, 1000), F(999, 1000)),
            (F(1, 2), F(9, 10), F(9, 10)),
        ],
    ]
    rng = Random(519)
    while len(choices) < 45:
        C = [tuple(F(rng.randrange(1, 20), 20) for _ in range(3)) for i in range(3)]
        a = [t * p + (1 - t) * q for t, p, q in C]
        if prod(a) >= prod(1 - x for x in a):
            choices.append(C)
    counts = Counter(check(C, T, g, H) for C in choices)
    require(any(a for a, b in counts) and any(b for a, b in counts), "coverage")
    print("exact networks", len(choices), sorted(counts.items()))
    errors = Counter()
    for r in hubs.read():
        for i, w, label in [
            (2, [0] * 12, "rates"),
            (3, [-1] + [0] * 30, "separation"),
            (4, 0, "evaluation"),
            (5, 1, "tree mass"),
            (6, 0, "separation"),
        ]:
            row = deepcopy(r)
            row[i] = w
            try:
                hubs.check_record(row)
            except ValueError as exc:
                require(str(exc) == label, "rejection")
                errors[label] += 1
                continue
            raise RuntimeError("accepted corruption")
    print("mutations", errors.total(), sorted(errors.items()))


if __name__ == "__main__":
    run()
