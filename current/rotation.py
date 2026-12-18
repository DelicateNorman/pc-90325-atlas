"""Independent original-graph product check and certificate controls."""

from pathlib import Path
from math import prod
import json
from flint import fmpz_mpoly_ctx
from draw import trees
import triangle as main
from verify import require


def graph():
    ctx = fmpz_mpoly_ctx.get(("a", "b", "c", "d", "e", "f", "g"))
    u = ctx.gens()
    d = [1 + u[i] + u[i + 3] for i in range(3)]
    L = prod(d)
    rates = []
    E = []
    for i in range(3):
        for side in range(2):
            m = (i + side + 1) % 3
            a = u[i + 3] if side == 0 else 0
            r = [u[i] + a, 1 + u[i + 3] - a]
            for j in (0, 1):
                E.append((m, 3 + 2 * i + j))
                rates.append((3 + u[6] if side == 0 else 1) * r[j] * (L // d[i]))
    for h in range(6):
        E.append((3 + h, h // 2))
        rates.append(ctx.constant(1))
    f = [
        (rates[4 * i + j] + rates[4 * i + j + 2]) // (L // d[i])
        for i in range(3)
        for j in (0, 1)
    ]
    return rates, [list(trees(E, 9, l0)) for l0 in range(9)], f, L, d


def actual(T, rates, f, L, d):
    C = main.polys()

    def lift(key):
        return sum(int(x) * 16**i for i, x in enumerate(key))

    def poly(z):
        return {lift(k): int(v) for k, v in z.to_dict().items()}

    for r, row in enumerate(T):
        wt = [prod(rates[j] for j in t) for t in row]
        S = sum(wt)
        omit = r - 3
        factor = prod(y for k, y in enumerate(f) if k != omit)
        divisor = L if r < 3 else L * (L // d[omit // 2])
        for j in range(-1, 12):
            p = S if j < 0 else sum((w for t, w in zip(row, wt) if j in t), 0 * S)
            t, z = divmod(p, divisor)
            require(not z, "exact factor")
            target = C[0] if j < 0 else C[1 + 12 * r + j]
            require(poly(t * factor) == target, "tree sum")
    print("direct tree products: 9 masses, 108 polynomials")


def rotated(T, scores):
    F = main.winners(scores)
    for n, sc0 in enumerate(scores):
        for h in (0, 1, 2):
            sc = sc0[-4 * h :] + sc0[: -4 * h] + [0] * 6 if h else sc0 + [0] * 6
            obs = {0}
            for root, row in enumerate(T):
                pairs = sorted((sum(sc[i] for i in t), t) for t in row)
                require(pairs[-1][0] > pairs[-2][0], "strict score")
                obs.update(1 + 12 * root + i for i in pairs[-1][1] if i < 12)
            require(obs == {main.rotate(j, h) for j in F[n]}, "orientation")
    print("independent rotated maxima", len(F) * 27)


def reject(scores, records):
    F = main.winners(scores)
    C = main.polys()
    trials = 0
    for m, b, row in records:
        if len(row) < 2 or row[0][1] < 2:
            continue
        a, x = row[0]
        j, y = row[1]
        if F[a] == F[j]:
            continue
        modified = [[a, x - 1], [j, y + 1]] + row[2:]
        try:
            main.check(C, F, [(m, b, modified)])
        except ValueError as e:
            require(str(e) == "coefficient", "unexpected error")
            trials += 1
        if trials == 100:
            break
    require(trials == 100, "mutation")
    print("mass transfers rejected", trials)


if __name__ == "__main__":
    rates, T, f, L, d = graph()
    scores, records = json.loads(Path(__file__).with_name("triangle.json").read_text())
    actual(T, rates, f, L, d)
    rotated(T, scores)
    reject(scores, records)
