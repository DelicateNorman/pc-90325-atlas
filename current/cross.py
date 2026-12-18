"""Alternative coefficient check using cofactor products, and corruptions."""

from collections import Counter
from copy import deepcopy
from fractions import Fraction
from math import comb, prod
from pathlib import Path
import json
import orbit
from draw import trees
from verify import require


def rebuild(data):
    E = []
    base = []
    for i in (0, 1, 2):
        for a, (f, g) in enumerate([(10, 3), (5, 12)]):
            w = 3 + i * 2 + a
            E.extend([((i + 1) % 3, w), ((i - 1) % 3, w), (w, i)])
            base.extend([f, g, 1])
    outs = [[Counter() for _ in range(9)] for _ in range(5)]
    for r in range(9):
        T = list(trees(E, 9, r))
        # Complete the denominator to the core sum times both slot totals.
        other = [[13, 10], [17, 5]]
        factor = [221, 235, 50] if r < 3 else other[1 - (r - 3) % 2]
        for t in T:
            n = sum(k % 3 == 0 for k in t)
            weight = prod(base[k] for k in t)
            for j, b in enumerate(factor):
                for i in range(n + 1):
                    outs[i + j][r].update({k: b * weight * comb(n, i) for k in t})
        for i, rows in enumerate(data):
            given = Counter()
            for val, sc in rows:
                for shift in [0, 1, 2]:

                    def val0(k):
                        return (
                            0
                            if k % 3 == 2
                            else sc[
                                (
                                    4 * ((k // 6 + shift) % 3)
                                    + 2 * ((k // 3) % 2)
                                    + k % 3
                                )
                            ]
                        )

                    best = max(T, key=lambda t: sum(map(val0, t)))
                    given.update({k: Fraction(val) for k in best})
            require(given == outs[i][r], "coefficient equality")
    print("independent rooted coefficients", 5 * 9 * 18)


def controls(data):
    rejected = 0
    for k in range(5):
        for tie in (True, False):
            bad = deepcopy(data)
            if tie:
                bad[k][0][1] = [0] * 12
            else:
                for a, b in enumerate([1, -1]):
                    bad[k][a][0] = str(Fraction(bad[k][a][0]) + b)
            try:
                orbit.check(bad, False)
            except ValueError as e:
                require(
                    str(e) == ("score tie" if tie else "polynomial identity"),
                    "unexpected error",
                )
                rejected += 1
    require(rejected == 10, "mutations")
    print("damaged orbit certificates rejected", rejected)


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("orbits.json").read_text())
    rebuild(data)
    controls(data)
