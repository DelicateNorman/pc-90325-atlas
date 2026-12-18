"""Independently reconstruct the six-state criterion via cofactors and slacks."""

from collections import Counter
from itertools import product, permutations
from pathlib import Path
import sys
import sympy as sp
import six as small
from six import require

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "wagner"))
import auditw  # noqa: E402


def full():
    options = []
    for r in "012345":
        rows = []
        for t in product(
            *[[e for e in small.ARCS if e[0] == a] for a in "012345" if a != r]
        ):
            R = {r}
            for _ in range(5):
                R.update([a for a, b in t if b in R])
            if len(R) == 6:
                rows.append(tuple(int(e in t) for e in small.ARCS))
        options.append(rows)
    families = [(1,) + sum(t, ()) for t in product(*options)]

    def code(t):
        return tuple(sum(t[k::9]) for k in range(1, 10))

    c = Counter(map(code, families))
    return sorted(t for t in families if c[code(t)] == 1)


def cofactors():
    a, b, c, d = sp.symbols("a b c d")
    q = [a + d, b, a + b + c + d, c + d, a, d, b + c + d, a + b + d, c]
    L = sp.zeros(6, 6)
    for (u, w), r in zip(small.ARCS, q):
        i, j = int(u), int(w)
        L[i, i] += r
        L[i, j] -= r
    require(L.T * sp.ones(6, 1) == sp.zeros(6, 1), "cycle balance")
    raw = []
    for r in range(6):
        V = [i for i in range(6) if i != r]
        R = L.extract(V, V)
        Z = R.det(method="domain-ge")
        if r == 0:
            raw.append(Z)
        require(sp.expand(Z - raw[0]) == 0, "partition")
        # Derivative in an individual arc direction (not along the circulation cone).
        J = R.adjugate(method="berkowitz")
        for (u, w), v in zip(small.ARCS, q):
            i, j = int(u), int(w)
            if i == r:
                raw.append(0)
            else:
                s = V.index(i)
                raw.append(v * (J[s, s] - (0 if j == r else J[V.index(j), s])))
    X = [sp.Poly(g, a, b, c, d) for g in raw]
    N = small.coefficients([list(small.group(r)) for r in "012345"])
    exponents = set().union(*(poly.as_dict() for poly in X))
    require(len(exponents) == len(N), "count")
    for m in exponents:
        key = tuple(i for i, k in enumerate(m) for t in range(k))
        require(N[key] == [g.coeff_monomial(m) for g in X], "derivative")
    val = sp.factor(raw[0] - raw[11] + raw[20] - raw[27] + raw[9] - raw[42] + raw[6])
    threshold = (a + d) * (a * b + d**2) + b * d**2 - c * (a * b - d * (a + d))
    require(sp.expand(val - d * (a + b + c + d) * threshold) == 0, "criterion")
    # a=d=1, b=8 gives the threshold c=13/3.
    samples = []
    for C in [4, sp.Rational(13, 3), 8]:
        x = {a: 1, b: 8, c: C, d: 1}
        samples.append(sp.cancel(val.subs(x) / raw[0].subs(x)))
    require(
        samples[0] > 0 and samples[1] == 0 and samples[2] == -sp.Rational(11, 1530),
        "boundary",
    )
    print("cofactor entries", len(raw) - 1, "monomials", len(N), "sign tests", samples)


def masks():
    def graph(tags):
        return {
            (a, b) if m >> a & 1 else (b, a)
            for b, m in enumerate(tags, 3)
            for a in range(3)
        }

    arcs = [tuple(map(int, e)) for e in small.ARCS]
    orbit = {frozenset((p[i], p[j]) for i, j in arcs) for p in permutations(range(6))}
    require(frozenset(graph([1, 5, 6])) in orbit, "swap")
    n = 0
    for t in range(1, 64):
        L = [i for i in range(1, 7) if t >> (i - 1) & 1]
        a = {i for i in (1, 2, 4) if i in L}
        b = {i for i in (1, 2, 4) if 7 - i in L}
        if not any(i != j for i in a for j in b):
            continue
        if any(all(w & z for w in L) or not any(w & z for w in L) for z in (1, 2, 4)):
            continue
        require(any(frozenset(graph(h)) in orbit for h in permutations(L, 3)), "triple")
        n += 1
    print("distinct-type supports checked", n)


if __name__ == "__main__":
    U = full()
    rows, H = small.cone.rays(U)
    S = {auditw.normalize([small.cone.dot(f, t) for t in U]) for f in H}
    require(S == auditw.slack_rays(U) and len(S) == 23, "rays")
    print("full totals unique", len(U), "dual slacks", len(S))
    cofactors()
    masks()
