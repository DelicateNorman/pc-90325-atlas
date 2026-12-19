"""Sufficient all-merge test for rational entrance flows."""

from fractions import Fraction as Q
from functools import lru_cache
from contextlib import redirect_stdout
from io import StringIO
import json
import sys
import paired
from paired import require


@lru_cache(None)
def rays():
    with redirect_stdout(StringIO()):
        return paired.facets()


def pair_ok(t, z, alpha, beta):
    r = (beta - 1) / (beta - alpha)
    s = alpha * r
    a = t * (1 + z)
    p = a * r / (a * r + z * s)
    q = a * (1 - r) / (a * (1 - r) + z * (1 - s))
    M = (1 + t) * (1 + z)
    W = [1, t, z, t * z, (1 + t) * r, z * (1 + t) * r, s, z * s]
    for u, v, w in [(r, s, p), (1 - r, 1 - s, q)]:
        W += [(1 + t) * w, (a + z) * w, M * (1 - w) * (1 - u), w * (1 - v)]
    W += [z / (1 + t), z * r / (1 + t), z * s / (1 + t)]

    @lru_cache(None)
    def value(f):
        return sum(c * z**i for i, c in enumerate(f))

    return all(sum(value(p) * w for p, w in zip(f[:19], W)) >= 0 for f in rays())


def solve(groups, dual=False):
    require(len(groups) == 3 and all(groups), "need three nonempty groups")
    require(
        all(type(x) in (int, str) and Q(x) > 0 for g in groups for a in g for x in a),
        "positive integers or rational strings",
    )
    G = [[(Q(a), Q(b)) for a, b in g] for g in groups]
    A = [sum(a for a, b in g) for g in G]
    B = [sum(b for a, b in g) for g in G]
    X = B[1:] + B[:1]
    h = A[0] - X[0]
    require(
        h >= 0 and all(a - x == h for a, x in zip(A, X)),
        "check flow balance and cyclic order",
    )
    K = [sorted({b * A[i] / (a * B[i]) for a, b in g}) for i, g in enumerate(G)]
    cases = []
    for i in range(3):
        ratios = K[i]
        t = h / X[i - 1]
        if h <= 2 * min(X):
            reason = "small current"
        elif X[i] >= X[i - 1]:
            reason = "order"
        elif ratios[-1] - 1 <= t * (1 + t):
            reason = "share bound"
        elif K[(i + 1) % 3] == [1]:
            reason = "flat successor"
        elif dual and all(
            pair_ok(t, h / X[i], a, b) for a in ratios if a < 1 for b in ratios if b > 1
        ):
            reason = "local cones"
        else:
            reason = "undecided"
        cases.append(reason)
    return {
        "status": "undecided" if "undecided" in cases else "proved",
        "groups": cases,
        "current": str(h),
        "reverse": list(map(str, X)),
    }


if __name__ == "__main__":
    print(json.dumps(solve(json.load(sys.stdin), "--dual" in sys.argv)))
