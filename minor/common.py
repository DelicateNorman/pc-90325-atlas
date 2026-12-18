"""Classify the one-law question on all strong Wagner orientations."""

import json
from collections import Counter
from itertools import permutations
from checkm import ROOT, prior, census, require, data, winner

POSITIVE = (538, 556)
ALL = range(531, 558)


def load():
    R = prior.check9.prior
    rows = {r[0]: r for r in R.read() if r[0] in ALL}
    scores = {i: r[2] for i, r in rows.items()}
    scores.update({i: s for i, s in prior.check9.read()[1] if i in ALL})
    rates = json.loads((ROOT / "rates.json").read_text())
    require(sorted(scores) == list(ALL), "scores")
    require([r[0] for r in rates] == sorted(set(ALL) - set(POSITIVE)), "25 records")
    return rows, scores, rates


def skeletons(G):
    edges = set(map(frozenset, G[531][1]))
    ids = {
        i for i, (n, g) in enumerate(G) if n == 8 and set(map(frozenset, g)) == edges
    }
    require(ids == set(ALL), "skeleton")
    prior.structure(G)

    def squares(g):
        return [
            r
            for r in permutations(range(8), 4)
            if r[0] == min(r) and all(e in g for e in zip(r, r[1:] + r[:1]))
        ]

    z = {i: squares(G[i][1]) for i in ALL}
    require(
        max(map(len, z.values())) == 3
        and tuple(i for i in ALL if len(z[i]) == 3) == POSITIVE,
        "three squares",
    )
    print("directed square counts", dict(sorted(Counter(map(len, z.values())).items())))
    for i in POSITIVE:
        print(i, "cycles", ["".join(map(str, r)) for r in z[i]])


def positive(r):
    i, name, scores, kind, p = r
    if i == 556:
        require(kind == "matrix", "matrix")
    else:
        require(i == 538 and kind == "group", "ID")
        for s, op, leaves in p:
            for W, extra, groups in leaves:
                require(
                    not groups and all(w and all(len(t) == 2 for t in w) for w in W),
                    "only linear identities",
                )


def run():
    G = census()
    skeletons(G)
    rows, scores, rates = load()
    for i in POSITIVE:
        positive(rows[i])
        c = Counter()
        prior.check9.prior.verify(*G[i], rows[i], c)
        print(i, "common", dict(c), flush=True)
    c = Counter()
    for i, q, f, gap in rates:
        n, g = G[i]
        _, T = data(g)
        V = [winner(T, w) for w in scores[i]]
        num, totals, unique = prior.check9.counts(T)
        require(len(set(V)) == len(V) == unique, "unique families")
        gap = prior.separate(g, T, V, q, f, gap)
        print(i, "unique", unique, "gap", gap)
        c.update(families=num, totals=totals, unique=unique)
    print("25 negative cases", dict(c))


if __name__ == "__main__":
    run()
