"""Alternative ray and identity checks plus boundary and damage controls."""

from fractions import Fraction as Q
import sympy as sp
import paired as pc
from paired import old, require
from recheck import slack_rays, exact, comparison


def symbolic():
    t, z, x, y = sp.symbols("t z x y")
    J = 1 + x + y
    r, s = (x + y) / J, x / J
    a = t * (1 + z)
    P = r * a + s * z
    B = (1 - r) * a + (1 - s) * z
    targets = exact(1, t, z, t * z, r, s, a * r / P, a * (1 - r) / B, False)
    targets += [w * z / (1 + t) for w in [1, r, s]] + [0] * 3
    factor = J**3 * P * B * (1 + t)
    comparison(pc.target(), [v * factor for v in targets], (t, z, x, y))
    print("symbolic target", len(targets), flush=True)


def eval_at(H, point):
    a, b, c, d = point
    return sum(w * a**i * b**j * c**k * d**m for (i, j, k, m), w in H.items())


def transforms(F):
    # Compare the substitution coefficient-wise by treating each input monomial
    # as its own polynomial, with the denominator power held fixed.
    V = pc.target()
    seen = set()
    for ray in F:
        H = pc.apply(ray, V)
        try:
            old.cover(H.copy())
        except ValueError:
            for order in [False, True]:
                M = pc.substitute(H, order)
                power = 1 if order else 3
                n = max(m[power] for m in H)
                for t, z, u, v in [(1, 3, 4, 0), (2, 5, 7, 11), (3, 9, 1, 4)]:
                    w = [t, z, u, v]
                    scale = 1 + w[power]
                    w[power] = Q(w[power] * t * (1 if order else 1 + t), scale)
                    require(
                        eval_at(M, (t, z, u, v)) == scale**n * eval_at(H, w),
                        "evaluation",
                    )
                for m in H:
                    seen.add((m, n, order))
    t, z, u, v = sp.symbols("t z u v")
    for m, n, order in seen:
        i, j, k, h = m
        P = t**i * z**j * u**k * v**h
        if order:
            Q0 = sp.cancel(P.subs(z, t * z / (1 + z)) * (1 + z) ** n)
            dummy = (0, n, 0, 0)
        else:
            Q0 = sp.cancel(P.subs(v, t * (t + 1) * v / (1 + v)) * (1 + v) ** n)
            dummy = (0, 0, 0, n)
        comparison([pc.substitute({dummy: 0, m: 1}, order)], [Q0], (t, z, u, v))
    print("transform monomials", len(seen), flush=True)


def alternative(F):
    for z in [3]:
        A = pc.rows(z)
        rays = [[sum(c * z**i for i, c in enumerate(p)) for p in x] for x in F]
        B = {old.prim([old.dot(w, row) for row in A]) for w in rays}
        require(len(B) == len(F) and B == slack_rays(A), "alternate rays")
        print("slack set", z, len(B), flush=True)


def controls():
    # An actual negative value on a dual ray, outside our two hypotheses.
    t, z, r, s = 1, 2, Q(99, 100), Q(1, 10000)
    a = t * (1 + z)
    p = a * r / (a * r + z * s)
    q = a * (1 - r) / (a * (1 - r) + z * (1 - s))
    N = (
        exact(1, t, z, t * z, r, s, p, q, False)
        + [Q(1) * z * w / (1 + t) for w in (1, r, s)]
        + [0] * 3
    )
    ray = [
        2 + z,
        -1 - z,
        2 + z,
        2 + z,
        -2 - z,
        -2 - z,
        0,
        0,
        3 + 2 * z,
        -2 - z,
        -2 - z,
        -5 - 3 * z,
        2 + z,
        1 + z,
        2 + z,
        -2 - z,
        0,
        0,
        0,
        0,
        0,
        -1,
    ]
    require(
        min(old.dot(ray, w) for w in pc.rows(z)) == 0 and old.dot(ray, N) < 0,
        "separation",
    )
    print("local separation", old.dot(ray, N))
    bad = 0
    for j in range(1, 65):
        try:
            old.cover({(2,): 1, (3,): -2 * j - 1, (4,): j * j})
        except ValueError:
            bad += 1
    require(bad == 64, "negative square")
    print("rejected", bad)


if __name__ == "__main__":
    controls()
    symbolic()
    F = pc.facets()
    transforms(F)
    alternative(F)
