"""Second coverage test in the five dimensional circulation subspace."""

from itertools import permutations, combinations
from functools import lru_cache
from collections import Counter
from cases import graphs, require
from verify import inputs, baseline
from minors import setup
from extension import records, strong_records

TERMS = [
    (p, (-1) ** sum(a > b for a, b in combinations(p, 2)))
    for p in permutations(range(5))
]


def det(rows):
    u, v, w, x, y = rows
    return sum(k * u[a] * v[b] * w[c] * x[d] * y[e] for (a, b, c, d, e), k in TERMS)


def verify(rows, stage):
    old = baseline()
    counts = Counter()
    for i, name, scores, charts, proofs in rows:
        _, R = setup(graphs()[i])
        if i in old:
            require(charts == [[list(range(len(R))), []]], "all rays")
            continue
        cells = [frozenset(s) for s, op in charts]
        require(all(len(c) == 5 for c in cells), "five rays")
        for cols in combinations(range(10), 5):
            P = [[r[k] for k in cols] for r in R]
            if det([P[j] for j in cells[0]]):
                break

        @lru_cache(None)
        def side(f, j):
            return det([P[t] for t in f] + [P[j]])

        for s in cells:
            for j in s:
                f = s - {j}
                d = side(f, j)
                require(d, "rank")
                if all(d * side(f, t) >= 0 for t in range(len(R))):
                    counts["boundary"] += 1
                else:
                    require(
                        any(
                            d * side(f, t) < 0 and f | {t} in cells
                            for t in range(len(R))
                        ),
                        "internal gap",
                    )
                    counts["paired"] += 1
    print(stage, "cell facet incidences", dict(sorted(counts.items())))


def check():
    verify(inputs(), "stage one")
    rows = [
        (i, name, scores, [(s, op) for s, op, _ in cells], None)
        for i, name, scores, cells in records()
    ]
    rows.extend(
        (i, name, scores, [(s, []) for s, _ in cells], None)
        for i, name, scores, A, cells in strong_records()
    )
    verify(rows, "stage two")


if __name__ == "__main__":
    check()
