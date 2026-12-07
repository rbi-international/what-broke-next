"""Build the online edition of the book: one web page per chapter, published with GitHub Pages.

It reuses the renderer of tools/build_book.py, so the website and the PDF always show the same
content and design. Run from the repository root:

    python tools/build_site.py

Writes book/site/. Open book/site/index.html in a browser to preview it. The site is read-only online:
it offers no PDF download while the book is a draft.
Needs: markdown, pymdown-extensions, pygments, nbformat, pypdf (no Chrome needed).
"""

import html
import re
import shutil

import build_book as bb
import nbformat

SITE = bb.BOOK / "site"
REPO_URL = "https://github.com/rbi-international/what-broke-next"


def slug(num):
    return "chapter-" + num.replace(".", "-").lower() + ".html"


def front_slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + ".html"


def page(title, body, prev=None, nxt=None, pager=True, side="", here=""):
    """Wrap one page of the book in the site layout, with navigation at the top and bottom."""
    nav = ['<nav class="pager">']
    nav.append(f'<a class="prev" href="{prev[0]}">&larr; {html.escape(prev[1])}</a>' if prev else "<span></span>")
    nav.append('<a class="home" href="index.html">Contents</a>')
    nav.append(f'<a class="next" href="{nxt[0]}">{html.escape(nxt[1])} &rarr;</a>' if nxt else "<span></span>")
    nav.append("</nav>")
    nav = "".join(nav) if pager else ""
    code_css = bb.HtmlFormatter(style="one-dark").get_style_defs(".src")
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | What Broke Next</title>
<link rel="stylesheet" href="katex/katex.min.css">
<link rel="stylesheet" href="css/book_style.css">
<link rel="stylesheet" href="css/site.css">
<style>{code_css}</style>
<script defer src="katex/katex.min.js"></script>
<script defer src="katex/contrib/auto-render.min.js"></script>
</head><body>
<header class="topbar"><button class="menu" onclick="document.body.classList.toggle('side-open')" aria-label="Chapters">&#9776;</button>
<a class="brand" href="index.html"><b>What Broke Next</b></a><span class="draft-tag">Free online edition &middot; draft</span></header>
{mark_here(side, here)}
<main>{nav}{body}{nav}</main>
<footer class="foot">What Broke Next, Volume 1 (draft). Text CC BY-NC-SA 4.0, code MIT.
Every page is generated from the tested notebooks at <a href="{REPO_URL}">{REPO_URL.removeprefix("https://")}</a>.</footer>
<script>
document.addEventListener("DOMContentLoaded", () => {{
  const here = document.querySelector(".side a.here");
  if (here) here.scrollIntoView({{block: "center"}});
  renderMathInElement(document.body, {{delimiters: [
    {{left: "\\\\[", right: "\\\\]", display: true}}, {{left: "\\\\(", right: "\\\\)", display: false}},
    {{left: "$$", right: "$$", display: true}}], throwOnError: false}});
}});
</script></body></html>"""


def opening_line(nb_path):
    """The first sentence of the chapter's calm opening, shown on the contents page."""
    src = nbformat.read(nb_path, as_version=4).cells[0].source
    m = re.search(r"> 🌅 \*\*Opening\*\*\n>\n> (.+)", src)
    return m.group(1) if m else ""


def mark_here(side, here):
    """Highlight the current page in the left index."""
    return re.sub(rf'<a (class="([^"]*)" )?href="{re.escape(here)}"',
                  lambda m: f'<a class="{(m.group(2) or "") + " here"}" href="{here}"', side, count=1) if here else side


def sidebar(parts, fronts):
    """The left index on every page: front matter, then each part with its chapters."""
    out = ['<aside class="side"><a class="side-home" href="index.html">Contents</a>']
    out.append('<div class="side-group">Before the chapters</div>')
    out += [f'<a href="{href}">{html.escape(t)}</a>' for href, t in fronts[:6]]
    for part, chapters in parts:
        out.append(f'<div class="side-group part-{part["key"]}">Part {part["key"]} &middot; {html.escape(part["title"])}</div>')
        out += [f'<a class="ch part-{part["key"]}" href="{href}"><b>{num}</b> {html.escape(title)}</a>'
                for href, num, title, _ in chapters]
    out.append('<div class="side-group">At the back</div>')
    out += [f'<a href="{href}">{html.escape(t)}</a>' for href, t in fronts[6:]]
    out.append("</aside>")
    return "".join(out)


STATUS = {"✅": ("done", "available"), "✍️": ("writing", "being written"), "⬜": ("planned", "planned")}


def read_plan():
    """Parse book/CONTENTS.md into {part key: (title, [(num, chapter, covers, status, link)])}."""
    plan, key = {}, None
    for line in (bb.BOOK / "CONTENTS.md").read_text(encoding="utf-8").splitlines():
        head = re.match(r"### Part ([0IVX]+)\. (.+)", line)
        if head:
            key = head.group(1)
            plan[key] = (head.group(2), [])
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if key and len(cols) == 4 and cols[0] not in ("#", "---"):
            link = re.search(r"\(\.\./([\w-]+/[\w.-]+\.ipynb)\)", cols[1])
            chapter = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", cols[1])
            plan[key][1].append((cols[0], chapter, cols[2], cols[3], link.group(1) if link else None))
    return plan


def plan_list(rows, hrefs):
    """One part's planned chapters as a list, linking the ones already written."""
    out = ['<ul class="plan-list">']
    for num, chapter, covers, status, link in rows:
        cls, label = STATUS.get(status, ("planned", "planned"))
        name = html.escape(chapter)
        if link and link in hrefs:
            name = f'<a href="{hrefs[link]}">{name}</a>'
        out.append(f'<li class="{cls}"><span class="pn">{html.escape(num)}</span><span class="pt">{name}'
                   f'<small>{html.escape(covers)}</small></span><span class="ps">{label}</span></li>')
    out.append("</ul>")
    return "".join(out)


def plan_page(plan, hrefs):
    done = sum(r[3] == "✅" for _, rows in plan.values() for r in rows)
    total = sum(len(rows) for _, rows in plan.values())
    body = ['<section class="front plan-page"><h1>What this book will cover</h1>',
            f"<p>The whole plan, part by part and chapter by chapter: {total} rows, {done} available so far. Every part "
            "climbs from the basics to the advanced, one step at a time; written chapters are linked. The plan grows "
            "and changes as chapters are written.</p>"]
    for key, (title, rows) in plan.items():
        n_done = sum(r[3] == "✅" for r in rows)
        body.append(f'<div class="part-band part-{key}"><span>Part {key}</span>{html.escape(title)}</div>'
                    f'<p class="part-problem">{n_done} of {len(rows)} available</p>')
        body.append(plan_list(rows, hrefs))
    body.append("</section>")
    return "".join(body)


def index_page(parts, fronts, side, plan=None, hrefs=None):
    rows = [bb.cover(), '<section class="contents-home">']
    rows.append('<div class="start"><a class="btn" href="' + fronts[0][0] + '">Start reading</a>'
                '<a class="btn plan-btn" href="book-plan.html">What this book will cover</a></div>')
    rows.append('<h2>Before the chapters</h2><div class="front-links">')
    rows += [f'<a href="{href}">{html.escape(t)}</a>' for href, t in fronts]
    rows.append("</div>")
    for part, chapters in parts:
        rows.append(f'<div class="part-band part-{part["key"]}"><span>Part {part["key"]}</span>'
                    f'{html.escape(part["title"])}</div><p class="part-problem">💥 {html.escape(part["problem"])}</p>'
                    '<div class="chapter-cards">')
        for href, num, title, line in chapters:
            rows.append(f'<a class="chapter-card part-{part["key"]}" href="{href}"><span class="n">{num}</span>'
                        f'<span class="t">{html.escape(title)}</span><span class="o">{html.escape(line)}</span></a>')
        rows.append("</div>")
        if plan and part["key"] in plan:
            prow = plan[part["key"]][1]
            rows.append(f'<details class="plan"><summary>Full plan for Part {part["key"]}: {len(prow)} chapters, '
                        f'{sum(r[3] == "✅" for r in prow)} available</summary>{plan_list(prow, hrefs)}</details>')
    if plan:
        shown = {p["key"] for p, _ in parts}
        rows.append('<h2>Coming later</h2>')
        for key, (title, prow) in plan.items():
            if key not in shown:
                rows.append(f'<div class="part-band part-{key}"><span>Part {key}</span>{html.escape(title)}</div>'
                            f'<details class="plan"><summary>{len(prow)} chapters planned</summary>'
                            f'{plan_list(prow, hrefs)}</details>')
    rows.append("</section>")
    return page("Contents", "".join(rows), pager=False, side=side, here="index.html")


def build():
    if SITE.exists():
        shutil.rmtree(SITE)
    bb.BUILD = SITE  # the renderer writes pictures next to the pages
    bb.IMG = SITE / "img"
    bb.IMG.mkdir(parents=True)
    shutil.copytree(bb.ROOT / "assets", SITE / "assets")
    shutil.copytree(bb.ROOT / "tools" / "vendor" / "katex", SITE / "katex")
    (SITE / "css").mkdir()
    shutil.copy(bb.ROOT / "tools" / "book_style.css", SITE / "css" / "book_style.css")
    shutil.copy(bb.ROOT / "tools" / "site.css", SITE / "css" / "site.css")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")

    # Every page in reading order: front matter, then each part's chapters.
    order = []
    read = lambda *p: bb.BOOK.joinpath(*p).read_text(encoding="utf-8")  # noqa: E731
    order.append(("dedication.html", "Dedication",
                  f'<section class="dark dedication">{bb.md(read("frontmatter", "02_dedication.md"))}</section>'))
    fronts = [("dedication.html", "Dedication")]
    for title, file in bb.FRONT:
        href = front_slug(title)
        order.append((href, title, bb.front_section(title, file)))
        fronts.append((href, title))
    parts, counter, hrefs = [], [0], {}
    for part in bb.PARTS:
        chapters = []
        for nb in sorted(part["dir"].glob("*.ipynb")):
            body, (num, title) = bb.chapter_html(nb, part["key"], counter)
            href = slug(num)
            order.append((href, f"{num} {title}", body))
            chapters.append((href, num, title, opening_line(nb)))
            hrefs[f"{nb.parent.name}/{nb.name}"] = href
        parts.append((part, chapters))
    plan = read_plan()
    at = len(fronts)  # the plan page goes right after the front matter, before Part 0
    order.insert(at, ("book-plan.html", "What this book will cover", plan_page(plan, hrefs)))
    fronts.append(("book-plan.html", "What this book will cover"))
    order.append(("references.html", "References",
                  f'<section class="front"><h1>References</h1>{bb.md(read("backmatter", "references.md"))}</section>'))
    order.append(("about-the-author.html", "About the author",
                  f'<section class="front"><h1>About the author</h1>{bb.md(read("frontmatter", "90_about_author.md"))}'
                  "</section>"))
    order.append(("copyright.html", "Copyright",
                  f'<section class="front dark copyright">{bb.render_markdown_cell(read("frontmatter", "01_copyright.md"), {})}'
                  "</section>"))
    fronts += [("references.html", "References"), ("about-the-author.html", "About the author"),
               ("copyright.html", "Copyright")]

    side = sidebar(parts, fronts)
    for i, (href, title, body) in enumerate(order):
        prev = order[i - 1][:2] if i > 0 else None
        nxt = order[i + 1][:2] if i + 1 < len(order) else None
        (SITE / href).write_text(page(title, body, prev, nxt, side=side, here=href), encoding="utf-8")
    (SITE / "index.html").write_text(index_page(parts, fronts, side, plan, hrefs), encoding="utf-8")
    print("wrote", SITE.relative_to(bb.ROOT), "with", len(order) + 1, "pages")


if __name__ == "__main__":
    build()
