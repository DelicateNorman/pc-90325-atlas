"""Optional: compare with the checks.txt at Titov's pinned commit."""

from hashlib import sha256
from pathlib import Path
from sys import argv
from collections import Counter
from cases import graphs, require, thin, enc
from verify import inputs, baseline
from extension import records, strong_records


def compare(path):
    b = Path(path).read_bytes()
    require(
        sha256(b).hexdigest()
        == "049ab6f883bf254af44d6b848c1ae80c7f3ab71c80407dcf8d606e9ed24c5674",
        "source version",
    )
    rows = [
        line.split()
        for line in b.decode().splitlines()
        if line.split() and line.split()[0].isdigit()
    ]
    require(len(rows) == 200, "table size")
    prev = baseline()
    fresh = {r[0] for r in inputs()} - prev
    fresh.update(r[0] for r in records() + strong_records())
    require(len(fresh) == 100, "all previously unresolved")
    for i, (g, row) in enumerate(zip(graphs(), rows, strict=True)):
        require(i == int(row[0]) and enc(g) == " ".join(row[1:11]), "graph order")
        require(
            (i in prev) == (row[11] == "M") and bool(thin(g)) == ("D" in row[11]),
            "group",
        )
        if i in fresh:
            require(row[11] == "?", "overlap")
            require(
                sum(v > 1 for v in Counter(a for a, b in g).values()) > 2,
                "branch count",
            )
            for r in range(6):
                h = [e for e in g if r not in e]
                require({a for a, b in h} & {b for a, b in h}, "two layers")
    print(
        "comparison",
        dict(sorted(Counter(row[11] for row in rows).items())),
        "additional",
        len(fresh),
    )


if __name__ == "__main__":
    compare(argv[1])
