"""From this folder, build the note with Pandoc and pdfLaTeX."""

from subprocess import run

run(
    [
        "pandoc",
        "proof.md",
        "-o",
        "proof.pdf",
        "-H",
        "../rank5/layout.tex",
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
    check=True,
)
