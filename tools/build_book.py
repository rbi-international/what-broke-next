"""Build the print-style PDF of Volume 1 from the notebooks.

The book is generated, never edited by hand: every listing and output comes from the executed
notebooks, so the book and the code cannot drift apart. Run from the repository root:

    python tools/build_book.py

Needs pandoc and XeLaTeX. Writes book/build/what-broke-next-volume-1-draft.pdf.
"""

import base64
import re
import shutil
import subprocess
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
BUILD = BOOK / "build"
IMG = BUILD / "img"

PARTS = [
    ("Part 0. Before We Begin", "Python, environments, Git, GitHub and VS Code",
     sorted((ROOT / "part00-workbench").glob("*.ipynb"))),
    ("Part I. The Language of Learning", "Maths for AI (chapters released so far)",
     sorted((ROOT / "part01-maths").glob("*.ipynb"))),
]

FRONT = [
    ("Preface", "03_preface.md"),
    ("Acknowledgements", "04_acknowledgements.md"),
    ("How to use this book", "05_how_to_use.md"),
    ("The book at a glance", "06_book_map.md"),
]

# Characters the book fonts may not have, mapped to safe text
REPLACE = {"\u21e5": "[Tab]", "\u2026": "...", "\u2192": "->"}


def latex(text):
    return f"\n```{{=latex}}\n{text}\n```\n"


def clean_markdown(src, images):
    lines = []
    for line in src.split("\n"):
        if re.match(r'\s*<a id="[^"]+"></a>\s*$', line):
            continue
        if re.match(r"\*\*Part .*\| \*What Broke Next", line):
            continue
        lines.append(line)
    text = "\n".join(lines)
    # Attached images become files on disk
    def image(m):
        name = m.group(1)
        return f"![]({images[name]}){{width=100%}}"
    text = re.sub(r"!\[[^\]]*\]\(attachment:([\w.-]+)\)", image, text)
    # In-page and notebook links read as plain text on paper
    text = re.sub(r"\[([^\]]+)\]\((#[^)]*|[^)]*\.ipynb[^)]*)\)", r"\1", text)
    for bad, good in REPLACE.items():
        text = text.replace(bad, good)
    return separate_lists(text)


def separate_lists(text):
    """Pandoc needs a blank line before a list; Jupyter does not. Add one where missing."""
    out, fenced, prev = [], False, ""
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
        is_item = re.match(r"\s*(\d+\.|[-*]) ", line) is not None
        prev_item = re.match(r"\s*(\d+\.|[-*]) ", prev) is not None
        if (not fenced and is_item and prev.strip() and not prev_item
                and not prev.startswith("|") and not prev.startswith(" ")):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def notebook_to_markdown(path, counter):
    nb = nbformat.read(path, as_version=4)
    out = []
    for cell in nb.cells:
        if cell.cell_type == "markdown":
            if cell.source.startswith("## Contents"):
                continue
            images = {}
            for name, data in cell.get("attachments", {}).items():
                file = IMG / f"{path.stem}_{name}"
                file.write_bytes(base64.b64decode(data["image/png"]))
                images[name] = file.as_posix()
            out.append(clean_markdown(cell.source, images))
        elif cell.cell_type == "code":
            out.append(f"```python\n{cell.source}\n```")
            for o in cell.get("outputs", []):
                if o.get("output_type") == "stream":
                    text = o["text"].rstrip()
                    if text:
                        out.append(f"```text\n{text}\n```")
                elif "image/png" in o.get("data", {}):
                    counter[0] += 1
                    file = IMG / f"{path.stem}_output_{counter[0]}.png"
                    file.write_bytes(base64.b64decode(o["data"]["image/png"]))
                    out.append(f"![]({file.as_posix()}){{width=80%}}")
                elif "text/plain" in o.get("data", {}):
                    out.append(f"```text\n{o['data']['text/plain'].rstrip()}\n```")
    return "\n\n".join(out)


def title_pages():
    return latex(r"""
\begin{titlepage}
\centering
\vspace*{3cm}
{\sffamily\fontsize{30}{36}\selectfont\bfseries What Broke Next\par}
\vspace{0.6cm}
{\sffamily\Large From Patterns to Agents\par}
\vspace{1.2cm}
{\large A problem-first journey through Machine Learning, NLP,\\ Generative AI and Agentic AI,
from zero to production\par}
\vspace{2cm}
{\sffamily\LARGE\color{accent} Volume 1: Foundations\par}
\vfill
{\Large Rohit Bharti\par}
\vspace{0.4cm}
{\large Draft edition 0.1, December 2026\par}
\vspace{0.3cm}
{\small\color{gray} Draft for review. Generated from the executed notebooks at\\
github.com/rbi-international/what-broke-next\par}
\end{titlepage}
""")


HEADER = r"""
\usepackage{xcolor}
\definecolor{accent}{HTML}{2563EB}
\definecolor{storybar}{HTML}{7C3AED}
\usepackage{fvextra}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines,breakanywhere,commandchars=\\\{\},fontsize=\footnotesize}
\RecustomVerbatimEnvironment{verbatim}{Verbatim}{breaklines,breakanywhere,fontsize=\footnotesize}
\usepackage{framed}
\renewenvironment{quote}{\def\FrameCommand{{\color{storybar}\vrule width 3pt}\hspace{10pt}}\MakeFramed{\advance\hsize-\width\FrameRestore}}{\endMakeFramed}
\usepackage{titlesec}
\titleformat{\chapter}[display]{\sffamily\bfseries\Huge\color{accent}}{}{0pt}{}
\titlespacing*{\chapter}{0pt}{-10pt}{30pt}
\titleformat{\section}{\sffamily\bfseries\Large}{}{0pt}{}
\titleformat{\subsection}{\sffamily\bfseries\large}{}{0pt}{}
\titleformat{\subsubsection}{\sffamily\bfseries\normalsize}{}{0pt}{}
\titleformat{\part}[display]{\centering\sffamily\bfseries\Huge\color{accent}}{}{0pt}{}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE]{\sffamily\small What Broke Next, Volume 1 (draft)}
\fancyhead[RO]{\sffamily\small\nouppercase{\leftmark}}
\fancyfoot[C]{\sffamily\small\thepage}
\renewcommand{\chaptermark}[1]{\markboth{#1}{}}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\sffamily\small\thepage}\renewcommand{\headrulewidth}{0pt}}
\setlength{\emergencystretch}{3em}
\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\small}
"""


def build():
    if BUILD.exists():
        shutil.rmtree(BUILD)
    IMG.mkdir(parents=True)
    shutil.copytree(ROOT / "assets", BUILD / "assets")

    parts = [title_pages()]
    parts.append(latex(r"\frontmatter" + "\n" + r"\thispagestyle{empty}"))
    parts.append((BOOK / "frontmatter" / "01_copyright.md").read_text(encoding="utf-8"))
    parts.append(latex(r"\cleardoublepage\thispagestyle{empty}\vspace*{6cm}\begin{center}\itshape"))
    parts.append((BOOK / "frontmatter" / "02_dedication.md").read_text(encoding="utf-8"))
    parts.append(latex(r"\end{center}\cleardoublepage\setcounter{tocdepth}{0}\tableofcontents"))
    for title, file in FRONT:
        parts.append(f"# {title}\n\n" + separate_lists((BOOK / "frontmatter" / file).read_text(encoding="utf-8")))
    parts.append(latex(r"\mainmatter"))

    counter = [0]
    for part_title, part_sub, notebooks in PARTS:
        parts.append(latex(r"\part{" + part_title + r"\\[0.5em]{\Large\normalfont " + part_sub + "}}"))
        for nb in notebooks:
            parts.append(notebook_to_markdown(nb, counter))

    parts.append(latex(r"\backmatter"))
    parts.append("# References\n\n" + (BOOK / "backmatter" / "references.md").read_text(encoding="utf-8"))
    parts.append("# About the author\n\n" + (BOOK / "frontmatter" / "90_about_author.md").read_text(encoding="utf-8"))

    source = BUILD / "book.md"
    source.write_text("\n\n".join(parts), encoding="utf-8")
    header = BUILD / "header.tex"
    header.write_text(HEADER, encoding="utf-8")

    pdf = BUILD / "what-broke-next-volume-1-draft.pdf"
    cmd = [
        "pandoc", str(source), "-o", str(pdf),
        "--from", "markdown+tex_math_dollars+pipe_tables+raw_attribute",
        "--pdf-engine=xelatex", "--top-level-division=chapter", "--toc-depth=1",
        "--resource-path", str(BUILD), "--include-in-header", str(header),
        "--highlight-style=tango",
        "-V", "documentclass=book", "-V", "classoption=oneside",
        "-V", "geometry:paperwidth=7in,paperheight=10in,margin=0.8in",
        "-V", "mainfont=TeX Gyre Pagella", "-V", "sansfont=Inter",
        "-V", "monofont=DejaVu Sans Mono", "-V", "fontsize=11pt",
        "-V", "linkcolor=accent", "-V", "colorlinks=true",
    ]
    subprocess.run(cmd, check=True, cwd=BUILD)
    print("wrote", pdf.relative_to(ROOT))


if __name__ == "__main__":
    build()
