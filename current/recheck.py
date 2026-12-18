"""Additional checks: slacks, symbolic rational substitutions and negative controls."""

import sys
from pathlib import Path
from fractions import Fraction as Q
import sympy as sp
import verify as v
from verify import require

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wagner"))
from auditw import slack_rays  # noqa: E402


def exact(R, T, Z, H, r, s, p, q, box):
    g = R + T + Z + H
    A = [
        R,
        T,
        Z,
        H,
        g * r if box else (R + T) * r,
        0 if box else (Z + H) * r,
        R * s,
        Z * s,
    ]
    for a, b, c in [(p, r, s), (q, 1 - r, 1 - s)]:
        A.extend([(R + T) * a, (T + Z + H) * a, g * (1 - a) * (1 - b), R * a * (1 - c)])
    if box:
        A.extend(
            [0, (T + Z + H) * p - (T + H) * r, (T + Z + H) * q - (T + H) * (1 - r)]
        )
    return A


def comparison(polys, target, vars):
    for A, B in zip(polys, target, strict=True):
        b = sp.Poly(sp.cancel(B), *vars, domain="ZZ").as_dict()
        require({i: k for i, k in A.items() if k} == b, "symbolic equality")


def symbolic():
    x, y, u, w = sp.symbols("x y u w")
    vars = x, y, u, w
    a = x * y + u
    b = y
    c = x
    d = sp.Integer(1)
    f = a + b
    g = c + d
    t = f * w / (g * (1 + w))
    V = exact(1, t, w, t * w, a / f, c / g, a / (a + c), b / (b + d), False)
    mul = f * g**2 * (a + c) * (b + d) * (1 + w)
    comparison(v.single(), [z * mul for z in V], vars)
    t, z = x, y
    h = 1 + u + w
    r = (u + w) / h
    s = u / h
    A = t + t * z
    P = r * A + s * z
    Q0 = (1 - r) * A + (1 - s) * z
    V = exact(1, t, z, t * z, r, s, r * A / P, (1 - r) * A / Q0, True)
    W = [sp.cancel(k * h**3 * P * Q0) for k in V]
    comparison(v.box_vector(), W, vars)

    # Interpolate only in the transformed variables, keeping both slot
    # parameters symbolic. Degrees in them are bounded by 4 and 3.
    def evaluate(poly, a, b):
        out = {}
        for (i, j, k, l0), c in poly.items():
            out[k, l0] = out.get((k, l0), 0) + c * a**i * b**j
        return {i: c for i, c in out.items() if c}

    polys = [sp.Poly(k, *vars, domain="ZZ").as_dict() for k in W]
    for lo in (0, 1):
        for power in (0, 1):
            for given, k in zip(polys, v.box_vector(), strict=True):
                trans = v.clear_box(k * v.X if power else k, lo, lo + 1)
                for a in range(1, 6):
                    for b in range(1, 5):
                        t0 = Q(lo + (lo + 1) * a, 1 + a)
                        z0 = Q(2 * b, 1 + b)
                        val = evaluate(given, t0, z0)
                        mul = t0**power * (1 + a) ** 4 * (1 + b) ** 3
                        require(
                            evaluate(trans, a, b)
                            == {j: c * mul for j, c in val.items()},
                            "interpolation",
                        )
    print("symbolic targets and transforms", 16 + 5 * 19, flush=True)


def bound():
    f = [0, -1, 0, -1, -1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, -1, 0, 0]
    g = [0, -1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, -1, 0, 0]
    require(
        all(min(v.dot(w, r) for r in v.rows(True)) == 0 for w in [f, g]), "dual witness"
    )
    t = sp.Symbol("t", positive=True)
    r = (2 + t) / (2 * (1 + t))
    A = exact(1, t, t, t * t, r, 0, 1, t / (t + 2), True)
    require(
        sp.cancel(v.dot(g, A) - 1) == 0
        and sp.cancel(v.dot(f, A) + (t - 1) * (t + 2) / 2) == 0,
        "limit",
    )
    r = Q(2, 3)
    s = Q(1, 5)
    A = exact(
        1, 3, 3, 9, r, s, 4 * r / (4 * r + s), 4 * (1 - r) / (4 * (1 - r) + 1 - s), True
    )
    require(
        (-v.dot(f, A) / 3, v.dot(g, A)) == (Q(1405, 774), Q(11, 8)), "positive test"
    )
    print("two valid inequalities, sharp obstruction and positive instance")


def controls():
    for box in (False, True):
        A = v.rows(box)
        sl = slack_rays(A)
        F = v.facets(A)
        B = {v.prim([v.dot(r, x) for x in A]) for r in F}
        require(sl == B, "rays")
        print("slack vectors", len(B), flush=True)
    n = 0
    for j in range(1, 65):
        try:
            v.cover({(2,): j * j, (4,): -2 * j - 1, (6,): 1})
        except ValueError:
            n += 1
    require(n == 64, "squares")
    print("negative polynomials rejected", n, flush=True)


if __name__ == "__main__":
    controls()
    bound()
    symbolic()
