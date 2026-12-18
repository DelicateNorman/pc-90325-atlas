"""Exact verification of the local cones and both rate tests (Python 3.10+)."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, isqrt, lcm


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def atoms():
    for a, b, g, h in product(range(2), repeat=4):
        R, T, Z, cycle = (int(n == a * 2 + b) for n in range(4))
        for c, d in product(range(2), repeat=2):
            if (T or cycle) and not (c if g else d):
                continue
            if Z and (c if h else d):
                continue
            if R and not (c if g else d) and (c if h else d):
                continue
            row = [R, T, Z, cycle, (R + T) * g, (Z + cycle) * g, R * h, Z * h]
            for mark, left, k in [(c, g, h), (d, 1 - g, 1 - h)]:
                row.extend(
                    [
                        (R + T) * mark,
                        (T + Z + cycle) * mark,
                        (1 - mark) * (1 - left),
                        R * mark * (1 - k),
                    ]
                )
            yield tuple(row + [Z * g, Z * c, Z * d])


def rows(box):
    if not box:
        return sorted({x[:16] for x in atoms()})
    return sorted(set(atoms())) + [
        tuple(int(i == j) for i in range(19)) for j in (17, 18)
    ]


def prim(v):
    g = gcd(*v)
    require(g, "zero")
    return tuple(int(x // g) for x in v)


def dot(v, w):
    return sum(x * y for x, y in zip(v, w, strict=True))


def start(A):
    # Insert independent rows and keep an inverse in the column operations.
    d = len(A[0])
    B = [tuple(Fraction(i == j) for j in range(d)) for i in range(d)]
    used = []
    for idx, row in enumerate(A):
        p = len(used)
        s = [dot(v, row) for v in B]
        k = next((j for j in range(p, d) if s[j]), None)
        if k is None:
            continue
        z = tuple(x / s[k] for x in B[k])
        B = [tuple(a - y * b for a, b in zip(v, z)) for v, y in zip(B, s)]
        B[k], B[p] = B[p], z
        used.append(idx)
        if len(used) == d:
            break
    require(len(used) == d, "rank")

    return used, [
        prim([int(x * lcm(*(t.denominator for t in v))) for x in v]) for v in B
    ]


def facets(A):
    used, P = start(A)
    rest = set(range(len(A))) - set(used)
    d = len(P)
    while rest:

        def cost(j):
            z = [dot(x, A[j]) for x in P]
            return sum(x < 0 for x in z) * sum(x > 0 for x in z), j

        k = min(rest, key=cost)
        rest.remove(k)
        vals = [dot(x, A[k]) for x in P]
        new = {x for x, s in zip(P, vals) if s >= 0}
        if min(vals) < 0:
            hits = [sum(1 << j for j in used if dot(x, A[j])) for x in P]
            for i, a in enumerate(vals):
                if a >= 0:
                    continue
                for j, b in enumerate(vals):
                    if b <= 0:
                        continue
                    union = hits[i] | hits[j]
                    if len(used) - union.bit_count() < d - 2:
                        continue
                    if any(
                        h & union == h for m, h in enumerate(hits) if m != i and m != j
                    ):
                        continue
                    new.add(prim([b * x - a * y for x, y in zip(P[i], P[j])]))
        used.append(k)
        P = sorted(new)
    require(all(dot(x, u) >= 0 for x in P for u in A), "dual")
    return P


class Poly(dict):
    def __init__(self, v):
        super().__init__({(0, 0, 0, 0): v} if isinstance(v, int) else v)

    def __add__(self, v):
        r = Poly(self)
        for k, y in Poly(v).items():
            r[k] = r.get(k, 0) + y
        return r

    __radd__ = __add__

    def __sub__(self, v):
        return self + (-1) * v

    def __rsub__(self, v):
        return v + (-1) * self

    def __mul__(self, v):
        r = Poly({})
        for m, a in self.items():
            for n, b in Poly(v).items():
                k = tuple(x + y for x, y in zip(m, n))
                r[k] = r.get(k, 0) + a * b
        return r

    __rmul__ = __mul__


X, Y, U, V = [Poly({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]


def single():
    a, b, c, d, z = X * Y + U, Y, X, 1, V
    f, g, h, i = a + b, c + d, a + c, b + d
    R, T = g * (1 + z), f * z
    Z, cycle = z * R, z * T
    G = f * g * h * i
    return [
        R * G,
        T * G,
        Z * G,
        cycle * G,
        (R + T) * a * g * h * i,
        (Z + cycle) * a * g * h * i,
        R * c * f * h * i,
        Z * c * f * h * i,
        (R + T) * a * f * g * i,
        (T + Z + cycle) * a * f * g * i,
        (R + T + Z + cycle) * c * b * g * i,
        R * a * d * f * i,
        (R + T) * b * f * g * h,
        (T + Z + cycle) * b * f * g * h,
        (R + T + Z + cycle) * d * a * g * h,
        R * b * c * f * h,
    ]


def box_vector():
    # t=X, z=Y. Put the unknown w equal to zero for the constant part.
    r, s, h = U + V, U, 1 + U + V
    A, B = X * (1 + Y), Y
    P, Q = A * r + B * s, A + B * (1 + V)
    G = h * P * Q
    v = [
        G,
        X * G,
        Y * G,
        X * Y * G,
        (1 + X) * (1 + Y) * r * P * Q,
        Poly(0),
        s * P * Q,
        Y * s * P * Q,
        (1 + X) * A * r * h * Q,
        (A + B) * A * r * h * Q,
        (1 + X) * (1 + Y) * B * s * Q,
        A * r * (1 + V) * Q,
        (1 + X) * A * h * P,
        (A + B) * A * h * P,
        (1 + X) * (1 + Y) * B * (1 + V) * r * P,
        A * s * P,
    ]
    return v + [Poly(0), v[9] - A * r * P * Q, v[13] - A * P * Q]


def clear_box(v, lo, hi):
    # Multiply after t=(lo+hi*x)/(1+x), z=2y/(1+y).
    out = Poly({})
    for (i, j, k, left), a in v.items():
        require(i <= 4 and j <= 3, "degree")
        for h in range(i + 1):
            c = a * comb(i, h) * lo ** (i - h) * hi**h * 2**j
            if not c:
                continue
            for b in range(5 - i):
                for d in range(4 - j):
                    key = (h + b, j + d, k, left)
                    out[key] = out.get(key, 0) + c * comb(4 - i, b) * comb(3 - j, d)
    return out


def cover(row):
    if min(row.values()) >= 0:
        return 0
    count = 0
    for m in sorted(row):
        if row[m] >= 0:
            continue
        pairs = []
        for i, a in row.items():
            if a <= 0:
                continue
            j = tuple(2 * x - y for x, y in zip(m, i))
            if i < j and row.get(j, 0) > 0:
                pairs.append((a * row[j], i, j))
        for _, i, j in sorted(pairs, reverse=True):
            b = min(-row[m], isqrt(4 * row[i] * row[j]))
            if not b:
                break
            a = (b * b + 4 * row[j] - 1) // (4 * row[j])
            c = (b * b + 4 * a - 1) // (4 * a)
            require(
                4 * a * c >= b * b and 0 < a <= row[i] and 0 < c <= row[j], "square"
            )
            row[i] -= a
            row[j] -= c
            row[m] += b
            count += 1
    require(min(row.values()) >= 0, "negative remainder")
    return count


def test_box(F, lo, hi):
    vectors = box_vector()
    data = [clear_box(x, lo, hi) for x in vectors]
    shifted = [clear_box(x * X, lo, hi) for x in vectors]
    pos, neg = [], []
    tally = Counter()
    for f in F:
        k = f[5] - f[4]
        n = k + f[16]
        require((n + lo * k) * (n + hi * k) >= 0, "sign")
        val = dot(f, data)
        y = 2 * n + (lo + hi) * k
        if y == 0:
            require(n == k == 0, "zero slope")
            tally[cover(val)] += 1
        else:
            (pos if y > 0 else neg).append((n, k, val, dot(f, shifted)))
    for (a, b, u, v), (c, d, x, y) in product(pos, neg):
        row = {
            k: a * x.get(k, 0) + b * y.get(k, 0) - c * u.get(k, 0) - d * v.get(k, 0)
            for k in x.keys() | y.keys() | u.keys() | v.keys()
        }
        tally[cover(row)] += 1
    require((len(pos), len(neg), sum(tally.values())) == (81, 81, 6612), "pair count")
    return tally


def run():
    for box in (False, True):
        A = rows(box)
        F = facets(A)
        print("rows, dimension, facets:", len(A), len(A[0]), len(F), flush=True)
        require(
            (len(A), len(A[0]), len(F)) == ((32, 19, 213) if box else (30, 16, 188)),
            "inventory",
        )
        if box:
            for i in (0, 1):
                print(
                    "box",
                    i,
                    "to",
                    i + 1,
                    sorted(test_box(F, i, i + 1).items()),
                    flush=True,
                )
        else:
            u = single()
            print(
                "one group",
                sorted(Counter(cover(dot(f, u)) for f in F).items()),
                flush=True,
            )


if __name__ == "__main__":
    run()
