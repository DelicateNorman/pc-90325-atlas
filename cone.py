"""Dual rays in the span of the score lifts. Only exact integers."""

from math import gcd
from cases import require


def primitive(v):
    g = gcd(*v)
    return tuple(x // g for x in v) if g else tuple(v)


def lin(x, a, y, b):
    return primitive(tuple(a * u + b * v for u, v in zip(x, y, strict=True)))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def reduce(v, rows):
    for j, row in rows.items():
        if v[j]:
            v = lin(v, row[j], row, -v[j])
    return v


def basis(U):
    rows = {}
    ids = []
    for i, r in enumerate(U):
        v = reduce(r, rows)
        if any(v):
            k = next(k for k, x in enumerate(v) if x)
            rows[k] = v
            ids.append(i)
    return rows, ids


def dual(U):
    rows, ids = basis(U)
    # Start with coordinate vectors at pivot columns. At each step make
    # one into the next dual axis, annihilating this constraint on all others.
    axes = [tuple(int(i == j) for i in range(21)) for j in rows]
    for k, i in enumerate(ids):
        w = U[i]
        pivot = next(j for j in range(k, len(axes)) if dot(w, axes[j]))
        axes[k], axes[pivot] = axes[pivot], axes[k]
        a = dot(w, axes[k])
        if a < 0:
            axes[k] = tuple(-x for x in axes[k])
            a = -a
        for j, r in enumerate(axes):
            if j != k:
                axes[j] = lin(r, a, axes[k], -dot(r, w))
    return rows, ids, axes


def rays(U, order=None):
    rows, ids, F = dual(U)
    # Lifts U are taken in the span they generate. On that span each
    # linear functional has a unique representative on pivot coordinates.
    for i in range(len(U)) if order is None else order:
        if i in ids:
            continue
        ids.append(i)
        w = U[i]
        high = []
        low = []
        new = set()
        for f in F:
            a = dot(f, w)
            if a >= 0:
                new.add(f)
            if a > 0:
                high.append((a, f))
            if a < 0:
                low.append((a, f))
        if not low:
            continue
        # Intersect with one halfspace by keeping ALL crossing pairs.
        for a, f in high:
            for b, g in low:
                new.add(lin(f, -b, g, a))
        # A non-extreme ray has strictly fewer tight constraints than
        # some extreme ray. Keep inclusion-maximal sets of tight constraints.
        tight = {}
        for f in new:
            mask = sum(1 << k for k in ids if dot(f, U[k]) == 0)
            tight.setdefault(mask, []).append(f)
        keep = {}
        for m in sorted(tight, key=int.bit_count, reverse=True):
            if not any(m & n == m for n in keep):
                require(len(tight[m]) == 1, "face dimension")
                keep[m] = tight[m][0]
        F = list(keep.values())
    return rows, set(F)
