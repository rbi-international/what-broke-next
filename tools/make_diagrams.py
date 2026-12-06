"""Generate the diagrams used in the README and the Part 0 notebooks.

Run from the repository root:

    python tools/make_diagrams.py

Every image is written to assets/. Re-run this script after editing a diagram
so the PNG files always match the code that draws them.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
for _font in ("Kalam-Regular.ttf", "Kalam-Bold.ttf"):
    matplotlib.font_manager.fontManager.addfont(str(ROOT / "assets" / "fonts" / _font))
PEN = "#e11d48"

INK = "#1f2933"
QUIET = "#52606d"
EDGE = "#9aa5b1"
ACCENT = "#2563eb"
ACCENT_FILL = "#e3ecfd"
GREEN = "#15803d"
GREEN_FILL = "#e3f4e8"
ORANGE = "#c2410c"
ORANGE_FILL = "#fdeee5"
PURPLE = "#7c3aed"
PURPLE_FILL = "#efe9fd"


def canvas(width, height):
    """Create a figure whose data units equal pixels at 100 dpi."""
    fig = plt.figure(figsize=(width / 100, height / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title, lines=(), edge=EDGE, fill="white", title_size=13):
    """Draw a rounded box with a bold title and optional body lines."""
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0,rounding_size=10",
            linewidth=1.6,
            edgecolor=edge,
            facecolor=fill,
        )
    )
    ax.text(
        x + w / 2,
        y + 26,
        title,
        ha="center",
        va="center",
        fontsize=title_size,
        fontweight="bold",
        color=INK,
    )
    for i, line in enumerate(lines):
        ax.text(
            x + w / 2,
            y + 52 + 20 * i,
            line,
            ha="center",
            va="center",
            fontsize=10.5,
            color=QUIET,
            family="monospace",
        )


def arrow(ax, x1, y1, x2, y2, label="", color=EDGE, label_dy=-10, rad=0.0):
    """Draw an arrow with an optional label above its midpoint."""
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=1.8,
            mutation_scale=16,
            connectionstyle=f"arc3,rad={rad}",
        ),
    )
    if label:
        ax.text(
            (x1 + x2) / 2,
            (y1 + y2) / 2 + label_dy,
            label,
            ha="center",
            va="center",
            fontsize=10.5,
            color=color,
            family="monospace",
            fontweight="bold",
        )


def scribble(ax, x, y, text, size=17, rotation=-3):
    """A teacher's handwritten note in red pen."""
    ax.text(x, y, text, fontsize=size, color=PEN, family="Kalam", fontweight="bold",
            rotation=rotation, va="center", ha="left")


def title(ax, text, sub=""):
    ax.text(30, 34, text, fontsize=16, fontweight="bold", color=INK, va="center")
    if sub:
        ax.text(30, 60, sub, fontsize=11, color=QUIET, va="center")


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    fig.savefig(path, dpi=100, facecolor="white")
    plt.close(fig)
    print("wrote", path.relative_to(ROOT))


def git_three_areas():
    fig, ax = canvas(1100, 360)
    title(
        ax,
        "Where your code lives in Git",
        "Four places, and one command moves code from each place to the next",
    )
    xs = [30, 300, 570, 840]
    names = ["Working directory", "Staging area", "Local repository", "Remote (GitHub)"]
    lines = [
        ("files you edit", "on your laptop"),
        ("changes chosen", "for the next commit"),
        ("saved history", "folder: .git"),
        ("shared copy", "for the whole team"),
    ]
    fills = ["white", ORANGE_FILL, ACCENT_FILL, GREEN_FILL]
    edges = [EDGE, ORANGE, ACCENT, GREEN]
    for x, n, ln, f, e in zip(xs, names, lines, fills, edges):
        box(ax, x, 120, 210, 100, n, ln, edge=e, fill=f)
    arrow(ax, 240, 170, 300, 170, color=ORANGE)
    arrow(ax, 510, 170, 570, 170, color=ACCENT)
    arrow(ax, 780, 170, 840, 170, color=GREEN)
    for cx, label, color in [
        (270, "git add", ORANGE),
        (540, "git commit", ACCENT),
        (810, "git push", GREEN),
    ]:
        ax.text(
            cx,
            100,
            label,
            ha="center",
            fontsize=11,
            color=color,
            family="monospace",
            fontweight="bold",
        )
    arrow(ax, 945, 225, 135, 225, "", color=PURPLE, rad=-0.18)
    ax.text(
        550,
        318,
        "git pull  =  git fetch + git merge  (brings the team's work back down)",
        ha="center",
        fontsize=11,
        color=PURPLE,
        family="monospace",
        fontweight="bold",
    )
    scribble(ax, 760, 64, "4 places, 3 commands!")
    save(fig, "git_three_areas.png")


def commit_dots(ax, xs, y, color, labels=None):
    for i, x in enumerate(xs):
        ax.add_patch(plt.Circle((x, y), 13, color=color, zorder=3))
        if labels:
            ax.text(
                x,
                y + 32,
                labels[i],
                ha="center",
                fontsize=10,
                color=QUIET,
                family="monospace",
            )


def git_branching():
    fig, ax = canvas(1100, 330)
    title(
        ax,
        "A branch is a safe copy of history you can change freely",
        "main stays stable while feature/login is built, then the two are merged",
    )
    main_y, feat_y = 130, 245
    ax.plot([80, 1010], [main_y, main_y], color=ACCENT, lw=3, zorder=1)
    ax.plot(
        [330, 380, 780, 830],
        [main_y, feat_y, feat_y, main_y],
        color=GREEN,
        lw=3,
        zorder=1,
    )
    commit_dots(
        ax,
        [130, 230, 330, 530, 860, 960],
        main_y,
        ACCENT,
        ["A", "B", "C", "D", "M", "E"],
    )
    commit_dots(ax, [430, 580, 730], feat_y, GREEN, ["F1", "F2", "F3"])
    ax.text(1030, main_y + 5, "main", fontsize=12, color=ACCENT, fontweight="bold")
    ax.text(
        600,
        feat_y + 62,
        "feature/login",
        fontsize=12,
        color=GREEN,
        fontweight="bold",
        ha="center",
    )
    ax.text(
        330,
        main_y - 34,
        "git switch -c feature/login",
        ha="center",
        fontsize=10.5,
        color=GREEN,
        family="monospace",
        fontweight="bold",
    )
    ax.text(
        860,
        main_y - 34,
        "git merge feature/login",
        ha="center",
        fontsize=10.5,
        color=PURPLE,
        family="monospace",
        fontweight="bold",
    )
    ax.text(860, main_y + 56, "merge commit", ha="center", fontsize=10, color=PURPLE)
    scribble(ax, 50, 300, "a branch is just a sticky label")
    save(fig, "git_branching.png")


def merge_vs_rebase():
    fig, ax = canvas(1100, 420)
    title(
        ax,
        "Merge keeps history as it happened; rebase rewrites it into one straight line",
        "Same starting point: main got commit D while you made F1 and F2 on your branch",
    )
    ax.text(
        275,
        110,
        "git merge",
        ha="center",
        fontsize=13,
        color=PURPLE,
        fontweight="bold",
        family="monospace",
    )
    ax.plot([60, 500], [170, 170], color=ACCENT, lw=3)
    ax.plot([200, 240, 380, 420], [170, 270, 270, 170], color=GREEN, lw=3)
    commit_dots(ax, [100, 200, 300, 420], 170, ACCENT, ["B", "C", "D", "M"])
    commit_dots(ax, [270, 350], 270, GREEN, ["F1", "F2"])
    ax.text(
        275,
        360,
        "+ true record of parallel work",
        ha="center",
        fontsize=11,
        color=GREEN,
    )
    ax.text(
        275, 384, "- history graph gets busy", ha="center", fontsize=11, color=ORANGE
    )
    ax.plot([550, 550], [100, 400], color=EDGE, lw=1, ls="--")
    ax.text(
        825,
        110,
        "git rebase main",
        ha="center",
        fontsize=13,
        color=PURPLE,
        fontweight="bold",
        family="monospace",
    )
    ax.plot([620, 1040], [170, 170], color=ACCENT, lw=3)
    commit_dots(ax, [660, 760, 860], 170, ACCENT, ["B", "C", "D"])
    commit_dots(ax, [950, 1040], 170, GREEN, ["F1'", "F2'"])
    ax.text(
        825,
        230,
        "F1 and F2 are copied on top of D (new IDs)",
        ha="center",
        fontsize=11,
        color=QUIET,
    )
    ax.text(
        825, 360, "+ clean, straight history", ha="center", fontsize=11, color=GREEN
    )
    ax.text(
        825,
        384,
        "- never rebase commits others already pulled",
        ha="center",
        fontsize=11,
        color=ORANGE,
    )
    scribble(ax, 600, 296, "rebase only YOUR commits!", size=16)
    save(fig, "merge_vs_rebase.png")


def team_workflow():
    fig, ax = canvas(1100, 430)
    title(
        ax,
        "How a team ships one change on GitHub",
        "Nobody pushes straight to main: every change goes through a branch and a pull request",
    )
    steps = [
        ("1. Pull", ("git pull",)),
        ("2. Branch", ("git switch -c", "fix/typo")),
        ("3. Commit", ("git add .", "git commit")),
        ("4. Push", ("git push -u", "origin fix/typo")),
    ]
    for i, (name, lines) in enumerate(steps):
        box(ax, 30 + i * 270, 100, 230, 100, name, lines)
        if i < 3:
            arrow(ax, 260 + i * 270, 150, 300 + i * 270, 150)
    steps2 = [
        ("8. Repeat", ("next task",), "white", EDGE),
        ("7. Pull main", ("everyone updates",), "white", EDGE),
        ("6. Merge", ("into main",), GREEN_FILL, GREEN),
        ("5. Pull request", ("review + CI checks",), ACCENT_FILL, ACCENT),
    ]
    for i, (name, lines, fill, edge) in enumerate(steps2):
        box(ax, 30 + i * 270, 280, 230, 100, name, lines, edge=edge, fill=fill)
        if i < 3:
            arrow(ax, 300 + i * 270, 330, 260 + i * 270, 330)
    arrow(ax, 925, 200, 925, 280)
    arrow(ax, 145, 280, 145, 200)
    ax.text(985, 245, "open PR", fontsize=10.5, color=QUIET)
    ax.text(
        935,
        405,
        "reviewer asks for changes? commit again on the same branch",
        ha="right",
        fontsize=10.5,
        color=ORANGE,
    )
    scribble(ax, 300, 242, "never push straight to main!", size=16, rotation=-2)
    save(fig, "team_workflow.png")


def conda_envs():
    fig, ax = canvas(1100, 440)
    title(
        ax,
        "One laptop, many isolated Python environments",
        "Each project gets its own Python version and packages, so one project cannot break another",
    )
    ax.add_patch(
        FancyBboxPatch(
            (30, 90),
            1040,
            280,
            boxstyle="round,pad=0,rounding_size=14",
            linewidth=1.6,
            edgecolor=EDGE,
            facecolor="#f8fafc",
        )
    )
    ax.text(
        50,
        116,
        "Your computer  (Anaconda or Miniconda installed once)",
        fontsize=12,
        color=INK,
        fontweight="bold",
    )
    envs = [
        (
            "base",
            ("conda itself", "do not install", "project packages here"),
            "white",
            EDGE,
        ),
        (
            "what-broke-next",
            ("python 3.12", "numpy, matplotlib", "jupyterlab, ruff"),
            ACCENT_FILL,
            ACCENT,
        ),
        (
            "old-thesis",
            ("python 3.9", "tensorflow 2.10", "pandas 1.5"),
            GREEN_FILL,
            GREEN,
        ),
        (
            "llm-lab",
            ("python 3.11", "torch + cuda", "transformers, peft"),
            PURPLE_FILL,
            PURPLE,
        ),
    ]
    for i, (name, lines, fill, edge) in enumerate(envs):
        box(ax, 50 + i * 255, 140, 230, 150, name, lines, edge=edge, fill=fill)
    ax.text(
        550,
        330,
        "conda activate what-broke-next   switches which box your terminal and Jupyter use",
        ha="center",
        fontsize=11,
        color=ACCENT,
        family="monospace",
        fontweight="bold",
    )
    scribble(ax, 50, 408, "base is for conda only. Never install projects there!", size=16, rotation=-1)
    save(fig, "conda_envs.png")


def journey():
    fig, ax = canvas(1100, 300)
    title(
        ax, "The storyline of this book: every era starts where the previous one broke"
    )
    eras = [
        ("Classical ML", "1936-1990s"),
        ("Perceptron", "1958"),
        ("Backprop", "1986"),
        ("Deep learning", "2012"),
        ("Embeddings", "2013"),
        ("RNN / LSTM", "1997-2014"),
        ("Transformers", "2017"),
        ("LLMs / GenAI", "2020-22"),
        ("RAG + Agents", "2020-25"),
        ("Agent Skills", "2025"),
    ]
    w, gap = 88, 18.5
    for i, (name, year) in enumerate(eras):
        x = 30 + i * (w + gap)
        last = i == len(eras) - 1
        ax.add_patch(
            FancyBboxPatch(
                (x, 100),
                w,
                110,
                boxstyle="round,pad=0,rounding_size=10",
                linewidth=1.6,
                edgecolor=ACCENT if last else EDGE,
                facecolor=ACCENT_FILL if last else "white",
            )
        )
        ax.text(
            x + w / 2,
            140,
            name.replace(" ", "\n", 1) if len(name) > 11 else name,
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold",
            color=INK,
        )
        ax.text(x + w / 2, 188, year, ha="center", fontsize=9.5, color=QUIET)
        if not last:
            arrow(ax, x + w, 155, x + w + gap, 155)
    ax.text(
        550,
        255,
        "Each arrow is a chapter that opens with the problem the previous idea could not solve.",
        ha="center",
        fontsize=11,
        color=QUIET,
    )
    save(fig, "journey.png")


def vscode_layout():
    fig, ax = canvas(1100, 560)
    title(
        ax,
        "The five areas of the VS Code window",
        "A schematic map (not a screenshot): learn the names, because every guide uses them",
    )
    x0, y0, w, h = 30, 85, 1040, 440
    ax.add_patch(
        FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=10",
                       linewidth=1.6, edgecolor=EDGE, facecolor="#f8fafc")
    )
    # 1 activity bar
    ax.add_patch(FancyBboxPatch((x0 + 10, y0 + 10), 60, h - 60,
                                boxstyle="round,pad=0,rounding_size=8", linewidth=1.6,
                                edgecolor=PURPLE, facecolor=PURPLE_FILL))
    ax.text(x0 + 40, y0 + 40, "1", ha="center", fontsize=16, fontweight="bold", color=PURPLE)
    ax.text(x0 + 40, y0 + 62, "Activity", ha="center", fontsize=9, color=PURPLE)
    ax.text(x0 + 40, y0 + 76, "bar", ha="center", fontsize=9, color=PURPLE)
    for i, label in enumerate(["Files", "Search", "Git", "Run", "Ext."]):
        ax.text(x0 + 40, y0 + 120 + i * 50, label, ha="center", fontsize=9.5, color=QUIET)
    # 2 side bar
    box(ax, x0 + 80, y0 + 10, 230, h - 60, "2. Side bar",
        ("Explorer: your files", "Source Control: Git", "Extensions"), edge=GREEN, fill=GREEN_FILL)
    # 3 editor
    box(ax, x0 + 320, y0 + 10, 710, 240, "3. Editor",
        ("notebooks and .py files, in tabs", "kernel picker at the top right"),
        edge=ACCENT, fill=ACCENT_FILL)
    # 4 panel
    box(ax, x0 + 320, y0 + 260, 710, 120, "4. Panel",
        ("Terminal | Problems | Output | Debug Console",), edge=ORANGE, fill=ORANGE_FILL)
    # 5 status bar
    ax.add_patch(FancyBboxPatch((x0 + 10, y0 + h - 40), w - 20, 30,
                                boxstyle="round,pad=0,rounding_size=6", linewidth=1.6,
                                edgecolor=INK, facecolor="#e4e7eb"))
    ax.text(x0 + 30, y0 + h - 20, "5. Status bar:  branch name   |   errors and warnings   |   "
            "Python interpreter   |   line, column",
            fontsize=10.5, color=INK, va="center", family="monospace")
    scribble(ax, 420, 250, "you will live here", size=20)
    save(fig, "vscode_layout.png")


def three_pythons():
    fig, ax = canvas(1100, 450)
    title(
        ax,
        "Three places choose a Python in VS Code, and all three must match",
        "Most \"it is installed but not found\" errors come from one of them pointing elsewhere",
    )
    items = [
        ("Interpreter", "Ctrl+Shift+P > Python: Select Interpreter", "used by .py files, linting, debugging"),
        ("Notebook kernel", "Select Kernel, top right of the notebook", "used by every .ipynb cell"),
        ("Terminal", "conda activate what-broke-next", "used by pip, git and python commands"),
    ]
    for i, (name, how, use) in enumerate(items):
        y = 95 + i * 100
        box(ax, 40, y, 420, 84, name, (how, use))
        arrow(ax, 460, y + 42, 720, 235, color=ACCENT)
    box(ax, 720, 180, 340, 110, "what-broke-next",
        ("envs/what-broke-next/", "python 3.12"), edge=ACCENT, fill=ACCENT_FILL)
    ax.text(550, 420, "Check: run  import sys; print(sys.executable)  in each one. "
            "All three paths should end in envs/what-broke-next.",
            ha="center", fontsize=11, color=INK)
    scribble(ax, 740, 345, "all three must match!", size=17)
    save(fig, "vscode_three_pythons.png")


def grid(ax, x, y, rows, cols, cell, edge, fill, label_rows=None, label_cols=None):
    for r in range(rows):
        for c in range(cols):
            ax.add_patch(plt.Rectangle((x + c * cell, y + r * cell), cell, cell,
                                       facecolor=fill, edgecolor=edge, linewidth=1.2))
    if label_rows:
        ax.text(x - 12, y + rows * cell / 2, label_rows, ha="right", va="center",
                fontsize=11, color=INK, fontweight="bold")
    if label_cols:
        ax.text(x + cols * cell / 2, y + rows * cell + 22, label_cols, ha="center",
                fontsize=11, color=INK, fontweight="bold")


def matmul_shapes():
    fig, ax = canvas(1100, 430)
    title(ax, "Matrix multiplication: the inner sizes must match, the outer sizes survive",
          "(n x d) @ (d x k) = (n x k).  Each output cell is one dot product of a row and a column.")
    cell = 34
    # X: 5 x 3
    grid(ax, 90, 120, 5, 3, cell, ACCENT, ACCENT_FILL, "n = 5\nstudents", "d = 3 features")
    for c in range(3):
        ax.add_patch(plt.Rectangle((90 + c * cell, 120 + 1 * cell), cell, cell,
                                   facecolor="#bcd0fb", edgecolor=ACCENT, linewidth=2))
    ax.text(245, 205, "@", fontsize=26, ha="center", va="center", color=INK)
    # W: 3 x 2
    grid(ax, 350, 154, 3, 2, cell, GREEN, GREEN_FILL, "d = 3", "k = 2 scores")
    for r in range(3):
        ax.add_patch(plt.Rectangle((350 + 1 * cell, 154 + r * cell), cell, cell,
                                   facecolor="#b9e4c6", edgecolor=GREEN, linewidth=2))
    ax.text(475, 205, "=", fontsize=26, ha="center", va="center", color=INK)
    # Y: 5 x 2
    grid(ax, 560, 120, 5, 2, cell, PURPLE, PURPLE_FILL, "n = 5", "k = 2")
    ax.add_patch(plt.Rectangle((560 + 1 * cell, 120 + 1 * cell), cell, cell,
                               facecolor="#d6c5fb", edgecolor=PURPLE, linewidth=2.4))
    for gx, name in [(141, "X"), (384, "W"), (594, "Y")]:
        ax.text(gx, 104, name, ha="center", fontsize=14, fontweight="bold", color=INK)
    ax.text(700, 150, "highlighted cell =", fontsize=11, color=INK)
    ax.text(700, 172, "row 2 of X  .  column 2 of W", fontsize=11, color=PURPLE,
            family="monospace", fontweight="bold")
    ax.text(700, 206, "= x21*w12 + x22*w22 + x23*w32", fontsize=11, color=QUIET,
            family="monospace")
    ax.text(700, 250, "shape check:", fontsize=11, color=INK)
    ax.text(700, 272, "(5 x 3) @ (3 x 2)", fontsize=12, color=INK, family="monospace")
    ax.text(700, 296, "inner sizes 3 and 3 match", fontsize=11, color=ORANGE)
    ax.text(700, 320, "result: (5 x 2)", fontsize=12, color=PURPLE, family="monospace",
            fontweight="bold")
    ax.text(550, 400, "In a neural network, X is a batch of inputs, W is a layer's weights, "
            "and X @ W scores every input in one step.",
            ha="center", fontsize=11, color=QUIET)
    save(fig, "matmul_shapes.png")


if __name__ == "__main__":
    matmul_shapes()
    vscode_layout()
    three_pythons()
    git_three_areas()
    git_branching()
    merge_vs_rebase()
    team_workflow()
    conda_envs()
    journey()
