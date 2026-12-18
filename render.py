"""Typeset the manuscript with Pandoc and pdfLaTeX."""

import re
from pathlib import Path
from subprocess import run

parts = "result flat component family obstruction minimal cube complement close lift converse enumerate mass-proof completion degree blocks rank parity equality small-blocks order sources".split()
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
    input="\n\n\\clearpage\n\n".join(
        re.sub(r"\[([^\]]+)\]\(([\w.]+)\)", r"\1", Path(p + ".md").read_text())
        for p in parts
    ),
    text=True,
    check=True,
)
