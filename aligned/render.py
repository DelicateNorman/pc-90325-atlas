"""Render both graphs and the note with TikZ, pdfLaTeX and Pandoc."""

from pathlib import Path
from subprocess import run
import six as small
import verify


def picture(coords, arcs):
    out = [r"\begin{tikzpicture}[every node/.style={font=\sffamily\bfseries}]"]
    for i, c in enumerate(coords):
        color = "navy" if i < 3 else "pine"
        out.append(
            rf"\node[circle,minimum size=5.4mm,fill={color},text=white,inner sep=0pt] (v{i}) at ({c}) {{{i}}};"
        )
    for a, b in arcs:
        path = "--"
        if len(arcs) == 12 and b == "0":
            path = "to[bend right=40]" if a == "5" else "to[bend left=40]"
        out.append(
            rf"\draw[navy,line width=0.93pt,-{{Stealth[length=2.3mm,width=1.7mm]}},shorten >=1pt,shorten <=1pt] (v{a}) {path} (v{b});"
        )
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


left = picture(
    ["-2.65,0", "0,0.8", "0,-0.8", "-1.42,0.8", "-1.42,-0.8", "1.42,0.8", "1.42,-0.8"],
    verify.EDGES,
)
right = picture(
    [f"{90 - 60 * [0, 3, 2, 4, 1, 5].index(i)}:1.64cm" for i in range(6)], small.ARCS
)
diagram = r"\begin{center}" + left + r"\qquad\qquad " + right + r"\end{center}"
paper = Path("proof.md").read_text().replace("<!-- graphs -->", diagram)
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "header-includes=\\usepackage{tikz}\\usetikzlibrary{arrows.meta}\\renewcommand{\\labelitemi}{$\\bullet$}",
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
