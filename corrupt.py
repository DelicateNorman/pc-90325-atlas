"""Reject changes to the supplementary certificates."""

from collections import Counter
from copy import deepcopy
from extension import cases, records, strong_records
from squarecheck import inspect
from groups import parts
from cases import require


def tests():
    a = records()[0]
    b = strong_records()[0]

    def grp(x):
        return cases(x, Counter())

    def sq(x):
        return inspect(x, Counter())

    count = 0

    def attempt(test, obj, mutate, why):
        nonlocal count
        z = deepcopy(obj)
        mutate(z)
        try:
            test(z)
        except ValueError as e:
            require(why in str(e), str(e))
            count += 1
            return
        raise RuntimeError("unexpected success: " + why)

    def leaf(z):
        return z[3][0][2][0]

    def entries(z):
        return leaf(z)[2][0][1]

    def with_product(z):
        return next(e for e in entries(z) if e[0])

    def duplicate(z):
        p = with_product(z)[0]
        p.append(p[0])

    def change(z):
        t = with_product(z)[1]
        t[-1][-1] += 1

    def reuse(z):
        E = with_product(z)
        a, b = E[0][0]
        h = next(k for k, t in enumerate(leaf(z)[0]) if t and k > b)
        E[0][0] = [a, h]

    attempt(grp, a, lambda z: entries(z).pop(), "shorter")
    attempt(grp, a, lambda z: leaf(z)[2].clear(), "incomplete")
    attempt(grp, a, lambda z: entries(z)[0][1].clear(), "empty relation")
    attempt(grp, a, lambda z: with_product(z)[1][-1].__setitem__(2, False), "triple")
    attempt(grp, a, duplicate, "reused product")
    attempt(grp, a, change, "product coefficients")
    attempt(grp, a, reuse, "degree")
    attempt(parts, [(0, 1), (1, 2)], lambda z: z.append((2, 0)), "odd cycle")
    attempt(sq, b, lambda z: z[3].pop(), "ray list")
    attempt(sq, b, lambda z: z[3][0].__setitem__(0, z[3][0][0] + 1), "ray list")

    def polys(z):
        return next(t for _, t in z[4] if t)

    attempt(sq, b, lambda z: polys(z).clear(), "missing square")
    attempt(sq, b, lambda z: polys(z)[0].__setitem__(1, 0), "square scale")
    attempt(sq, b, lambda z: polys(z)[0][2][0].__setitem__(0, -1), "square weight")
    attempt(sq, b, lambda z: polys(z)[0][2].pop(), "polynomial remainder")
    print("extension corruptions rejected", count)


if __name__ == "__main__":
    tests()
