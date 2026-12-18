"""Negative controls, boundary supports, and the new classification."""

from collections import Counter
from itertools import product
import classify
import directions as main
from directions import cv, require


def graph_check():
    pending = {"1126", "1136", "1366"}
    N = 0
    left = 0
    require(set(main.read()) == classify.PROVED, "codes")
    for t in product(range(1, 7), repeat=4):
        if t[0] & t[1] & t[2] & t[3] or (t[0] | t[1] | t[2] | t[3]) != 7:
            continue
        E = cv.arcs(t)
        test = cv.code(t)
        want = "conditional" if test in pending else "proved"
        subdivided = [p for k, (i, j) in enumerate(E) for p in [(i, 7 + k), (7 + k, j)]]
        for n, g in [(7, E), (19, subdivided)]:
            out = classify.classify(n, g)
            require(out["status"] == want, "graph")
            require(out["tests"] == sorted({test} & pending), "pattern")
        N += 1
        left += int(test in pending)
    print("orientation and subdivision pairs", N, "conditional", left)


def reject(log, reason, fn):
    try:
        fn()
    except ValueError as e:
        require(str(e) == reason, (reason, e))
        log[reason] += 1
        return
    raise ValueError("test did not reject: " + reason)


def checks(name, source, record, log):
    C, L, charts = record
    tag, _, scores, *_ = source
    trees = cv.encode(cv.arcs(tag))
    V = cv.strict(trees, scores)
    G = [[1, *v] for v in V] + [a for a, W in L]
    T = {m: [k, *a] for m, (k, a) in cv.expand(trees, C).items()}
    for a, W in L:
        reject(log, "identity", lambda: cv.identity(V, (a[0], [-1 - a[0]] + a[2:]), W))
    cover = [set(s) for s, *_ in charts]
    for j in range(len(charts)):
        require(not main.cover(C, cover[:j] + cover[j + 1 :]), "coverage control")
        log["deleted cell"] += 1
    for s, _, steps, recs in charts:
        A = {m: v for m, v in T.items() if set(m) <= set(s)}
        Y = main.differentiate(A, steps)
        reject(log, "missing monomial", lambda: main.compare(Y, G, recs[:-1]))
        for m, den, w in recs[:15]:
            reject(log, "identity", lambda: main.compare(Y, G, [(m, den + 1, w)]))
            reject(
                log,
                "mixture",
                lambda: main.compare(Y, G, [(m, den, [[w[0][0], 0]] + w[1:])]),
            )

        neg = [(i, key, -k) for i, key, k in steps]
        Z = main.differentiate(A, neg)
        reject(log, "mass", lambda: main.compare(Z, G, recs))
        support = {i: set(C[i]) for i in s}
        # Coordinates in a minimal support but not all six are allowed
        # to stay positive. Delete all terms supported in that face.
        for count in range(1, 7):
            a = next(
                (
                    a
                    for a in main.combinations(s, count)
                    if len(set().union(*(support[i] for i in a))) == 12
                ),
                None,
            )
            if a:
                break
        reject(
            log,
            "positive mass",
            lambda: main.positivity(support, [m for m in Y if not set(m) <= set(a)]),
        )


if __name__ == "__main__":
    graph_check()
    L = Counter()
    for name, rec in main.read().items():
        checks(name, cv.read()[name], rec, L)
    print("rejected", sum(L.values()), dict(L))
