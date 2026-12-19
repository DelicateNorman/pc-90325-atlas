"""The two ordered subset cuts and a one-sided bound. Python 3.10+."""

from itertools import product, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coupling"))
from paired import add, pair, trim, cross, old, require  # noqa: E402


def rows(sign, order, low_ratio, z):
    A = set()
    for event in range(4):
        R, T, Z, H = (int(event == j) for j in range(4))
        for u, v, c, d in product((0, 1), repeat=4):
            f = c if u else d
            g = c if v else d
            if ((T or H) and not f) or (Z and g) or (R and not f and g):
                continue
            row = [R, T, Z, H, (R + T) * u, (Z + H) * u, R * v, Z * v]
            for mark, left, right in [(c, u, v), (d, 1 - u, 1 - v)]:
                row.extend(
                    [
                        (R + T) * mark,
                        (T + Z + H) * mark,
                        (1 - mark) * (1 - left),
                        R * mark * (1 - right),
                    ]
                )
            value = T - (1 + z) * H if low_ratio else (1 + z) * T - H
            bits = (1 - c, 1 - d, c + d - 1)
            first, second, _ = order
            cap = [
                sign * Z * u,
                value * bits[first],
                value * (bits[first] + bits[second]),
            ]
            for low in range(1 + Z):
                A.add(tuple(row + [low, low * u, low * v] + cap))
    A.update(tuple(-int(j == i) for j in range(22)) for i in range(19, 22))
    return sorted(A)


def init(sign, order, low_ratio):
    A = rows(sign, order, low_ratio, 0)
    B = rows(sign, order, low_ratio, 1)
    require(len(A) == len(B) == 41, "atoms")

    def line(r, s):
        return tuple(trim([i, j - i]) for i, j in zip(r, s, strict=True))

    W = [[(i, a) for i, a in enumerate(line(x, y)) if a] for x, y in zip(A, B)]
    u, P = old.start(A)
    v, Q = old.start(B)
    require(u == v, "basis")
    rays = [line(x, y) for x, y in zip(P, Q)]
    for i, w in enumerate(rays):
        require(
            all(pair(w, W[k]) == ((1,) if i == j else ()) for j, k in enumerate(u)),
            "inverse",
        )
    return W, u, rays


def facets(sign, order, low_ratio):
    A, used, P = init(sign, order, low_ratio)
    rest = set(range(41)) - set(used)
    # Integer masks recording incidences with rows already inserted.
    zeros = [sum(1 << k for k in used if k != j) for j in used]
    sizes = []
    while rest:

        def cost(k):
            vals = [pair(x, A[k]) for x in P]
            if any(v and min(v) < 0 < max(v) for v in vals):
                return (10**15, k)
            s = [sum(v) for v in vals]
            return sum(a > 0 for a in s) * sum(a < 0 for a in s), k

        k = min(rest, key=cost)
        rest.remove(k)
        vals = [pair(x, A[k]) for x in P]
        require(all(not v or min(v) >= 0 or max(v) <= 0 for v in vals), "uniform signs")
        nxt = [x for x, v in zip(P, vals) if sum(v) >= 0]
        masks = [s | ((not v) << k) for s, v in zip(zeros, vals) if sum(v) >= 0]
        negative = [(i, v) for i, v in enumerate(vals) if sum(v) < 0]
        positive = [(i, v) for i, v in enumerate(vals) if sum(v) > 0]
        flags = {
            h: sum(1 << j for j, s in enumerate(zeros) if s >> h & 1) for h in used
        }
        for i, a in negative:
            for j, b in positive:
                u = zeros[i] & zeros[j]
                if u.bit_count() < 20:
                    continue
                hit = -1
                while u:
                    e = u & -u
                    hit &= flags[e.bit_length() - 1]
                    u -= e
                if hit.bit_count() == 2:
                    nxt.append(cross(P[i], P[j], a, b))
                    masks.append((zeros[i] & zeros[j]) | (1 << k))
        used.append(k)
        P, zeros = nxt, masks
        sizes.append(len(P))
    require(len(P) == len(set(P)) > 0, "ray count")
    for ray, m in zip(P, zeros):
        for i, row in enumerate(A):
            p = pair(ray, row)
            require((not p) == bool(m >> i & 1) and (not p or min(p) >= 0), "incidence")
    require(sorted(used) == list(range(41)), "coverage")
    return P


def reductions(low_ratio):
    counts = []
    data = {}
    for order in permutations(range(3)):
        for sign in (1, -1):
            rays = facets(sign, order, low_ratio)
            counts.append(len(rays))
            for f in rays:
                key = (sign if f[19] else 0, f[:20] + (add(*f[20:]),))
                data[key] = None
    print("lower" if low_ratio else "upper", counts, sum(counts), len(data), flush=True)
    require(len(data) == (4855 if low_ratio else 4823), "tests")
    return data


if __name__ == "__main__":
    for low in [False, True]:
        reductions(low)
