"""Build the paper and diagrams using the rank-five census."""

from pathlib import Path
from subprocess import run

rim = (0, 2, 6, 5, 1, 4, 7, 3)
graphs = {
    int(i): arcs.split()
    for i, n, arcs, kind in (
        line.split(" | ")
        for line in Path("../rank5/index.txt").read_text().splitlines()[1:]
    )
}
rows = [[str(i)] + graphs[i] for i in [535, 548, 554, 557]]
common = set(graphs[538]) - {"02", "14"}
assert len(common) == 10 and common == set(graphs[556]) - {"02", "41"}
lines = [
    r"\begin{center}\begin{tikzpicture}[>=Stealth, every node/.style={font=\sffamily\bfseries}]"
]
for k, r in enumerate(("0374", "1562")):
    for col, v in enumerate(r):
        lines.append(
            rf"\node[circle,minimum size=6.2mm,inner sep=0pt,fill=navy,text=white] (v{v}) at ({col * 2.7},{-k * 1.65}) {{{v}}};"
        )
for x, y in sorted(common):
    lines.append(
        rf"\draw[pine,line width=1.25pt,-{{Stealth[length=3mm,width=2.2mm]}},shorten >=1pt,shorten <=1pt] (v{x}) -- (v{y});"
    )
lines.append(r"\end{tikzpicture}\end{center}")
strip = "\n".join(lines)


def one(row):
    tag, *arcs = row
    out = [
        r"\begin{tikzpicture}[>=Stealth, every node/.style={font=\sffamily\bfseries}]"
    ]
    for j, x in enumerate(rim):
        out.append(
            rf"\node[circle,minimum size=5.7mm,inner sep=0pt,fill=navy,text=white] (v{x}) at ({112.5 - 45 * j}:1.70cm) {{{x}}};"
        )
    for edge in arcs:
        x, y = map(int, edge)
        d = (rim.index(x) - rim.index(y)) % 8
        assert d in (1, 7, 4)
        color = "navy" if d != 4 else "pine"
        out.append(
            rf"\draw[{color},line width=1.1pt,-{{Stealth[length=2.8mm,width=2mm]}},shorten >=1pt,shorten <=1pt] (v{x}) -- (v{y});"
        )
    out.append(rf"\node[anchor=west,text=pine] at (-2.94,1.46) {{{tag}}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


picture = r"\begin{center}" + "\n" + r"\begin{tabular}{@{}cc@{}}" + "\n"
for i in (0, 2):
    picture += one(rows[i]) + " & " + one(rows[i + 1]) + r"\\[4mm]" + "\n"
picture += r"\end{tabular}\end{center}"
paper = (
    Path("proof.md")
    .read_text()
    .replace("<!-- strip -->", strip)
    .replace("<!-- remaining -->", picture)
)
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "../rank5/layout.tex",
        "-V",
        "header-includes=\\usepackage{tikz}\\usetikzlibrary{arrows.meta}",
        "-V",
        "geometry:margin=20mm",
        "-V",
        "papersize:b5",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input=paper,
    text=True,
    check=True,
)
