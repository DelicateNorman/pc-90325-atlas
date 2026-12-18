"""Render the note, showing a retained challenge and a direct primary."""

from subprocess import run
from pathlib import Path

picture = r"""
\begin{center}
\begin{tikzpicture}[>=Stealth,hub/.style={circle,fill=navy,text=white,minimum size=6mm,inner sep=0pt}]
\node[hub] (u) at (0,0.83) {$u$};
\node[hub] (v) at (0,-0.83) {$v$};
\node[hub,fill=pine] (r) at (2,0) {$r$};
\node[hub] (i) at (4,0) {$i$};
\draw[->,navy,line width=1pt] (u) -- node[above] {$p$} (r);
\draw[->,pine,line width=1pt] (v) -- node[above] {$e$} (r);
\draw[->,navy,line width=1pt] (r) -- (i);
\draw[->,navy,line width=1pt] (v) to[bend right=20] node[below] {$q$} (i);
\node[anchor=west,align=left,font=\sffamily\small,text=navy] at (4.85,0)
{One compressed basin\\$e$ beats $p$ at $r$;\\$q$ is optional.};
\end{tikzpicture}
\end{center}
"""
paper = Path("proof.md").read_text().replace("<!-- compression -->", picture)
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
