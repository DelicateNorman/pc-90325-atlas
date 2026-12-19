"""Negative controls, boundary supports, and the new classification."""

from collections import Counter
from itertools import product
import classify
import response as main
import directions
from response import cv, require


def graph_check():
    N = 0
    require(
        set(main.read()) | set(directions.read())
        == set("1126 1136 1366 1234 1255 1256 1356".split()),
        "codes",
    )
    for t in product(range(1, 7), repeat=4):
        if t[0] & t[1] & t[2] & t[3] or (t[0] | t[1] | t[2] | t[3]) != 7:
            continue
        E = cv.arcs(t)
        subdivided = [p for k, (i, j) in enumerate(E) for p in [(i, 7 + k), (7 + k, j)]]
        for n, g in [(7, E), (19, subdivided)]:
            out = classify.classify(n, g)
            require(out["status"] == "proved", "graph")
        N += 1
    require(N == 906, "count")

    def complete(n):
        return [(x, y) for x in range(n) for y in range(n) if x != y]

    require(classify.classify(7, complete(7))["status"] == "outside scope", "outside")
    require(classify.classify(6, complete(6))["status"] == "proved", "terminals")
    print("orientation and subdivision pairs", N)


def reject(log, reason, fn):
    try:
        fn()
    except ValueError as e:
        require(str(e) == reason, (reason, e))
        log[reason] += 1
        return
    raise ValueError("test did not reject: " + reason)


def checks(name, source, record, log):
    tag, _, scores, *_ = source
    g = cv.arcs(tag)
    V = cv.strict(cv.encode(g), scores)
    pairs, L, steps, recs = record
    G = [[1, *v] for v in V] + [a for a, w in L]
    T = main.unpack(pairs)
    reject(log, "denominator", lambda: main.unpack([(m, h) for m, h in pairs if m[1]]))
    for j in (1, 5, 16, 30):
        m = next(iter(T))
        h = T[m].copy()
        h[j] += 1
        reject(log, "balance", lambda: main.balance(name, g, {**T, m: h}))
    for a, w in L:
        reject(log, "identity", lambda: cv.identity(V, (a[0], [-1 - a[0]] + a[2:]), w))
    Y = main.diff(T, main.FIELD[name])
    reject(
        log, "derivative", lambda: main.positive({k: h for k, h in Y.items() if k[1]})
    )
    neg = main.diff(T, [(i, m, -w) for i, m, w in main.FIELD[name]])
    reject(log, "derivative", lambda: main.positive(neg))
    reject(log, "missing monomial", lambda: main.compare(Y, G, recs[1:]))
    for m, d, w in recs:
        reject(log, "identity", lambda: main.compare(Y, G, [(m, d + 1, w)]))
        reject(
            log, "mixture", lambda: main.compare(Y, G, [(m, d, [[w[0][0], 0]] + w[1:])])
        )


if __name__ == "__main__":
    graph_check()
    log = Counter()
    for name, rec in main.read().items():
        checks(name, cv.read()[name], rec, log)
    print("rejected", sum(log.values()), dict(log))
