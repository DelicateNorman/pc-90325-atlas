"""Rational examples of the two-primary construction on a core star."""

from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import prod
from star import require


def leaves(node):
    if isinstance(node, int):
        return (node,)
    return leaves(node[0]) + leaves(node[1])


def front(order, x):
    return (x,) + tuple(i for i in order if i != x)


def one(node, w, mark, color):
    # Titov §2. The selected color plays the role of crosses.
    # Return pairs (order, probability), conditional on the mark identity.
    if isinstance(node, int):
        yield (node,), Q(1)
        return
    L, R = node
    i, j = leaves(L), leaves(R)
    U, V = sum(w[k] for k in i), sum(w[k] for k in j)
    inside = mark in i + j
    if inside:
        x = sum(w[k] for k in i if k % 2 != color) / U
        y = sum(w[k] for k in j if k % 2 != color) / V
        p = U * (1 - x) / (U * (1 - x) + V * (1 - y))
        h, k = U * x / (U + V), V * y / (U + V)
        a, b, z = x * (1 - y), y * (1 - x), x * y
        f = max(p * a, h + k - z - min(b, k))
        g = h + k - z - f
        require(p * a <= f <= min(a, h) and (1 - p) * b <= g <= min(b, k), "allocation")
    for (A, alpha), (B, beta) in product(
        one(L, w, mark, color), one(R, w, mark, color)
    ):
        l, r = A[0] % 2 != color, B[0] % 2 != color
        if not inside:
            left = U / (U + V)
        elif l and r:
            left = (h - f) / z
        elif not l and not r:
            left = Q(mark in i)
        elif l:
            left = Q(1) if mark in i else (f - p * a) / ((1 - p) * a)
        else:
            left = Q(0) if mark in j else 1 - (g - (1 - p) * b) / (p * b)
        require(0 <= left <= 1, "branch probability")
        for winner, prob in [(A[0], left), (B[0], 1 - left)]:
            if not prob:
                continue
            order = front(A + B, winner)
            if inside:
                # Retain the prefix through the mark from its own child,
                # placing a winning return of the other child in front.
                child = A if mark in i else B
                prefix = child[: child.index(mark) + 1]
                order = front(
                    prefix + tuple(e for e in order if e not in prefix), winner
                )
                require(next(k for k in order if k % 2 == color) == mark, "primary")
            yield order, alpha * beta * prob


def intervals(values):
    steps = sorted(set([Q(0), Q(1), *values]))
    for a, b in zip(steps, steps[1:]):
        yield (a + b) / 2, b - a


def orders(w, error=False):
    # Two bottom slots (0,1) and (2,3), red even, blue odd.
    node = ((0, 1), (2, 3))
    A, B = w[0] + w[2], w[1] + w[3]
    r, s = w[0] / A, w[1] / B
    p, q = w[0] / (w[0] + w[1]), w[2] / (w[2] + w[3])
    low, high = s * p + (1 - s) * q, r * p + (1 - r) * q
    ratio = (A / (A + B) - low) / (high - low) if low != high else Q(0)
    law = Counter()
    for (x, y), (h, v) in product(intervals([r, s]), intervals([p, q])):
        u, b = (0 if x < r else 2), (1 if x < s else 3)
        wins = (0 if h < p else 1, 2 if h < q else 3)
        red = Q(0) if u not in wins else (Q(1) if b not in wins else ratio)
        for leader, other, m in [(u, b, red), (b, u, 1 - red)]:
            if m:
                prefix = [leader]
                if other not in wins:
                    prefix.append(wins[other // 2])
                prefix.append(other)
                sequence = tuple(dict.fromkeys([*prefix, *wins, *range(4)]))
                law[sequence] += y * v * m
    for n, c in enumerate(w[4:], 4):
        X = sum(w[:n])
        a = sum(w[n % 2 : n : 2])
        theta = c / (a + c)
        top = (a + c) / (X + c)
        updated = Counter(
            {order + (n,): prob * (1 - theta) for order, prob in law.items()}
        )
        for mark in range(1 - n % 2, n, 2):
            for order, m in one(node, w, mark, mark % 2):
                mass = theta * w[mark] / (X - a) * m
                t = Q(1) if order[0] % 2 == n % 2 else (Q(0) if error else top)
                updated[(n,) + order] += mass * t
                updated[order[:1] + (n,) + order[1:]] += mass * (1 - t)
        law = updated
        node = (node, n)
    require(sum(law.values()) == 1 and min(law.values()) >= 0, "mass")
    return {o: p for o, p in law.items() if p}


def check(data, error=False):
    w = list(map(Q, data))
    law = orders(w, error)
    n = len(w)
    arcs = [(0, 1), (0, 2)]
    arcs.extend((1 + i % 2, 3 + i // 2 if i < 4 else i + 2) for i in range(n))
    arcs.extend([(3, 5), (4, 5)])
    arcs.extend((i, i + 1 if i < n + 1 else 0) for i in range(5, n + 2))
    v = n + 2
    q = [sum(w[::2]), sum(w[1::2]), *w] + [1] * (len(arcs) - n - 2)
    choices = [[j for j, (u, _) in enumerate(arcs) if u == i] for i in range(v)]
    for root in range(v):
        trees = []
        for t in product(*(choices[:root] + choices[root + 1 :])):
            seen = {root}
            for _ in range(v):
                seen |= {arcs[j][0] for j in t if arcs[j][1] in seen}
            if len(seen) == v:
                trees.append(t)
        weights = [prod(q[j] for j in t) for t in trees]
        probs = Counter()
        for order, pr in law.items():
            scores = [n - order.index(k) for k in range(n)]
            score = [max(scores[::2]), max(scores[1::2]), *scores] + [0] * n
            vals = [sum(score[j] for j in t) for t in trees]
            best = max(vals)
            require(vals.count(best) == 1, "tie")
            for j in trees[vals.index(best)]:
                probs[j] += pr
        for j in range(len(arcs)):
            target = sum(a for a, t in zip(weights, trees) if j in t)
            require(probs[j] * sum(weights) == target, "marginal")
    print("states, orders, marginals:", v, len(law), v * len(arcs))


if __name__ == "__main__":
    rows = [
        (1, 2, 3, 6, 1),
        (1, 4, 7, 3, 5, 6),
        (6, 2, 4, 8, 9, 5, 1, 3),
        (97, 2, 5, 71, 2, 3, 11),
    ]
    for row in rows:
        check(row)
    failures = 0
    for row in rows:
        try:
            check(row, True)
        except ValueError as err:
            require(str(err) == "marginal", "unexpected failure")
            failures += 1
    require(failures == len(rows), "negative control")
    print("failures omitting insertion lottery:", failures)
