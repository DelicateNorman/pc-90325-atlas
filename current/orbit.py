"""Check a ray of currents by exact polynomial interpolation on the original graph."""

from fractions import Fraction
from itertools import product
import json
from math import prod
from pathlib import Path
from verify import require

E = [
    edge
    for i in range(3)
    for n in (3 + 2 * i, 4 + 2 * i)
    for edge in [((i + 1) % 3, n), ((i + 2) % 3, n), (n, i)]
]


def legal(row, root):
    succ = {E[k][0]: E[k][1] for k in row}
    for i in range(3):
        a = i
        for _ in range(9):
            if a == root:
                break
            a = succ[a]
        if a != root:
            return False
    return True


def trees(root):
    return [
        row
        for row in product(
            *[[k for k, e in enumerate(E) if e[0] == j] for j in range(9) if j != root]
        )
        if legal(row, root)
    ]


def eval_data(data, T):
    require(len(data) == 5, "degree")
    for level in data:
        require(level, "empty")
        obs = [[0] * 18 for _ in T]
        mass = 0
        for val, sc in level:
            y = Fraction(val)
            require(
                y > 0 and len(sc) == 12 and all(type(z) is int for z in sc), "format"
            )
            for n in (0, 4, 8):
                w = sc[n:] + sc[:n]
                full = [z for i in range(0, 12, 2) for z in (w[i], w[i + 1], 0)]
                mass += y
                for r, trees0 in enumerate(T):
                    s = [sum(full[i] for i in t) for t in trees0]
                    require(s.count(max(s)) == 1, "score tie")
                    for k in trees0[s.index(max(s))]:
                        obs[r][k] += y
        yield mass, obs


def check(data, verbose=True):
    T = [trees(i) for i in range(9)]
    require(sum(map(len, T)) == 180, "tree count")
    coeff = list(eval_data(data, T))
    if verbose:
        print(
            "orbit entries", list(map(len, data)), "masses", *[str(z) for z, _ in coeff]
        )
    for h in range(8):
        rates = [10 * (1 + h), 3, 1, 5 * (1 + h), 12, 1] * 3
        mass = sum(m * h**k for k, (m, _) in enumerate(coeff))
        for r, row in enumerate(T):
            G = [0] * 18
            den = 0
            for t in row:
                y = prod(rates[k] for k in t)
                den += y
                for k in t:
                    G[k] += y
            for j, g in enumerate(G):
                a = sum(o[r][j] * h**k for k, (_, o) in enumerate(coeff))
                require(a * den == mass * g, "polynomial identity")
    if verbose:
        print("verified", 9 * 18, "identities, degree <= 7")


if __name__ == "__main__":
    check(json.loads(Path(__file__).with_name("orbits.json").read_text()))
