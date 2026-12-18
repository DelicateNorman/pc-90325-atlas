"""Render the paper with Pandoc and pdfLaTeX."""

from subprocess import run
from pathlib import Path

parts = "result response cover charts identity examples reduction audit residual pairing products matrix least finish tests sources".split()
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
    input="\n\n\\clearpage\n\n".join(Path(p + ".md").read_text() for p in parts),
    text=True,
    check=True,
)
