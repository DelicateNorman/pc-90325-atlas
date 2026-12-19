"""Independent formulas, substitutions and sample slack-coordinate checks."""

from fractions import Fraction as Q
from itertools import product, permutations
import sympy as sp
import verify_law as v
from regions import facets, rows, old, require
from recheck import slack_rays, exact


def decode(p):
    return {tuple(v.exponent(k, e) for e in v.E): x for k, x in p.items() if x}


def formulas():
    t, z, u, y, w = variables = sp.symbols("t z u y w")
    J = 1 + u + y
    r, s = (u + y) / J, u / J
    a = t * (1 + z)
    P = r * a + s * z
    B = (1 - r) * a + (1 - s) * z
    X = exact(1, t, z, t * z, r, s, a * r / P, a * (1 - r) / B, False)
    hits = 0
    for big in [False, True]:
        width = y + Q(1, 2) if big else sp.Integer(1)
        lam = t / (width + t)
        b = 1 + (2 * t + 1) / (4 * width)
        scale = J**3 * P * B * 2 * (width + t) * (2 * (width + t) + 1)
        parts = X + [z * (1 - lam) * x for x in [1, r, s]]
        for sign in [1, -1]:
            x = r - t * (1 - r) / (2 * b - 1) if sign == 1 else r + t * r / (2 * b - 1)
            for H, lhs in zip(v.target(sign, big), parts + [sign * z * x], strict=True):
                d = sp.Poly(sp.cancel(lhs * scale), *variables, domain="ZZ").as_dict()
                require(decode(H) == d, "symbolic target")
                hits += 1
    C = 2 + w
    prob = z / (z + C / 2)
    boost = 1 + (2 * z + 1) / (2 * C)
    gamma = z / (prob * boost)
    for case in ("upper", "lower"):
        den = 2 * C + 2 * z + 1 if case == "upper" else C * (C + 2 * z)
        ratio = gamma if case == "upper" else 1 / gamma
        rhs = -t * gamma * prob * (boost - 1)
        if case == "lower":
            rhs /= gamma
        require(
            sp.cancel(
                den * (ratio - 1)
                - (1 if case == "upper" else -1) * (w * w + 2 * w + 2 * z * (1 + w) - 1)
            )
            == 0,
            "parameter",
        )
        require(sp.cancel(den * rhs + t * z * (2 * z + 1)) == 0, "two subsets")
    print("symbolic target and parameter", hits, 4, flush=True)


def atoms(sign, order, low, x):
    labels = [(0, 1), (1, 0), (1, 1)]
    pred = [{labels[k] for k in order[:n]} for n in (1, 2)]
    D = set()
    for e in "RTZH":
        for m in product([0, 1], repeat=2):
            for j, k in product([0, 1], repeat=2):
                allowed = {"R": m[j] or not m[k], "T": m[j], "H": m[j], "Z": not m[k]}
                if not allowed[e]:
                    continue
                v0 = [int(q == e) for q in "RTZH"]
                v0.extend(
                    [
                        int(j == 0 and e in "RT"),
                        int(j == 0 and e in "ZH"),
                        int(k == 0 and e == "R"),
                        int(k == 0 and e == "Z"),
                    ]
                )
                for l0, c in enumerate(m):
                    v0.extend(
                        [
                            int(e in "RT" and c),
                            int(e != "R" and c),
                            int(l0 != j and not c),
                            int(e == "R" and c and k != l0),
                        ]
                    )
                for base in [0, 1] if e == "Z" else [0]:
                    a = (
                        int(e == "T") - (1 + x) * int(e == "H")
                        if low
                        else (1 + x) * int(e == "T") - int(e == "H")
                    )
                    D.add(
                        tuple(
                            v0
                            + [
                                base,
                                base * int(j == 0),
                                base * int(k == 0),
                                sign * int(e == "Z" and j == 0),
                            ]
                            + [a * int(m in V) for V in pred]
                        )
                    )
    D.update(tuple(-int(i == j) for i in range(22)) for j in (19, 20, 21))
    return sorted(D)


def alternative():
    for order in permutations(range(3)):
        for branch, s, x in product([True, False], [-1, 1], [0, 1, 3]):
            require(atoms(s, order, branch, x) == rows(s, order, branch, x), "local atoms")
    print("atom comparisons", 72, flush=True)
    for low, sign, order in [(True, -1, (2, 1, 0)), (False, 1, (0, 1, 2))]:
        A = atoms(sign, order, low, 3)
        F = facets(sign, order, low)
        rays = [[sum(c * 3**j for j, c in enumerate(p)) for p in row] for row in F]
        S = {old.prim([old.dot(w, row) for row in A]) for w in rays}
        require(len(S) == len(F) and S == slack_rays(A), "slacks")
        print("other slack method", low, sign, order, len(S), flush=True)


def controls():
    P = v.t + v.U + v.z + v.W + v.V
    for i in range(1, 21):
        good = P**2
        bad = good - (2 + i) * v.U * v.W
        # At U=W=1, t=z=V=0 the value is 2-i.
        if i > 2:
            require(not v.squares(bad), "negative")
    H = v.G
    for low in (True, False):
        p = (1 - H) if low else (H - 1)
        for i in range(1, 21):
            require(not v.remove(p - i, H, low), "boundary")
    print("negative controls", 58)


if __name__ == "__main__":
    controls()
    formulas()
    alternative()
