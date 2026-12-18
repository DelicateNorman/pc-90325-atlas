"""Independent count checks on merge families, plus score mutations."""

from copy import deepcopy
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod
import numpy as np
import verify


@lru_cache(None)
def states(n, d):
    return [
        tuple(b - a - 1 for a, b in zip((-1,) + s, s + (n + d - 1,)))
        for s in combinations(range(n + d - 1), d - 1)
    ]


def tables(M):
    # Incoming slots by target; the three hubs have no other arcs.
    targets = [j for j, m in enumerate(M) for _ in range(m)]
    slots = [[h for h, t in enumerate(targets) if t != j] for j in range(3)]
    groups = []
    for r in range(3 + len(targets)):
        choices = []
        for t in product(
            *[range(len(s)) if j != r else [-1] for j, s in enumerate(slots)]
        ):
            f = {j: 3 + slots[j][k] for j, k in enumerate(t) if k >= 0}
            f.update({3 + i: v for i, v in enumerate(targets) if 3 + i != r})
            f[r] = r
            for _ in range(4):
                f = {k: f[v] for k, v in f.items()}
            if set(f.values()) == {r}:
                choices.append(t)
        groups.append(choices)
    size = prod(map(len, groups))
    verify.require(0 < size < 2**64, "capacity")
    A = np.ones((1, 1, 1), dtype=np.uint64)
    for r, choices in enumerate(groups):
        move = []
        dims = list(A.shape)
        for i, s in enumerate(slots):
            if i == r:
                move.append([np.arange(dims[i])])
                continue
            old = r - int(i < r)
            d = len(s)
            index = {k: pos for pos, k in enumerate(states(old + 1, d))}
            dims[i] = len(index)
            move.append(
                [
                    np.array(
                        [
                            index[tuple(v + int(j == x) for j, v in enumerate(k))]
                            for k in states(old, d)
                        ]
                    )
                    for x in range(d)
                ]
            )
        B = np.zeros(dims, dtype=np.uint64)
        for t in choices:
            B[np.ix_(*(move[i][x] for i, x in enumerate(t)))] += A
        A = B
    verify.require(int(A.sum()) == size, "family count")
    exact = int(np.count_nonzero(A == 1))
    verify.require(
        2 * exact == 7 * (sum(M) + 1) * 2 ** (sum(M) - 3) * prod(M), "formula"
    )
    print(M, size, np.count_nonzero(A), exact, flush=True)


def controls():
    data = verify.read()
    counted = Counter()

    def bad(d, fn, why):
        try:
            fn(d)
        except ValueError as ex:
            verify.require(str(ex) == why, "reason")
            counted[why] += 1
            return
        raise RuntimeError("accepted corruption")

    for (spec, n, g), (_, S) in zip(verify.graphs(), data, strict=True):

        def test(scores):
            verify.check(n, g, scores, Counter())

        bad(S[1:], test, "unique set")
        bad([*S, S[-1]], test, "unique set")
        if len(S) > 1:
            bad([[0] * len(S[0])] + S[1:], test, "tie")
    wrong = deepcopy(data)
    wrong[0][0][0] = 2
    bad(wrong, lambda t: verify.verify(t, False), "graph")
    print("rejected", counted.total(), dict(sorted(counted.items())))


if __name__ == "__main__":
    for m in [(1, 1, 1), (2, 1, 1), (2, 2, 1), (3, 1, 1), (2, 2, 2)]:
        tables(m)
    controls()
