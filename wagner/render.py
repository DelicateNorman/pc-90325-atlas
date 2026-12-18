"""Build the paper, drawing the last-page diagrams from the checked arc lists."""

from pathlib import Path
from subprocess import run

rim = (0, 2, 6, 5, 1, 4, 7, 3)
rows = [
    s.split()
    for s in Path("check_output.txt").read_text().splitlines()
    if len(s.split()) == 13 and s[:3].isdigit()
]
assert [int(r[0]) for r in rows] == [531, 533, 535, 548, 554, 557]


def one(row):
    tag, *arcs = row
    out = [
        r"\begin{tikzpicture}[>=Stealth, every node/.style={font=\sffamily\bfseries}]"
    ]
    for j, x in enumerate(rim):
        out.append(
            rf"\node[circle,minimum size=5.7mm,inner sep=0pt,fill=navy,text=white] (v{x}) at ({112.5 - 45 * j}:1.96cm) {{{x}}};"
        )
    for edge in arcs:
        x, y = map(int, edge)
        d = (rim.index(x) - rim.index(y)) % 8
        assert d in (1, 7, 4)
        color = "navy" if d != 4 else "pine"
        out.append(
            rf"\draw[{color},line width=1.1pt,-{{Stealth[length=2.8mm,width=2mm]}},shorten >=1pt,shorten <=1pt] (v{x}) -- (v{y});"
        )
    out.append(rf"\node[anchor=west,text=pine] at (-3.08,1.65) {{{tag}}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


picture = r"\begin{center}" + "\n" + r"\begin{tabular}{@{}cc@{}}" + "\n"
for i in (0, 2, 4):
    picture += one(rows[i]) + " & " + one(rows[i + 1]) + r"\\[4mm]" + "\n"
picture += r"\end{tabular}\end{center}"
paper = Path("proof.md").read_text().replace("<!-- graphs -->", picture)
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
