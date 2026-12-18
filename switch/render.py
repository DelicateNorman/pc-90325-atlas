"""Build the note with a picture of the parameter regions."""

from pathlib import Path
from subprocess import run

regions = r"""
\begin{center}
\begin{tikzpicture}[x=1.8cm,y=0.57cm,>=stealth,font=\sffamily\small]
\fill[pine!15] (0,0) rectangle (4,1);
\fill[navy!13] (0,1) -- (4,1) -- (4,5) -- cycle;
\fill[pine!6] (0,1) -- (4,5) -- (4,5.5) -- (0,5.5) -- cycle;
\draw[thick,pine] (0,1) -- (4,1);
\draw[thick,navy] (0,1) -- (4,5);
\draw[->,navy] (0,0) -- (4.35,0) node[right] {$y$};
\draw[->,navy] (0,0) -- (0,5.8) node[left] {$d/w$};
\node[left] at (0,1) {$1$};
\node[navy] at (2,0.5) {Low: $B$};
\node[navy] at (2.8,2.15) {Middle: $A$};
\node[navy] at (1.1,4.4) {High: $A$};
\node[navy,anchor=west] at (4,5) {$1+y$};
\end{tikzpicture}
\end{center}
"""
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
        r"header-includes=\usepackage{tikz}",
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
    input=Path("proof.md").read_text().replace("<!-- regions -->", regions),
    text=True,
    check=True,
)
