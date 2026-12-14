"""Build the designed PDF of Volume 1 from the executed notebooks.

The book is generated, never edited by hand. Every listing, output and picture comes from the
notebooks, which are tested on every push, so the book and the code cannot drift apart.

Run from the repository root:

    python tools/build_book.py

Needs: markdown, pymdown-extensions, pygments, nbformat, pypdf, playwright, and Google Chrome.
Writes book/build/what-broke-next-volume-1.pdf. Box conventions are documented in book/STYLE.md.
"""

import base64
import html
import os
import re
import shutil
import subprocess
from pathlib import Path

import markdown
import nbformat
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
BUILD = BOOK / "build"
IMG = BUILD / "img"
VOLUME = int(os.environ.get("BOOK_VOLUME", "1"))  # BOOK_VOLUME=3 python tools/build_book.py builds Volume 3
VOLUME_NAMES = {1: "Foundations", 2: "Neurons", 3: "Language", 4: "Building"}
PDF = BUILD / f"what-broke-next-volume-{VOLUME}.pdf"

PARTS = [
    {
        "key": "0", "title": "Before We Begin", "sub": "Python, environments, Git, GitHub, VS Code, the command line and databases",
        "problem": "Code that runs on one laptop and breaks on every other, and project folders full of "
                   "final_v2_really_final.py.",
        "dir": ROOT / "part00-workbench",
    },
    {
        "key": "I", "title": "The Language of Learning", "sub": "Maths and statistics for AI: from vectors to Adam to the bell curve",
        "problem": "Every model in this book, from a perceptron to a transformer, is written in vectors, "
                   "matrices, derivatives and probabilities. Without them, every later formula is unreadable.",
        "dir": ROOT / "part01-maths",
    },
    {
        "key": "II", "title": "Pattern Classification and Classical Machine Learning",
        "sub": "One placement dataset, from a hand-written rule to a full project (chapters released so far)",
        "problem": "Hand-written rules break on every case their author did not imagine, and a model that is perfect "
                   "on the data it has seen can fail on the data it has not.",
        "dir": ROOT / "part02-classical-ml",
    },
    {
        "key": "III", "title": "The Artificial Neuron and Neural Networks", "volume": 2,
        "sub": "From one neuron to deep networks (chapters released so far)",
        "problem": "Every model so far needs a human to choose its features, and a single line cannot even learn XOR.",
        "dir": ROOT / "part03-neural-networks",
    },
    {
        "key": "IV", "title": "Deep Learning for Vision", "volume": 2,
        "sub": "From pixels and filters to the CNN family (chapters released so far)",
        "problem": "A model that reads pixels one by one fails as soon as the picture moves by one pixel.",
        "dir": ROOT / "part04-deep-vision",
    },
    {
        "key": "VI", "title": "Classic NLP", "volume": 3,
        "sub": "Turning text into numbers (chapters released so far)",
        "problem": "A model can only multiply numbers, and a sentence is not a number.",
        "dir": ROOT / "part06-classic-nlp",
    },
    {
        "key": "VIII", "title": "Transformers", "volume": 3,
        "sub": "Attention everywhere: text, images and graphs (chapters released so far)",
        "problem": "Recurrent networks read one word at a time and forget the start of long inputs; convolutions see "
                   "only a small window.",
        "dir": ROOT / "part08-transformers",
    },
    {
        "key": "IX", "title": "Large Language Models", "volume": 3,
        "sub": "From predicting the next word to assistants (chapters released so far)",
        "problem": "A model that can only count words cannot continue a sentence, and a model trained for one task "
                   "has to be rebuilt for every other.",
        "dir": ROOT / "part09-llms",
    },
    {
        "key": "X", "title": "Generative AI beyond Text", "volume": 3,
        "sub": "Learning the data well enough to make new examples (chapters released so far)",
        "problem": "A classifier can say that a picture is a 3, but it cannot draw one.",
        "dir": ROOT / "part10-generative-ai",
    },
    {
        "key": "XII", "title": "LLM Application Engineering", "volume": 4,
        "sub": "Building with language models: prompts, structured output, tools (chapters released so far)",
        "problem": "An assistant answers well when asked well, and a program needs its answers in a fixed shape.",
        "dir": ROOT / "part12-llm-apps",
    },
]


def volume_parts():
    return [part for part in PARTS if part.get("volume", 1) == VOLUME]

FRONT = [("Preface", "03_preface.md"), ("Acknowledgements", "04_acknowledgements.md"),
         ("How to use this book", "05_how_to_use.md"), ("The book at a glance", "06_book_map.md")]

BOXES = [  # (marker at the start of a blockquote, css class, heading shown)
    ("💡 **Hint:**", "hint", "Hint"),
    ("🧠 **Remember:**", "remember", "Remember"),
    ("⚠️ **Watch out:**", "watch", "Watch out"),
    ("✍️ **Try it:**", "try", "Try it"),
    ("🔗 **Connects to:**", "connect", "Connects to"),
    ("❌ **Myth:**", "myth", "Myth"),
    ("✅ **Fact:**", "fact", "Fact"),
    ("🎯 **You will learn**", "goals", "You will learn"),
    ("🎉 **Fun fact:**", "fun", "Fun fact"),
    ("🕰️ **Why it came:**", "history", "Why it came"),
    ("🔬 **Research frontier:**", "frontier", "Research frontier"),
    ("📏 **Statistics check:**", "statcheck", "Statistics check"),
    ("🧰 **Tools from earlier chapters:**", "toolsback", "Tools from earlier chapters"),
    ("🔖 **Looking ahead:**", "ahead", "Looking ahead"),
]
STEPS = {"👀": "see", "🗣️": "words", "✍️": "hand", "🧮": "formula", "💻": "code"}
AVATARS = {"Ananya": "#7c3aed", "Kabir": "#0d9488", "Ravi": "#ea580c", "Asha": "#db2777"}
HIDDEN = '<div class="hid" style="font-size:2px;line-height:2px;color:#ffffff">@@{}@@</div>'

MD = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "pymdownx.arithmatex", "pymdownx.mark"],
                       extension_configs={"pymdownx.arithmatex": {"generic": True}})


def md(text):
    MD.reset()
    return MD.convert(text)


def inline(text):
    """Markdown for a short piece of text, without the surrounding paragraph."""
    out = md(text).strip()
    return out[3:-4] if out.startswith("<p>") and out.endswith("</p>") else out


def unquote(lines):
    return [re.sub(r"^> ?", "", line) for line in lines]


# ----------------------------------------------------------------------------- boxes
def render_story(lines):
    body = "\n".join(lines[1:]).strip()
    out, right = ['<div class="story"><div class="head">Story</div>'], False
    for para in re.split(r"\n\s*\n", body):
        para = " ".join(p.strip() for p in para.split("\n"))
        m = re.match(r"\*\*(\w+):\*\*\s*(.+)", para)
        if m:
            name, words = m.group(1), m.group(2)
            colour = AVATARS.get(name, "#475569")
            side = " right" if right else ""
            out.append(f'<div class="bubble{side}"><div class="av" style="background:{colour}">{name[0]}</div>'
                       f'<div class="say"><div class="who" style="color:{colour}">{name}</div>'
                       f"{inline(words)}</div></div>")
            right = not right
        elif para:
            out.append(f'<div class="narr">{md(para)}</div>')
    out.append("</div>")
    return "\n".join(out)


def render_old_story(lines):
    text = " ".join(x.strip() for x in lines).replace("**Story.**", "").strip()
    return f'<div class="story"><div class="head">Story</div><div class="narr">{md(text)}</div></div>'


def render_interview(lines):
    body = "\n".join(lines[1:]).strip()
    items = [x for x in re.split(r"\n(?=\d+\. \*\*Q:\*\*)", body) if x.strip()]
    out = ['<div class="interview-head"><img src="assets/art/thinking.svg"><div><div class="t">Interview corner</div>'
           f'<div class="s">{len(items)} questions interviewers really ask. Try each one aloud before you read the answer.</div>'
           "</div></div>"]
    for n, item in enumerate(items, start=1):
        flat = " ".join(x.strip() for x in item.split("\n"))
        m = re.match(r"\d+\. \*\*Q:\*\*\s*(.+?)\s*\*\*A:\*\*\s*(.+?)(?:\s*\*\*Find it:\*\*\s*(.+))?$", flat)
        if not m:
            continue
        q, a, find = m.group(1), m.group(2), m.group(3)
        find_html = f'<div class="find">📍 <b>Find it:</b> {inline(find)}</div>' if find else ""
        out.append(f'<div class="iq"><div class="iq-n">Question {n} of {len(items)}</div>'
                   f'<div class="iq-row"><img class="toon" src="assets/art/thinking.svg">'
                   f'<div class="iq-q">{inline(q)}</div></div>'
                   f'<div class="iq-row ans"><div class="iq-a"><div class="who">How I would answer</div>{inline(a)}</div>'
                   f'<img class="toon" src="assets/art/aha.svg"></div>{find_html}</div>')
    return "\n".join(out)


def render_think(lines):
    body = md("\n".join(lines[1:]))
    return (f'<div class="think"><img class="toon" src="assets/art/thinking.svg">'
            f'<div class="cloud"><div class="head">Think about it</div>{body}</div></div>')


def render_box(lines):
    first = lines[0].strip()
    text = "\n".join(lines)
    if first.startswith("✍️ **Derivation"):
        title = re.sub(r"^✍️ \*\*Derivation:?\s*", "", first).rstrip("*").strip()
        body = "\n".join(x.lstrip() if x.lstrip().startswith("$$") else x for x in lines[1:]).strip()
        return (f'<div class="derive"><div class="head">✍️ Derivation{": " + inline(title) if title else ""}</div>'
                f'<div class="paper">{md(body)}</div></div>')
    if first.startswith("🌅 **Opening**"):
        prose = " ".join(x.strip() for x in lines[1:] if x.strip())
        return f'<div class="opening">{md(prose)}</div>'
    if first.startswith("📖 **Story**"):
        return render_story(lines)
    if first.startswith("**Story.**"):
        return render_old_story(lines)
    if first.startswith("🎤 **Interview**"):
        return render_interview(lines)
    if first.startswith("🤔 **Think**"):
        return render_think(lines)
    if first.startswith("⚡ **Revision sheet**"):
        return (f'<div class="revision"><div class="head">Revision sheet</div>'
                f'<div class="body">{md(chr(10).join(lines[1:]))}</div></div>')
    if first.startswith("✏️"):
        return f'<div class="pen">{inline(" ".join(x.strip() for x in lines).replace("✏️", "").strip())}</div>'
    if first.startswith("**Myth:**") and "**Fact:**" in text:
        myth, fact = text.split("**Fact:**", 1)
        myth = myth.replace("**Myth:**", "").strip()
        return (f'<div class="mythfact"><div class="box myth"><div class="head">Myth</div>{md(myth)}</div>'
                f'<div class="box fact"><div class="head">Fact</div>{md(fact.strip())}</div></div>')
    for marker, cls, head in BOXES:
        if first.startswith(marker):
            body = text[len(marker):].strip()
            answer = ""
            if cls == "try" and "*Answer:*" in body:
                body, ans = body.split("*Answer:*", 1)
                answer = f'<div class="answer">Answer: {inline(" ".join(ans.split()))}</div>'
            return f'<div class="box {cls}"><div class="head">{head}</div>{md(body)}{answer}</div>'
    return f'<div class="box generic">{md(text)}</div>'


def heading(line):
    m = re.match(r"## (\d+)\. (.+)", line)
    if m:
        return f'\n<h2 class="section"><span class="n">{m.group(1)}</span>{inline(m.group(2))}</h2>\n'
    m = re.match(r"## (.+)", line)
    if m:
        return f'\n<h2 class="section">{inline(m.group(1))}</h2>\n'
    m = re.match(r"### (\S+) (.+)", line)
    if m and m.group(1) in STEPS:
        return f'\n<h3 class="step step-{STEPS[m.group(1)]}">{inline(line[4:])}</h3>\n'
    m = re.match(r"### (Going deeper \d+: .+)", line)
    if m:
        return f'\n<h3 class="deeper">🔬 {inline(m.group(1))}</h3>\n'
    return None


def render_markdown_cell(src, images):
    src = re.sub(r'<a id="[^"]+"></a>\n?', "", src)
    src = re.sub(r"\[([^\]]+)\]\((#[^)]*|[^)]*\.ipynb[^)]*)\)", r"\1", src)
    src = re.sub(r"!\[[^\]]*\]\(attachment:([\w.-]+)\)",
                 lambda m: f'\n<figure class="card"><img src="{images[m.group(1)]}"></figure>\n', src)
    src = re.sub(r"!\[[^\]]*\]\((assets/[^)]+)\)(\{[^}]*\})?",
                 lambda m: f'\n<figure class="card"><img src="{m.group(1)}"></figure>\n', src)

    out, normal, quote, fenced = [], [], [], False

    def flush_normal():
        if normal:
            out.append(md("\n".join(normal)))
            normal.clear()

    def flush_quote():
        if quote:
            out.append(render_box(unquote(quote)))
            quote.clear()

    for line in src.split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith(">"):
            flush_normal()
            quote.append(line)
            continue
        flush_quote()
        h = None if fenced else heading(line)
        if h:
            flush_normal()
            out.append(h)
        else:
            normal.append(line)
    flush_quote()
    flush_normal()
    out = [o for o in out if o.strip()]
    merged, i = [], 0
    while i < len(out):
        if (out[i].startswith('<div class="box myth"') and i + 1 < len(out)
                and out[i + 1].startswith('<div class="box fact"')):
            merged.append(f'<div class="mythfact">{out[i]}{out[i + 1]}</div>')
            i += 2
            continue
        # keep a step label together with the picture or block that follows it
        if (out[i].lstrip().startswith('<h3 class="step') or out[i].lstrip().startswith('<h2 class="section"')
                or out[i].lstrip().startswith('<h3 class="deeper"')) and i + 1 < len(out):
            merged.append(f'<div class="keep">{out[i]}{out[i + 1]}</div>')
            i += 2
            continue
        merged.append(out[i])
        i += 1
    return "\n".join(merged).replace("<pre><code", '<pre class="md"><code')


def render_code_cell(cell, stem, counter):
    if "helper" in cell.get("metadata", {}).get("tags", []):
        return ('<div class="helper-note">🧰 <b>Helper cell.</b> The notebook runs a small helper here that lets '
                "it type terminal commands for you. Just run it; you do not need to read it.</div>")
    src = highlight(cell.source, PythonLexer(), HtmlFormatter(cssclass="src"))
    parts = [f'<div class="cell"><div class="tab">notebook cell</div>{src}']
    for o in cell.get("outputs", []):
        text = None
        if o.get("output_type") == "stream":
            text = o["text"].rstrip()
        elif "image/png" in o.get("data", {}):
            counter[0] += 1
            f = IMG / f"{stem}_out{counter[0]}.png"
            f.write_bytes(base64.b64decode(o["data"]["image/png"]))
            parts.append(f'<figure class="plot"><img src="{f.relative_to(BUILD).as_posix()}"></figure>')
        elif "text/plain" in o.get("data", {}):
            text = o["data"]["text/plain"].rstrip()
        if text:
            parts.append(f'<div class="out"><div class="lbl">OUTPUT</div><pre>{html.escape(text)}</pre></div>')
    parts.append("</div>")
    return "\n".join(parts)


def chapter_html(path, part_key, counter):
    nb = nbformat.read(path, as_version=4)
    out, meta = [], None
    for i, cell in enumerate(nb.cells):
        if cell.cell_type == "markdown":
            src = cell.source
            if src.startswith("## Contents"):
                continue
            images = {}
            for name, data in cell.get("attachments", {}).items():
                f = IMG / f"{path.stem}_{name}"
                f.write_bytes(base64.b64decode(data["image/png"]))
                images[name] = f.relative_to(BUILD).as_posix()
            if i == 0:
                first, _, rest = src.partition("\n")
                m = re.match(r"# Chapter (\S+): (.+?)(?: \((.+)\))?$", first.strip())
                num, title, sub = m.group(1), m.group(2), m.group(3) or ""
                rest = re.sub(r"\*\*Part .*\| \*What Broke Next.*\n", "", rest)
                out.append(f'<section class="chapter part-{part_key}"><div class="opener">'
                           f'<div class="label">Part {part_key} &middot; Chapter</div>'
                           f'<div class="num">{num}</div><h1>{html.escape(title)}</h1>'
                           f'<div class="subtitle">{html.escape(sub)}</div></div>{HIDDEN.format("CH-" + num)}')
                out.append(render_markdown_cell(rest, images))
                meta = (num, title)
            else:
                out.append(render_markdown_cell(src, images))
        elif cell.cell_type == "code":
            out.append(render_code_cell(cell, path.stem, counter))
    out.append("</section>")
    return "\n".join(out), meta


# ----------------------------------------------------------------------------- front matter
def cover():
    return f"""<section class="dark cover-page">
<div class="cover">
  <div>
    <div class="kicker">every idea starts with something that broke...</div>
    <h1>What Broke Next</h1>
    <div class="sub">From Patterns to Agents</div>
    <div class="tag">A problem-first, picture-first journey through Machine Learning, NLP, Generative AI and
    Agentic AI, from zero to production and interview-ready.</div>
    <div class="vol">Volume {VOLUME} &middot; {VOLUME_NAMES[VOLUME]}</div>
  </div>
  <div class="journey"><img src="assets/journey.png"></div>
  <div>
    <div class="who">Rohit Bharti</div>
    <div class="draft">Draft edition 0.4, December 2026. Generated from the executed notebooks at
    github.com/rbi-international/what-broke-next</div>
  </div>
</div></section>"""


def legend():
    samples = [
        ("hint", "Hint", "A shortcut or memory aid."),
        ("remember", "Remember", "The one idea to keep from a section."),
        ("watch", "Watch out", "A common mistake or trap."),
        ("try", "Try it", "A one-minute exercise, with its answer."),
        ("connect", "Connects to", "Where this idea returns later in the book."),
        ("toolsback", "Tools from earlier chapters", "Code tools reused here, with the chapter that teaches each."),
        ("ahead", "Looking ahead", "A tool used before its chapter; treat it as a black box for now."),
        ("goals", "You will learn", "The goals of the chapter."),
        ("opening", "Opening", "A calm story that starts every chapter. Each sentence teaches one thing."),
        ("history", "Why it came", "The real people, the problem they were stuck on, and the hurdles."),
        ("fun", "Fun fact", "A true story or surprise worth telling a friend."),
        ("frontier", "Research frontier", "Where the idea is still moving: recent papers and open problems."),
        ("myth", "Myth", "A wrong belief many people hold."),
        ("fact", "Fact", "What is actually true."),
    ]
    boxes = "".join(f'<div class="box {c}"><div class="head">{h}</div><p>{t}</p></div>' for c, h, t in samples)
    return (f'<h2>The boxes you will meet</h2><div class="legend">{boxes}</div>'
            '<div class="pen">Handwritten notes like this one are a teacher\'s comments in the margin.</div>')


def toc(entries):
    rows = ['<section class="front dark toc page-break"><h1>Contents</h1>']
    for kind, label, title, page, part in entries:
        if kind == "part":
            rows.append(f'<div class="part-row part-{part}">Part {label} &middot; {html.escape(title)}'
                        f'<span style="float:right">{page}</span></div>')
        else:
            rows.append(f'<div class="row part-{part}"><span class="num">{label}</span>'
                        f'<span class="title">{html.escape(title)}</span><span class="pg">{page}</span></div>')
    rows.append("</section>")
    return "\n".join(rows)


def front_section(title, file):
    text = (BOOK / "frontmatter" / file).read_text(encoding="utf-8")
    body = render_markdown_cell(text, {})
    if file == "05_how_to_use.md":
        body += legend()
    return (f'<section class="front dark page-break"><h1>{title}</h1>{HIDDEN.format("FM-" + title)}'
            f"{body}</section>")


def part_page(part, chapters):
    items = "".join(f"<li><b>{num}</b>&nbsp;&nbsp;{html.escape(t)}</li>" for num, t in chapters)
    return (f'<section class="part-{part["key"]} page-break"><div class="part-page">'
            f'<div class="label">Part {part["key"]}</div><h1>{part["title"]}</h1>'
            f'<div class="sub">{part["sub"]}</div>'
            f'<div class="problem"><b>💥 What broke:</b> {html.escape(part["problem"])}</div>'
            f'<ul>{items}</ul>{HIDDEN.format("PART-" + part["key"])}</div></section>')


# ----------------------------------------------------------------------------- assemble and print
def assemble(pages):
    counter = [0]
    metas_by_part, blocks_by_part = [], []
    for part in volume_parts():
        blocks, metas = [], []
        for nb in sorted(part["dir"].glob("*.ipynb")):
            block, meta = chapter_html(nb, part["key"], counter)
            blocks.append(block)
            metas.append(meta)
        metas_by_part.append(metas)
        blocks_by_part.append(blocks)

    entries = [("front", "", t, pages.get(f"FM-{t}", ""), "I") for t, _ in FRONT]
    for part, metas in zip(volume_parts(), metas_by_part):
        entries.append(("part", part["key"], part["title"], pages.get(f"PART-{part['key']}", ""), part["key"]))
        entries += [("chapter", n, t, pages.get(f"CH-{n}", ""), part["key"]) for n, t in metas]
    entries.append(("front", "", "References", pages.get("FM-References", ""), "I"))

    read = lambda *p: (BOOK.joinpath(*p)).read_text(encoding="utf-8")  # noqa: E731
    body = [cover(),
            f'<section class="front dark copyright page-break">{render_markdown_cell(read("frontmatter", "01_copyright.md"), {})}</section>',
            f'<section class="dark dedication page-break">{md(read("frontmatter", "02_dedication.md"))}</section>',
            toc(entries)]
    body += [front_section(t, f) for t, f in FRONT]
    for part, metas, blocks in zip(volume_parts(), metas_by_part, blocks_by_part):
        body.append(part_page(part, metas))
        body += blocks
    body.append(f'<section class="front page-break"><h1>References</h1>{HIDDEN.format("FM-References")}'
                f'{md(read("backmatter", "references.md"))}</section>')
    body.append(f'<section class="front page-break"><h1>About the author</h1>'
                f'{md(read("frontmatter", "90_about_author.md"))}</section>')

    code_css = HtmlFormatter(style="one-dark").get_style_defs(".src")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../../tools/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../../tools/book_style.css">
<style>{code_css}</style>
<script src="../../tools/vendor/katex/katex.min.js"></script>
<script src="../../tools/vendor/katex/contrib/auto-render.min.js"></script>
</head><body>
{"".join(body)}
<script>
document.addEventListener("DOMContentLoaded", () => {{
  renderMathInElement(document.body, {{delimiters: [
    {{left: "\\\\[", right: "\\\\]", display: true}}, {{left: "\\\\(", right: "\\\\)", display: false}},
    {{left: "$$", right: "$$", display: true}}], throwOnError: false}});
  document.fonts.ready.then(() => {{ window.bookReady = true; }});
}});
</script></body></html>"""


def print_pdf(html_text):
    from playwright.sync_api import sync_playwright

    page_file = BUILD / "book.html"
    page_file.write_text(html_text, encoding="utf-8")
    footer = ('<div style="width:100%;font-family:Inter,sans-serif;font-size:8px;color:#94a3b8;'
              'padding:0 16mm;display:flex;justify-content:space-between">'
              f'<span>What Broke Next &middot; Volume {VOLUME} &middot; draft 0.4</span>'
              '<span class="pageNumber"></span></div>')
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(page_file.as_uri())
        page.wait_for_function("window.bookReady === true", timeout=120000)
        page.pdf(path=str(PDF), format="A4", print_background=True, display_header_footer=True,
                 header_template="<div></div>", footer_template=footer, prefer_css_page_size=True)
        browser.close()


def find_pages():
    """Locate the hidden @@markers@@ (pdftotext keeps them intact, page by page)."""
    text = subprocess.run(["pdftotext", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
    found = {}
    for i, page in enumerate(text.split("\f"), start=1):
        for token in re.findall(r"@@([\w.\- ]+?)@@", page):
            found.setdefault(token, i)
    return found


def underlay(dark_pages):
    """Lay the dark agents artwork under the front pages (Chrome does not paint @page images)."""
    from playwright.sync_api import sync_playwright
    from pypdf import PdfWriter

    art_html = BUILD / "art.html"
    art_html.write_text('<html><head><style>@page{size:A4;margin:0}body{margin:0}img{width:210mm;height:297mm;display:block}'
                        '</style></head><body><img src="assets/art/agents_dark.svg"></body></html>', encoding="utf-8")
    art_pdf = BUILD / "art.pdf"
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(art_html.as_uri())
        page.pdf(path=str(art_pdf), print_background=True, prefer_css_page_size=True)
        browser.close()
    writer = PdfWriter(clone_from=str(PDF))
    art = PdfReader(str(art_pdf)).pages[0]
    for i in dark_pages:
        writer.pages[i].merge_page(art, over=False)
    with open(PDF, "wb") as fh:
        writer.write(fh)


def build():
    if BUILD.exists():
        shutil.rmtree(BUILD)
    IMG.mkdir(parents=True)
    shutil.copytree(ROOT / "assets", BUILD / "assets")
    print_pdf(assemble({}))
    pages = find_pages()  # the second pass puts real page numbers into the contents
    print_pdf(assemble(pages))
    underlay(range(0, find_pages()[f"PART-{volume_parts()[0]['key']}"] - 1))
    print("wrote", PDF.relative_to(ROOT), "with", len(PdfReader(str(PDF)).pages), "pages;",
          len(pages), "contents entries located")


if __name__ == "__main__":
    build()
