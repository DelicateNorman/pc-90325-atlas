"""Alternative cell, cofactor and polynomial checks for the derivative proof."""

from collections import defaultdict
from itertools import combinations
from math import prod
from flint import fmpz_mat, fmpz_mpoly_ctx
import directions as main
from directions import cv, require
from audit import polar


def boundaries(C, cells):
    A = [[int(k in v) for k in range(12)] for v in C]
    require(fmpz_mat(A).rank() == 6, "ambient dimension")
    basis = next(
        s
        for s in combinations(range(12), 6)
        if fmpz_mat([[row[j] for j in s] for row in A]).rank() == 6
    )

    def vol(p):
        return int(fmpz_mat([[A[j][l0] for l0 in basis] for j in p]).det())

    faces = defaultdict(list)
    for cell in cells:
        for v in cell:
            edge = tuple(sorted(set(cell) - {v}))
            d = vol(edge + (v,))
            require(d != 0, "cell rank")
            faces[edge].append(d)
    count = 0
    for facet, dets in faces.items():
        if any(not any(A[j][e] for j in facet) for e in range(12)):
            continue
        require(min(dets) < 0 < max(dets), "interior facet")
        count += 1
    return len(faces), count


def det(A, unit, zero):
    # Dual number determinant, with signs tracked by the column subset.
    X = {0: (unit, zero)}
    for row in A:
        W = {}
        for mask, (p, q) in X.items():
            for i, (a, b) in enumerate(row):
                if mask >> i & 1 or (not a and not b):
                    continue
                s = mask | (1 << i)
                sign = (-1) ** ((mask >> (i + 1)).bit_count())
                y, z = W.get(s, (zero, zero))
                W[s] = (y + sign * p * a, z + sign * (p * b + q * a))
        X = W
    return X[63][1]


def original(g, C, s, path, terms):
    ring = fmpz_mpoly_ctx.get(tuple("abcdef"))
    x = dict(zip(s, ring.gens()))
    z = ring.constant(0)
    h = {i: z for i in s}
    for i, u, c in terms:
        h[i] = h[i] + c * prod(x[j] for j in u)
    require(path == [], "subdivision")
    q = [sum(x[i] for i in s if e in C[i]) for e in range(12)]
    b = [sum(h[i] for i in s if e in C[i]) for e in range(12)]
    free = [j for j, (v, w) in enumerate(g) if w > min(k for a, k in g if a == v)]
    rows = []
    for root in range(7):
        group = []
        for e in [-1] + free:
            L = [[(z, z) for v in range(7)] for u in range(7)]
            for i, (v, w) in enumerate(g):
                a, c = L[v][v]
                y = 1 + int(e == i)
                L[v][v] = a + y * q[i], c + y * b[i]
                L[v][w] = -y * q[i], -y * b[i]
            P = [r[:root] + r[root + 1 :] for r in L[:root] + L[root + 1 :]]
            t = det(P, ring.constant(1), z)
            group.append(t if e == -1 else t - group[0])
        rows.append(group)
    require(all(r[0] == rows[0][0] for r in rows), "cofactor masses")
    Y = [rows[0][0]] + [a - b for r in rows[1:] for a, b in zip(r[1:], rows[0][1:])]
    return [p.to_dict() for p in Y]


def run():
    data = cv.read()
    for name, (C, L, charts) in main.read().items():
        tag, _, scores, *_ = data[name]
        g = cv.arcs(tag)
        V = cv.strict(cv.encode(g), scores)
        points = sum(polar(V, (a[0], a[1:]), W) for a, W in L)
        G = fmpz_mat([[1, *v] for v in V] + [row for row, w in L])
        cells = {tuple(s) for s, *_ in charts}
        facets = boundaries(C, cells)
        count = 0
        for s, path, terms, cert in charts:
            Y = original(g, C, s, path, terms)
            keys = set().union(*Y)
            require(len(cert) == len(keys), "terms")
            mat = []
            ordered = []
            for key, d, W in cert:
                m = tuple(key.count(j) for j in s)
                require(m in keys, "coefficient")
                keys.remove(m)
                a = [0] * G.nrows()
                for j, c in W:
                    a[j] += c
                mat.append(a)
                ordered.append([d * p.get(m, 0) for p in Y])
            require(fmpz_mat(mat) * G == fmpz_mat(ordered), "polynomial")
            count += len(cert)
        print(name, *facets, points, count, flush=True)


if __name__ == "__main__":
    run()
