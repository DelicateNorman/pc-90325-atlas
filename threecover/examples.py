"""Graph criterion controls. Compare small inputs to explicit embeddings."""

import random
from itertools import permutations, product
from verify import read, require
from recognize import classify, TESTS


def oriented(tag):
    return [
        (i, j) if m & (1 << i) else (j, i)
        for i in range(3)
        for j, m in enumerate(tag, 3)
    ]


def subdivide(E, n):
    return [(u, j + n) for j, (u, v) in enumerate(E)] + [
        (j + n, v) for j, (u, v) in enumerate(E)
    ]


def status(tests):
    return {
        "status": "conditional" if tests else "proved",
        "tests": sorted(tests),
        "uncovered_blocks": 0,
    }


def run():
    data = read()
    masks = 0
    for t in product(range(1, 7), repeat=4):
        if t[0] & t[1] & t[2] & t[3] or (t[0] | t[1] | t[2] | t[3]) != 7:
            continue
        k = min(
            "".join(
                map(
                    str,
                    sorted(sum((m >> i & 1) << j for j, i in enumerate(p)) for m in t),
                )
            )
            for p in permutations(range(3))
        )
        expect = status({k} & TESTS)
        E = oriented(t)
        require(classify(7, E) == expect, "orientation")
        require(classify(19, subdivide(E, 7)) == expect, "subdivision")
        masks += 1
    print("labelled orientations, with and without subdivision", masks)

    allcodes = {key: oriented(data[key][0]) for key in TESTS}

    def embeddings(E, n):
        S = set(E)
        return {
            name
            for name, pattern in allcodes.items()
            if any(
                all((p[a], p[b]) in S for a, b in pattern)
                for p in (
                    h + r
                    for h in permutations(range(3))
                    for r in permutations(range(3, n), 4)
                )
            )
        }

    rng = random.Random(3310)
    for trial in range(24):
        n = 8
        base = oriented([1, 2, 4, 3, 5])
        E = base + [(v, u) for u, v in base if rng.random() < 0.4]
        target = status(embeddings(E, n))
        # Distinct directed chains per arc, plus parallel channels and hub edges.
        E.extend([(0, 1), (2, 1), base[0]])
        require(classify(n, E) == target, "opposite or parallel")
        require(classify(n + len(E), subdivide(E, n)) == target, "directed chains")
    print("comparisons with direct embeddings", 48)

    # Every block of a long chain meets the next at a single terminal.
    E = []
    for j in range(180):
        key = "1125" if j % 2 == 0 else "1235"
        E.extend((a + 6 * j, b + 6 * j) for a, b in oriented(data[key][0]))
    require(classify(1081, E) == status(set()), "block chain")
    E.extend((a + 1080, b + 1080) for a, b in allcodes["1256"])
    require(classify(1087, E) == status({"1256"}), "conditional block")
    clique = [(i, j) for i in range(7) for j in range(7) if i != j]
    require(
        classify(7, clique)
        == dict(status="outside scope", tests=[], uncovered_blocks=1),
        "large clique",
    )
    require(
        classify(6, [(a, b) for a, b in clique if max(a, b) < 6]) == status(set()),
        "six states",
    )
    require(
        classify(7, [(a, b) for i in range(6) for a, b in ((i, i + 1), (i + 1, i))])
        == status(set()),
        "bridges",
    )
    for n, E in [
        (2, [(0, 1)]),
        (1, [(0, 0)]),
        (3, [(1, 0), (0, 1)]),
        (2, [(1, 2), (2, 1)]),
    ]:
        try:
            classify(n, E)
        except ValueError:
            pass
        else:
            raise ValueError("invalid graph")
    print("block, size, bridge and invalid-input controls", 9)


if __name__ == "__main__":
    run()
