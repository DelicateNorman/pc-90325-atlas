"""Negative controls, including mutations that pass shape checks."""

from copy import deepcopy
from verify import inputs, check
from cases import require


def tests():
    data = {r[0]: r for r in inputs()}
    caught = 0

    def reject(i, change, why):
        nonlocal caught
        r = deepcopy(data[i])
        change(r)
        try:
            check(r)
        except ValueError as err:
            require(why in str(err), str(err))
            caught += 1
            return
        raise RuntimeError(why)

    reject(2, lambda r: r.__setitem__(1, r[1][::-1]), "arcs")
    reject(2, lambda r: r[2].__setitem__(0, [0] * 4), "tie")
    reject(2, lambda r: r[3].pop(), "cover")
    reject(2, lambda r: r[3][0][0].append(6), "cycle set")
    reject(30, lambda r: r[3][0][1].pop(), "unpack")
    reject(30, lambda r: r[3][0][1].__setitem__(2, 2), "split")
    reject(48, lambda r: r[3][0][1][1].clear(), "cycle set")
    reject(48, lambda r: r[3][0][1].clear(), "target count")
    reject(2, lambda r: r[4].pop(), "target count")
    reject(2, lambda r: r[4][0].clear(), "empty witness")
    reject(2, lambda r: r[4].reverse(), "identity")
    reject(2, lambda r: r[4][0][0].__setitem__(-1, -1), "term")
    reject(2, lambda r: r[4][0][0].__setitem__(-1, True), "term")
    reject(2, lambda r: r[4][0][0].__setitem__(0, -1), "vertex index")

    def perturb(r, arity):
        t = next(t for t in r[4] if len(t) > 1 and len(t[0]) == arity)
        t[0][-1] += 1

    reject(2, lambda r: perturb(r, 2), "identity")
    reject(9, lambda r: perturb(r, 3), "identity")
    print("corruptions rejected", caught)


if __name__ == "__main__":
    tests()
