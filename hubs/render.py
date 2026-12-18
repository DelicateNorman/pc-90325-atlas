"""Build the three-hub paper from the Markdown source."""

from pathlib import Path
from subprocess import run


def picture(kind):
    out = [r"\begin{tikzpicture}[every node/.style={font=\sffamily\bfseries}]"]
    for i, y in zip("ijk", (0.93, 0, -0.93)):
        out.append(
            rf"\node[circle,fill=navy,minimum size=6mm,inner sep=0pt,text=white] (v{i}) at (0,{y}) {{{i}}};"
        )
    out.append(
        rf"\node[circle,fill=pine,minimum size=8mm,inner sep=0pt,text=white] (x) at (2.2,0) {{\({kind}_i\)}};"
    )
    for i in "ijk":
        a, b = f"v{i}", "x"
        if (i == "i") != (kind == "S"):
            a, b = b, a
        out.append(
            rf"\draw[navy,line width=1.1pt,-{{Stealth[length=2.6mm,width=2mm]}},shorten >=1pt,shorten <=1pt] ({a}) -- ({b});"
        )
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


diagram = (
    r"\begin{center}" + picture("S") + r"\qquad\qquad " + picture("M") + r"\end{center}"
)
paper = Path("proof.md").read_text().replace("<!-- types -->", diagram)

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
