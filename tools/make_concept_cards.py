"""Generate the picture-first concept cards used in the notebooks.

Every card explains one idea with real numbers before any symbol appears, then shows the
formula at the bottom in the same colours as the picture. Run from the repository root:

    python tools/make_concept_cards.py

Cards are written to assets/cards/.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "cards"
FONTS = ROOT / "assets" / "fonts"
for _font in ("Kalam-Regular.ttf", "Kalam-Bold.ttf"):
    matplotlib.font_manager.fontManager.addfont(str(FONTS / _font))
PEN = "#e11d48"  # teacher's red pen for handwritten notes

INK, QUIET, RULE = "#1f2933", "#52606d", "#cbd2d9"
BLUE, BLUE_F = "#2563eb", "#e3ecfd"
GREEN, GREEN_F = "#15803d", "#e3f4e8"
PURPLE, PURPLE_F = "#7c3aed", "#efe9fd"
ORANGE, ORANGE_F = "#c2410c", "#fdeee5"
GREY_F = "#f1f3f5"

W = 1100  # every card is 1100 units wide; height varies


def card(height, title, subtitle):
    fig = plt.figure(figsize=(W / 100, height / 100), dpi=110)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(height, 0)
    ax.axis("off")
    ax.text(40, 42, title, fontsize=19, fontweight="bold", color=INK, va="center")
    ax.text(40, 74, subtitle, fontsize=12.5, color=QUIET, va="center")
    return fig, ax


def cell(ax, x, y, w, h, text, edge, fill, size=15, bold=True, color=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=8",
                                lw=1.8, edgecolor=edge, facecolor=fill))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            fontweight="bold" if bold else "normal", color=color)


def formula(fig, ax, y, parts, label="Written the way papers write it:", size=15):
    """A colour-matched formula strip at the bottom of a card."""
    ax.plot([40, W - 40], [y - 48, y - 48], color=RULE, lw=1)
    ax.text(40, y - 22, label, fontsize=12, color=QUIET, va="center")
    renderer = fig.canvas.get_renderer()
    x = 40
    for text, color in parts:
        t = ax.text(x, y + 8, text, fontsize=size, color=color, family="monospace",
                    fontweight="bold", va="center")
        bb = t.get_window_extent(renderer=renderer).transformed(ax.transData.inverted())
        x = bb.x1


def scribble(ax, x, y, text, rotation=-3, size=17, color=PEN, arrow_to=None, rad=0.25, arrow_from=None):
    """A handwritten teacher's note, optionally with a curved arrow pointing at something."""
    ax.text(x, y, text, fontsize=size, color=color, family="Kalam", fontweight="bold",
            rotation=rotation, va="center", ha="left")
    if arrow_to is not None:
        ax.annotate("", xy=arrow_to, xytext=arrow_from or (x - 6, y),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.8,
                                    connectionstyle=f"arc3,rad={rad}", mutation_scale=16))


def inset(fig, height, x, y, w, h):
    """An inset axes positioned in card units (x, y = top-left corner)."""
    return fig.add_axes([x / W, 1 - (y + h) / height, w / W, h / height])


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    print("wrote", path.relative_to(ROOT))


# --------------------------------------------------------------------------- cards
def vector_two_views():
    H = 610
    fig, ax = card(H, "A vector is a row of numbers, and also an arrow",
                   "The same three numbers describe Riya in a register and a point in space")
    headers = ["Name", "Hours\nstudied", "Hours\nslept", "Attendance\n%"]
    rows = [["Riya", "6", "7", "90"], ["Arjun", "5", "8", "85"]]
    xs, cw = [40, 150, 250, 350], [105, 95, 95, 115]
    for x, w_, h in zip(xs, cw, headers):
        cell(ax, x, 110, w_, 58, h, QUIET, GREY_F, size=11.5)
    for r, row in enumerate(rows):
        y = 176 + r * 52
        hl = r == 0
        for x, w_, v in zip(xs, cw, row):
            cell(ax, x, y, w_, 44, v, BLUE if hl else RULE, BLUE_F if hl else "white",
                 size=14, bold=hl)
    ax.text(40, 318, "Riya's row as a vector:", fontsize=13, color=INK)
    ax.text(40, 352, "riya = [6, 7, 90]", fontsize=18, color=BLUE, family="monospace",
            fontweight="bold")
    ax.text(40, 392, "3 numbers, so its dimension is 3.", fontsize=12.5, color=QUIET)
    ax.text(40, 418, "Each position always means the same feature.", fontsize=12.5, color=QUIET)

    ia = inset(fig, H, 620, 100, 420, 360)
    ia.quiver(0, 0, 6, 7, angles="xy", scale_units="xy", scale=1, color=BLUE, width=0.012)
    ia.quiver(0, 0, 5, 8, angles="xy", scale_units="xy", scale=1, color=GREEN, width=0.012)
    ia.scatter([6, 5], [7, 8], color=[BLUE, GREEN], zorder=3)
    ia.text(6.25, 6.6, "Riya (6, 7)", color=BLUE, fontsize=11.5, fontweight="bold")
    ia.text(2.4, 8.4, "Arjun (5, 8)", color=GREEN, fontsize=11.5, fontweight="bold")
    ia.set_xlim(0, 10)
    ia.set_ylim(0, 10)
    ia.set_xlabel("hours studied")
    ia.set_ylabel("hours slept")
    ia.grid(alpha=0.3)
    ia.set_aspect("equal")
    ax.text(830, 548, "Only the first two numbers are drawn, because paper is flat.",
            ha="center", fontsize=11.5, color=QUIET)
    ax.text(830, 574, "A computer treats 3, 768 or 4,096 numbers exactly the same way.",
            ha="center", fontsize=11.5, color=QUIET)
    scribble(ax, 350, 356, "same Riya, two views!", arrow_to=(245, 222), rad=0.3)
    save(fig, "vector_two_views.png")


def norms_grid():
    H = 640
    fig, ax = card(H, "How long is the trip from (0, 0) to (3, 4)? Three honest answers",
                   "A norm measures the size of a vector. Which one you use depends on the question")
    ia = inset(fig, H, 40, 105, 360, 360)
    ia.set_xticks(range(0, 6))
    ia.set_yticks(range(0, 6))
    ia.grid(color="#9aa5b1", lw=1)
    ia.plot([0, 3], [0, 4], color=BLUE, lw=4, label="L2")
    ia.plot([0, 3], [0, 0], color=ORANGE, lw=4, ls="--")
    ia.plot([3, 3], [0, 4], color=PURPLE, lw=6, alpha=0.5)
    ia.plot([3, 3], [0, 4], color=ORANGE, lw=4, ls="--")
    ia.scatter([0, 3], [0, 4], color=INK, zorder=3, s=40)
    ia.text(0.1, -0.45, "start", fontsize=10, color=INK)
    ia.text(3.1, 4.15, "college gate (3, 4)", fontsize=10, color=INK)
    ia.set_xlim(-0.3, 5)
    ia.set_ylim(-0.6, 5)
    ia.set_aspect("equal")

    rows = [
        (BLUE, BLUE_F, "L2  (Euclidean)", "A bird flies straight", "sqrt(3x3 + 4x4) = sqrt(25) = 5"),
        (ORANGE, ORANGE_F, "L1  (Manhattan)", "An auto-rickshaw follows the roads", "3 + 4 = 7 blocks"),
        (PURPLE, PURPLE_F, "L-infinity  (max)", "Only the longest single stretch counts", "max(3, 4) = 4"),
    ]
    for i, (edge, fill, name, story, maths) in enumerate(rows):
        y = 110 + i * 118
        ax.add_patch(FancyBboxPatch((440, y), 620, 100, boxstyle="round,pad=0,rounding_size=10",
                                    lw=1.8, edgecolor=edge, facecolor=fill))
        ax.text(460, y + 28, name, fontsize=15, fontweight="bold", color=edge)
        ax.text(460, y + 56, story, fontsize=12.5, color=INK)
        ax.text(460, y + 82, maths, fontsize=13, color=INK, family="monospace", fontweight="bold")
    ax.text(220, 520, "a Chandigarh-style sector grid", ha="center", fontsize=11.5, color=QUIET)
    formula(fig, ax, 600, [
        ("L2 = sqrt(x1^2 + x2^2)", BLUE), ("    ", INK), ("L1 = |x1| + |x2|", ORANGE),
        ("    ", INK), ("Linf = max(|x1|, |x2|)", PURPLE)], size=14)
    scribble(ax, 460, 520, "the bird wins: 5 is less than 7", size=16, rotation=-2)
    save(fig, "norms_grid.png")


def unit_vector():
    H = 560
    fig, ax = card(H, "A unit vector keeps the direction and throws away the length",
                   "Divide every number by the vector's length. The arrow shrinks to length 1 and still points the same way")
    ia = inset(fig, H, 40, 95, 360, 330)
    t = np.linspace(0, 2 * np.pi, 200)
    ia.plot(np.cos(t), np.sin(t), color=RULE, lw=1.5)
    ia.quiver(0, 0, 3, 4, angles="xy", scale_units="xy", scale=1, color="#9aa5b1", width=0.01)
    ia.quiver(0, 0, 0.6, 0.8, angles="xy", scale_units="xy", scale=1, color=BLUE, width=0.016)
    ia.text(3.05, 3.7, "[3, 4]\nlength 5", fontsize=11, color=QUIET)
    ia.text(0.75, 0.55, "[0.6, 0.8]\nlength 1", fontsize=11, color=BLUE, fontweight="bold")
    ia.text(-0.95, -0.35, "circle of\nradius 1", fontsize=9.5, color=QUIET)
    ia.set_xlim(-1.2, 4.2)
    ia.set_ylim(-1.2, 4.6)
    ia.set_aspect("equal")
    ia.grid(alpha=0.3)
    steps = [
        ("1. Find the length", "sqrt(3x3 + 4x4) = 5", INK),
        ("2. Divide each number by it", "[3/5, 4/5] = [0.6, 0.8]", BLUE),
        ("3. Check the new length", "sqrt(0.36 + 0.64) = 1", GREEN),
    ]
    for i, (step, maths, color) in enumerate(steps):
        y = 120 + i * 82
        ax.text(470, y, step, fontsize=14, color=INK, fontweight="bold")
        ax.text(470, y + 32, maths, fontsize=15, color=color, family="monospace", fontweight="bold")
    ax.text(470, 380, "Why bother? Search engines and vector databases store unit", fontsize=12, color=QUIET)
    ax.text(470, 404, "vectors so they can compare directions with one quick step.", fontsize=12, color=QUIET)
    formula(fig, ax, 525, [("x_hat = ", INK), ("x", INK), (" / ", INK), ("||x||", BLUE),
                           ("      (each number divided by the length)", QUIET)], size=14)
    scribble(ax, 470, 452, "same direction, length now exactly 1", size=16, rotation=-2)
    save(fig, "unit_vector.png")


def dot_product_bill():
    H = 640
    fig, ax = card(H, "The dot product is a shopping bill",
                   "Multiply each pair, then add everything up. One number comes out")
    items = ["Rice (kg)", "Oil (litre)", "Bananas (dozen)"]
    q, p = [2, 1, 3], [60, 150, 50]
    x0, w, gap = 250, 160, 40
    ax.text(220, 140, "quantity  a", ha="right", va="center", fontsize=13, color=BLUE, fontweight="bold")
    ax.text(220, 230, "price  b", ha="right", va="center", fontsize=13, color=GREEN, fontweight="bold")
    ax.text(220, 340, "a x b", ha="right", va="center", fontsize=13, color=PURPLE, fontweight="bold")
    for i in range(3):
        x = x0 + i * (w + gap)
        ax.text(x + w / 2, 105, items[i], ha="center", fontsize=11.5, color=QUIET)
        cell(ax, x, 117, w, 46, str(q[i]), BLUE, BLUE_F)
        ax.text(x + w / 2, 187, "x", ha="center", va="center", fontsize=16, color=INK)
        cell(ax, x, 207, w, 46, f"Rs {p[i]}", GREEN, GREEN_F)
        ax.annotate("", xy=(x + w / 2, 315), xytext=(x + w / 2, 257),
                    arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.6))
        cell(ax, x, 317, w, 46, f"{q[i] * p[i]}", PURPLE, PURPLE_F)
        if i < 2:
            ax.text(x + w + gap / 2, 340, "+", ha="center", va="center", fontsize=20, color=INK)
    ax.text(955, 340, "=", ha="center", va="center", fontsize=22, color=INK)
    cell(ax, 975, 311, 105, 58, "420", ORANGE, ORANGE_F, size=20)
    ax.text(1027, 389, "total bill", ha="center", fontsize=12, color=ORANGE, fontweight="bold")
    ax.text(40, 440, "Big quantities of expensive items make a big bill. In AI the same idea scores how strongly",
            fontsize=12.5, color=QUIET)
    ax.text(40, 464, "an input matches a pattern: big numbers in the same places give a big dot product.",
            fontsize=12.5, color=QUIET)
    formula(fig, ax, 590, [
        ("a . b = ", INK), ("a1", BLUE), ("x", INK), ("b1", GREEN), (" + ", INK), ("a2", BLUE),
        ("x", INK), ("b2", GREEN), (" + ", INK), ("a3", BLUE), ("x", INK), ("b3", GREEN),
        ("  =  2x60 + 1x150 + 3x50  =  ", INK), ("420", ORANGE)])
    scribble(ax, 905, 165, "multiply down,\nthen add across", size=15, rotation=-4)
    scribble(ax, 900, 262, "one number out!", size=15, arrow_to=(1027, 306), rad=-0.3, arrow_from=(1040, 275))
    save(fig, "dot_product_bill.png")


def cosine_angles():
    H = 600
    fig, ax = card(H, "Cosine similarity asks one question: do the arrows point the same way?",
                   "It looks only at the angle between two arrows. Their lengths do not matter")
    panels = [
        ("Nearly the same way", [2, 1], [2, 2.4], "close to 1", GREEN),
        ("Right angle", [2, 1], [-1, 2], "0", QUIET),
        ("Nearly opposite", [2, 1], [-2, -0.4], "close to -1", ORANGE),
        ("Short and long,\nsame way", [1, 0.5], [3.2, 1.6], "exactly 1", BLUE),
    ]
    for i, (name, u, v, verdict, color) in enumerate(panels):
        x = 40 + i * 262
        ia = inset(fig, H, x + 10, 140, 220, 220)
        ia.quiver(0, 0, *u, angles="xy", scale_units="xy", scale=1, color=BLUE, width=0.02)
        ia.quiver(0, 0, *v, angles="xy", scale_units="xy", scale=1, color=GREEN, width=0.02)
        ia.set_xlim(-2.6, 3.6)
        ia.set_ylim(-2.6, 3.6)
        ia.set_aspect("equal")
        ia.set_xticks([])
        ia.set_yticks([])
        for s in ia.spines.values():
            s.set_color(RULE)
        ax.text(x + 120, 120, name, ha="center", fontsize=13, fontweight="bold", color=INK,
                va="bottom")
        cos = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
        ax.text(x + 120, 395, f"cos = {cos:.2f}", ha="center", fontsize=15, color=color,
                fontweight="bold", family="monospace")
        ax.text(x + 120, 422, verdict, ha="center", fontsize=12, color=color)
    ax.text(40, 470, "Use it when only the direction carries meaning: a review pasted twice has doubled word counts",
            fontsize=12.5, color=QUIET)
    ax.text(40, 494, "but the same topic, so cosine still says 1.", fontsize=12.5, color=QUIET)
    formula(fig, ax, 565, [("cos(a, b) = ", INK), ("a . b", PURPLE), ("  /  ( ", INK),
                           ("||a||", BLUE), (" x ", INK), ("||b||", GREEN), (" )", INK),
                           ("     dot product divided by both lengths", QUIET)], size=14)
    scribble(ax, 885, 448, "length does not matter!", size=14, rotation=-3)
    save(fig, "cosine_angles.png")


def word_count_vectors():
    H = 620
    fig, ax = card(H, "Shared words make two sentences point the same way",
                   "Each sentence becomes a count vector: one column per word, counting how often it appears")
    vocab = ["cheap", "phone", "battery", "good", "movie"]
    rows = [("s1: cheap phone good battery", [1, 1, 1, 1, 0], BLUE, BLUE_F),
            ("s2: good cheap phone", [1, 1, 0, 1, 0], GREEN, GREEN_F),
            ("s3: good movie", [0, 0, 0, 1, 1], PURPLE, PURPLE_F)]
    x0, cw = 330, 82
    for j, word in enumerate(vocab):
        ax.text(x0 + j * cw + cw / 2, 118, word, ha="center", fontsize=12, color=INK, fontweight="bold")
    for i, (label, vec, edge, fill) in enumerate(rows):
        y = 135 + i * 56
        ax.text(x0 - 15, y + 23, label, ha="right", va="center", fontsize=12.5, color=edge,
                fontweight="bold")
        for j, val in enumerate(vec):
            cell(ax, x0 + j * cw + 4, y, cw - 8, 46, str(val), edge if val else RULE,
                 fill if val else "white", size=15, bold=bool(val), color=INK if val else QUIET)
    for j in (0, 1, 3):  # columns shared by s1 and s2
        ax.add_patch(plt.Rectangle((x0 + j * cw, 128), cw, 120, fill=False, lw=2.4,
                                   edgecolor=ORANGE, ls="--"))
    ax.text(x0 + 2.5 * cw, 316, "dashed: words that s1 and s2 share", ha="center", fontsize=11.5,
            color=ORANGE)
    results = [("s1 vs s2", "3 shared words", "0.87", GREEN),
               ("s1 vs s3", "1 shared word", "0.35", PURPLE)]
    for i, (pair, why, score, color) in enumerate(results):
        y = 120 + i * 88
        cell(ax, 790, y, 270, 76, "", color, "white")
        ax.text(810, y + 26, pair, fontsize=14, fontweight="bold", color=INK)
        ax.text(810, y + 54, why, fontsize=12, color=QUIET)
        ax.text(1045, y + 40, score, ha="right", fontsize=22, fontweight="bold", color=color,
                va="center")
    cell(ax, 40, 360, 1020, 120, "", ORANGE, ORANGE_F)
    ax.text(60, 392, "Where it breaks:  \"cheap phone\"  vs  \"budget mobile\"", fontsize=14,
            fontweight="bold", color=ORANGE)
    ax.text(60, 424, "No word in common, so the cosine is 0, although a person sees the same meaning.",
            fontsize=12.5, color=INK)
    ax.text(60, 452, "Fix (Part VI): learn vectors from data so that synonyms land close together. These are embeddings.",
            fontsize=12.5, color=INK)
    formula(fig, ax, 580, [("s1 . s2 = 1+1+0+1+0 = 3", PURPLE), ("   ||s1|| = 2   ||s2|| = 1.73", BLUE),
                           ("   cos = 3 / (2 x 1.73) = ", INK), ("0.87", GREEN)],
            label="The s1 vs s2 number, worked by hand:", size=13.5)
    scribble(ax, 800, 322, "shared words = bigger cosine", size=14, rotation=-2)
    save(fig, "word_count_vectors.png")


def matmul_rows_meet_columns():
    H = 640
    fig, ax = card(H, "Matrix multiplication: every row meets every column",
                   "Each answer cell is one dot product: one student's row with one score's column of weights")
    X = [["6", "7", "0.9"], ["5", "8", "0.85"]]
    Wm = [["0.5", "0.4"], ["0.3", "-0.5"], ["2.0", "0.0"]]
    Y = [["6.9", "-1.1"], ["6.6", "-2.0"]]
    c = 64
    blocks = [(95, "X  (2 x 3)", "2 students, 3 features"), (350, "W  (3 x 2)", "3 weights, 2 scores"),
              (540, "Y  (2 x 2)", "2 students, 2 scores")]
    widths = [3, 2, 2]
    for (bx, name, sub), n in zip(blocks, widths):
        ax.text(bx + n * c / 2, 108, name, ha="center", fontsize=13, color=INK, fontweight="bold")
        ax.text(bx + n * c / 2, 130, sub, ha="center", fontsize=10.5, color=QUIET)
    for r in range(2):
        ax.text(85, 145 + r * c + (c - 6) / 2, ["Riya", "Arjun"][r], ha="right", va="center",
                fontsize=12, color=QUIET)
        for k in range(3):
            hl = r == 0
            cell(ax, 95 + k * c, 145 + r * c, c - 6, c - 6, X[r][k], BLUE if hl else RULE,
                 BLUE_F if hl else "white", size=13.5, bold=hl)
    ax.text(318, 205, "@", ha="center", va="center", fontsize=26, color=INK)
    for r in range(3):
        for k in range(2):
            hl = k == 0
            cell(ax, 350 + k * c, 145 + r * c, c - 6, c - 6, Wm[r][k], GREEN if hl else RULE,
                 GREEN_F if hl else "white", size=13.5, bold=hl)
    ax.text(350 + c / 2 - 3, 352, "readiness", ha="center", fontsize=10, color=GREEN)
    ax.text(350 + 1.5 * c - 3, 352, "burnout", ha="center", fontsize=10, color=QUIET)
    ax.text(508, 205, "=", ha="center", va="center", fontsize=26, color=INK)
    for r in range(2):
        for k in range(2):
            hl = r == 0 and k == 0
            cell(ax, 540 + k * c, 145 + r * c, c - 6, c - 6, Y[r][k], PURPLE if hl else RULE,
                 PURPLE_F if hl else "white", size=13.5, bold=hl)
    ex = 710
    ax.text(ex, 150, "The purple cell, by hand:", fontsize=13, color=INK, fontweight="bold")
    renderer = fig.canvas.get_renderer()
    x = ex
    for text, color in [("Riya's row ", BLUE), ("meets the ", INK), ("readiness column", GREEN)]:
        t = ax.text(x, 180, text, fontsize=12.5, color=color, fontweight="bold")
        x = t.get_window_extent(renderer=renderer).transformed(ax.transData.inverted()).x1
    for i, line in enumerate(["6   x 0.5 = 3.0", "7   x 0.3 = 2.1", "0.9 x 2.0 = 1.8"]):
        ax.text(ex, 215 + 28 * i, line, fontsize=14, family="monospace", color=INK)
    ax.plot([ex, ex + 190], [285, 285], color=INK, lw=1)
    ax.text(ex, 310, "add them  = 6.9", fontsize=14, family="monospace", color=PURPLE,
            fontweight="bold")
    cell(ax, 40, 400, 1020, 96, "", QUIET, GREY_F)
    ax.text(60, 432, "Size rule: (2 x 3) @ (3 x 2) gives (2 x 2).", fontsize=13.5, color=INK,
            fontweight="bold")
    ax.text(60, 462, "The middle numbers must match (3 features and 3 weights). The outer numbers give the answer's shape.",
            fontsize=12.5, color=INK)
    formula(fig, ax, 590, [("Y[i, j] = ", INK), ("row i of X", BLUE), ("  .  ", INK),
                           ("column j of W", GREEN), ("      this is all a neural layer does", QUIET)],
            size=14)
    scribble(ax, 720, 370, "row meets column, every single time!", size=15, rotation=-2)
    save(fig, "matmul_rows_meet_columns.png")

# ------------------------------------------------------------ chapter I.2 cards
def transpose_flip():
    H = 520
    fig, ax = card(H, "The transpose flips a table: rows become columns",
                   "Same numbers, turned on their side. Row 1 becomes column 1, row 2 becomes column 2")
    X = [["6", "7", "0.9"], ["5", "8", "0.85"]]
    c = 70
    ax.text(100 + 1.5 * c, 118, "X   (2 x 3)", ha="center", fontsize=14, fontweight="bold", color=INK)
    for r in range(2):
        for k in range(3):
            edge, fill = (BLUE, BLUE_F) if r == 0 else (GREEN, GREEN_F)
            cell(ax, 100 + k * c, 135 + r * c, c - 6, c - 6, X[r][k], edge, fill, size=15)
    ax.text(90, 135 + 32, "Riya", ha="right", va="center", fontsize=11.5, color=BLUE)
    ax.text(90, 205 + 32, "Arjun", ha="right", va="center", fontsize=11.5, color=GREEN)
    ax.annotate("", xy=(560, 210), xytext=(340, 210),
                arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=2.5, mutation_scale=22))
    ax.text(450, 190, "transpose", ha="center", fontsize=13, color=PURPLE, fontweight="bold")
    ax.text(450, 240, "X.T", ha="center", fontsize=15, color=PURPLE, family="monospace",
            fontweight="bold")
    ax.text(600 + c, 118, "X.T   (3 x 2)", ha="center", fontsize=14, fontweight="bold", color=INK)
    for r in range(3):
        for k in range(2):
            edge, fill = (BLUE, BLUE_F) if k == 0 else (GREEN, GREEN_F)
            cell(ax, 600 + k * c, 135 + r * c, c - 6, c - 6, X[k][r], edge, fill, size=15)
    ax.text(830, 170, "Riya's row is now", fontsize=12.5, color=INK)
    ax.text(830, 194, "the first column.", fontsize=12.5, color=BLUE, fontweight="bold")
    ax.text(830, 240, "Shape (2 x 3)", fontsize=12.5, color=INK)
    ax.text(830, 264, "becomes (3 x 2).", fontsize=12.5, color=INK)
    ax.text(40, 400, "Why it matters: to compare every row with every other row you need X @ X.T,",
            fontsize=12.5, color=QUIET)
    ax.text(40, 424, "and attention in transformers needs Q @ K.T. Transpose is how shapes are made to fit.",
            fontsize=12.5, color=QUIET)
    formula(fig, ax, 485, [("(X.T)[i, j] = X[j, i]", PURPLE),
                           ("      row and column numbers swap places", QUIET)], size=14)
    scribble(ax, 360, 300, "just tip it on its side!", size=15, rotation=-3)
    save(fig, "transpose_flip.png")


HOUSE = np.array([[0, 0], [1, 0], [1, 1], [0.5, 1.5], [0, 1], [0, 0]]).T


def matrix_transforms():
    H = 560
    fig, ax = card(H, "A matrix is a machine that moves every point",
                   "Multiply each corner of the little house by the matrix and redraw it")
    mats = [("Identity: nothing moves", [[1, 0], [0, 1]], QUIET),
            ("Stretch sideways x2", [[2, 0], [0, 1]], BLUE),
            ("Rotate 90 degrees", [[0, -1], [1, 0]], GREEN),
            ("Shear (slant)", [[1, 1], [0, 1]], PURPLE)]
    for i, (name, m, color) in enumerate(mats):
        x = 40 + i * 262
        ia = inset(fig, H, x + 10, 140, 220, 220)
        ia.fill(*HOUSE, color="#d9dee3", alpha=0.6)
        moved = np.array(m) @ HOUSE
        ia.fill(*moved, color=color, alpha=0.35)
        ia.plot(*moved, color=color, lw=2)
        ia.set_xlim(-1.8, 2.8)
        ia.set_ylim(-0.8, 2.6)
        ia.set_aspect("equal")
        ia.grid(alpha=0.3)
        ia.set_xticks([])
        ia.set_yticks([])
        ax.text(x + 120, 118, name, ha="center", fontsize=12.5, fontweight="bold", color=INK)
        ax.text(x + 120, 395, f"[[{m[0][0]}, {m[0][1]}],", ha="center", fontsize=13,
                family="monospace", color=color, fontweight="bold")
        ax.text(x + 120, 420, f" [{m[1][0]}, {m[1][1]}]]", ha="center", fontsize=13,
                family="monospace", color=color, fontweight="bold")
    ax.text(40, 470, "Grey: the house before.  Colour: after.  The identity matrix is the 'multiply by 1' of matrices.",
            fontsize=12.5, color=QUIET)
    formula(fig, ax, 525, [("new point = ", INK), ("M", PURPLE), (" @ ", INK), ("old point", QUIET),
                           ("      e.g.  [[2,0],[0,1]] @ [1, 1] = [2, 1]", BLUE)], size=13.5)
    scribble(ax, 800, 58, "matrices move space!", size=16, rotation=2)
    save(fig, "matrix_transforms.png")


def inverse_bills():
    H = 640
    fig, ax = card(H, "The inverse is an undo button: recover the prices from two bills",
                   "Two shops, same prices, different baskets. Can we work out the price of each item?")
    cell(ax, 40, 110, 480, 92, "", BLUE, BLUE_F)
    ax.text(60, 140, "Shop 1 bill", fontsize=13, fontweight="bold", color=BLUE)
    ax.text(60, 176, "2 kg rice + 1 L oil = Rs 270", fontsize=14, family="monospace", color=INK)
    cell(ax, 40, 218, 480, 92, "", GREEN, GREEN_F)
    ax.text(60, 248, "Shop 2 bill", fontsize=13, fontweight="bold", color=GREEN)
    ax.text(60, 284, "1 kg rice + 1 L oil = Rs 210", fontsize=14, family="monospace", color=INK)
    ax.text(580, 140, "Written with a matrix:", fontsize=13, color=INK, fontweight="bold")
    ax.text(580, 182, "[[2, 1],    [rice,    [270,", fontsize=15, family="monospace", color=INK)
    ax.text(580, 208, " [1, 1]]  @  oil ]  =   210]", fontsize=15, family="monospace", color=INK)
    ax.text(580, 245, "    A     @   x     =    b", fontsize=15, family="monospace", color=PURPLE,
            fontweight="bold")
    ax.text(580, 290, "A mixes the prices into bills.", fontsize=12.5, color=QUIET)
    ax.text(40, 360, "Undo the mixing:  x = A_inverse @ b", fontsize=15, fontweight="bold", color=PURPLE)
    ax.text(40, 398, "A_inverse = [[1, -1], [-1, 2]]   (check: A @ A_inverse gives the identity)",
            fontsize=13, family="monospace", color=INK)
    ax.text(40, 438, "rice =  1 x 270  -  1 x 210 =  60", fontsize=15, family="monospace", color=BLUE,
            fontweight="bold")
    ax.text(40, 470, "oil  = -1 x 270  +  2 x 210 = 150", fontsize=15, family="monospace", color=GREEN,
            fontweight="bold")
    cell(ax, 640, 410, 420, 76, "", ORANGE, ORANGE_F)
    ax.text(660, 440, "Same prices as the Chapter I.1 bill:", fontsize=12.5, color=INK)
    ax.text(660, 468, "rice Rs 60, oil Rs 150", fontsize=14, color=ORANGE, fontweight="bold")
    formula(fig, ax, 590, [("A @ x = b", INK), ("   =>   ", QUIET), ("x = A^-1 @ b", PURPLE),
                           ("      only works if A has an inverse (next card)", QUIET)], size=14)
    scribble(ax, 40, 525, "check: 2 x 60 + 150 = 270, correct!", size=15, rotation=-1)
    save(fig, "inverse_bills.png")


def determinant_area():
    H = 560
    fig, ax = card(H, "The determinant tells how much a matrix stretches area",
                   "Watch what happens to a 1 x 1 square. If the area becomes 0, there is no undo")
    cases = [("[[2, 0], [0, 3]]", [[2, 0], [0, 3]], "area 1  ->  area 6", "det = 6", GREEN),
             ("[[2, 1], [1, 1]]", [[2, 1], [1, 1]], "area 1  ->  area 1", "det = 1", BLUE),
             ("[[1, 2], [2, 4]]", [[1, 2], [2, 4]], "square squashed flat", "det = 0", ORANGE)]
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]).T
    for i, (label, m, story, det, color) in enumerate(cases):
        x = 40 + i * 350
        ia = inset(fig, H, x + 30, 125, 260, 240)
        ia.fill(*sq, color="#d9dee3", alpha=0.7)
        moved = np.array(m) @ sq
        ia.fill(*moved, color=color, alpha=0.3)
        ia.plot(*moved, color=color, lw=2.5)
        ia.set_xlim(-0.5, 3.6)
        ia.set_ylim(-0.5, 6.2)
        ia.grid(alpha=0.3)
        ia.set_xticks([])
        ia.set_yticks([])
        ax.text(x + 160, 112, label, ha="center", fontsize=13, family="monospace", color=color,
                fontweight="bold")
        ax.text(x + 160, 395, story, ha="center", fontsize=12.5, color=INK)
        ax.text(x + 160, 425, det, ha="center", fontsize=16, family="monospace", color=color,
                fontweight="bold")
    ax.text(750, 452, "no inverse: two different", ha="center", fontsize=11.5, color=ORANGE)
    ax.text(750, 472, "points land on the same spot", ha="center", fontsize=11.5, color=ORANGE)
    formula(fig, ax, 525, [("det([[a, b], [c, d]]) = ", INK), ("a x d", BLUE), (" - ", INK),
                           ("b x c", GREEN), ("     e.g.  2x1 - 1x1 = 1", QUIET)], size=14)
    scribble(ax, 60, 455, "area 0 = no way back", size=15, rotation=-3)
    save(fig, "determinant_area.png")


def rank_redundant():
    H = 600
    fig, ax = card(H, "Rank counts the columns that carry new information",
                   "A column you can rebuild from the others adds nothing new, so it does not raise the rank")
    headers = ["Maths\n(out of 50)", "Maths\n(%)", "Physics\n(out of 50)"]
    rows = [["40", "80", "35"], ["25", "50", "30"], ["45", "90", "20"]]
    names = ["Riya", "Arjun", "Meena"]
    x0, cw = 140, 150
    colors = [(BLUE, BLUE_F), (ORANGE, ORANGE_F), (GREEN, GREEN_F)]
    for j, h in enumerate(headers):
        cell(ax, x0 + j * cw, 105, cw - 10, 56, h, colors[j][0], colors[j][1], size=11.5)
    for i, row in enumerate(rows):
        ax.text(x0 - 15, 192 + i * 52, names[i], ha="right", va="center", fontsize=12, color=QUIET)
        for j, v in enumerate(row):
            cell(ax, x0 + j * cw, 170 + i * 52, cw - 10, 44, v, colors[j][0], "white", size=14)
    ax.text(x0 + 1.5 * cw - 5, 350, "Maths % = 2 x (Maths out of 50) for every student",
            ha="center", fontsize=12.5, color=ORANGE, fontweight="bold")
    cell(ax, 640, 110, 420, 190, "", PURPLE, PURPLE_F)
    ax.text(660, 145, "3 columns, but rank = 2", fontsize=16, fontweight="bold", color=PURPLE)
    ax.text(660, 180, "Only 2 columns are truly independent.", fontsize=12.5, color=INK)
    ax.text(660, 206, "The orange one is a copy in disguise.", fontsize=12.5, color=INK)
    ax.text(660, 246, "Full rank would be 3:", fontsize=12.5, color=INK)
    ax.text(660, 272, "no column rebuildable from others.", fontsize=12.5, color=INK)
    ax.text(40, 410, "Why it matters:", fontsize=13, fontweight="bold", color=INK)
    ax.text(40, 438, "1. A rank-deficient square matrix has determinant 0 and no inverse (previous card).",
            fontsize=12.5, color=INK)
    ax.text(40, 464, "2. Redundant features confuse models such as linear regression (Part II).",
            fontsize=12.5, color=INK)
    ax.text(40, 490, "3. Low rank means the table can be stored far more compactly (next card).",
            fontsize=12.5, color=INK)
    formula(fig, ax, 565, [("rank(X) = ", INK), ("number of independent columns", PURPLE),
                           (" = number of independent rows", PURPLE), ("   (always equal)", QUIET)],
            size=13.5)
    scribble(ax, 660, 345, "a copy in disguise!", size=16, rotation=-3)
    save(fig, "rank_redundant.png")


def low_rank_table():
    H = 620
    fig, ax = card(H, "A rank-1 table: 36 numbers built from just 12",
                   "Every entry of a multiplication table is (row number) x (column number)")
    c = 50
    x0, y0 = 150, 165
    for j in range(6):
        cell(ax, x0 + j * c, y0 - c, c - 6, c - 6, str(j + 1), GREEN, GREEN_F, size=13)
    for i in range(6):
        cell(ax, x0 - c, y0 + i * c, c - 6, c - 6, str(i + 1), BLUE, BLUE_F, size=13)
        for j in range(6):
            hl = i == 3 and j == 4
            cell(ax, x0 + j * c, y0 + i * c, c - 6, c - 6, str((i + 1) * (j + 1)),
                 PURPLE if hl else RULE, PURPLE_F if hl else "white", size=12.5, bold=hl)
    ax.text(x0 - c + 20, y0 - c + 22, "x", ha="center", va="center", fontsize=15, color=INK)
    ax.text(620, 150, "Store the whole table as:", fontsize=13.5, fontweight="bold", color=INK)
    ax.text(620, 186, "column u = [1, 2, 3, 4, 5, 6]", fontsize=14, family="monospace", color=BLUE,
            fontweight="bold")
    ax.text(620, 216, "row    v = [1, 2, 3, 4, 5, 6]", fontsize=14, family="monospace", color=GREEN,
            fontweight="bold")
    ax.text(620, 256, "table = u @ v.T", fontsize=15, family="monospace", color=PURPLE,
            fontweight="bold")
    ax.text(620, 296, "purple cell: 4 x 5 = 20", fontsize=13, color=PURPLE)
    cell(ax, 620, 330, 440, 110, "", ORANGE, ORANGE_F)
    ax.text(640, 362, "6 x 6 = 36 numbers  vs  6 + 6 = 12", fontsize=14, fontweight="bold", color=ORANGE)
    ax.text(640, 392, "For a 4096 x 4096 table: 16.8 million", fontsize=12.5, color=INK)
    ax.text(640, 418, "numbers vs 8,192. Same table, if rank is 1.", fontsize=12.5, color=INK)
    ax.text(40, 500, "Real tables are rarely exactly rank 1, but many are close to low rank: a few such (column x row)",
            fontsize=12.5, color=QUIET)
    ax.text(40, 524, "pieces added together rebuild them almost perfectly. That is the idea behind LoRA.",
            fontsize=12.5, color=QUIET)
    formula(fig, ax, 590, [("rank-r table = ", INK), ("B", BLUE), (" @ ", INK), ("A", GREEN),
                           ("     B is (d x r), A is (r x k), with r much smaller than d and k", QUIET)],
            size=13.5)
    scribble(ax, 640, 468, "12 numbers rebuild all 36!", size=16, rotation=-2)
    save(fig, "low_rank_table.png")


def lora_params():
    H = 670
    fig, ax = card(H, "LoRA: train two thin strips instead of one huge square",
                   "One weight matrix of a 4096-wide language model layer, changed during fine-tuning")
    ax.add_patch(plt.Rectangle((60, 125), 300, 300, facecolor=ORANGE_F, edgecolor=ORANGE, lw=2))
    ax.text(210, 260, "change to W", ha="center", fontsize=15, fontweight="bold", color=ORANGE)
    ax.text(210, 290, "4096 x 4096", ha="center", fontsize=13, family="monospace", color=INK)
    ax.text(210, 455, "full fine-tuning:", ha="center", fontsize=12.5, color=INK)
    ax.text(210, 483, "16,777,216 numbers", ha="center", fontsize=15, fontweight="bold", color=ORANGE)
    ax.text(430, 277, "~", ha="center", va="center", fontsize=32, color=INK)
    ax.add_patch(plt.Rectangle((500, 125), 22, 300, facecolor=BLUE_F, edgecolor=BLUE, lw=2))
    ax.text(485, 277, "B", ha="right", va="center", fontsize=14, fontweight="bold", color=BLUE)
    ax.text(535, 277, "4096 x 8", fontsize=12, family="monospace", color=BLUE)
    ax.text(650, 277, "@", ha="center", va="center", fontsize=24, color=INK)
    ax.add_patch(plt.Rectangle((690, 265), 300, 22, facecolor=GREEN_F, edgecolor=GREEN, lw=2))
    ax.text(840, 253, "A   8 x 4096", ha="center", fontsize=12, family="monospace", color=GREEN,
            fontweight="bold")
    ax.text(790, 455, "LoRA with rank r = 8:", ha="center", fontsize=12.5, color=INK)
    ax.text(790, 483, "32,768 + 32,768 = 65,536 numbers", ha="center", fontsize=15, fontweight="bold",
            color=PURPLE)
    cell(ax, 40, 515, 1020, 46, "256 times fewer numbers to train for this matrix. The original W stays frozen.",
         PURPLE, PURPLE_F, size=13.5)
    formula(fig, ax, 630, [("W_new = W", INK), (" + ", INK), ("B", BLUE), (" @ ", INK), ("A", GREEN),
                           ("      only B and A are trained", QUIET)], size=14)
    scribble(ax, 690, 185, "only these two get trained!", size=16, rotation=-3)
    save(fig, "lora_params.png")


# ------------------------------------------------------------ Part 0 cards
def file_tile(ax, x, y, w, h, name, who, lines, edge, fill, crossed=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=10",
                                lw=1.8, edgecolor=edge, facecolor=fill))
    ax.add_patch(plt.Polygon([[x + w - 28, y], [x + w, y], [x + w, y + 28]], color="white", zorder=3))
    ax.plot([x + w - 28, x + w - 28, x + w], [y, y + 28, y + 28], color=edge, lw=1.5, zorder=4)
    ax.text(x + 14, y + 28, name, fontsize=13.5, fontweight="bold", color=INK, family="monospace")
    ax.text(x + 14, y + 52, who, fontsize=11, color=edge, fontweight="bold")
    for i, line in enumerate(lines):
        ax.text(x + 14, y + 80 + 19 * i, line, fontsize=10.5, color=QUIET, family="monospace")
    if crossed:
        ax.plot([x + 8, x + w - 8], [y + 8, y + h - 8], color=PEN, lw=4, alpha=0.85)
        ax.plot([x + w - 8, x + 8], [y + 8, y + h - 8], color=PEN, lw=4, alpha=0.85)


def which_file():
    H = 600
    fig, ax = card(H, "Which file records what?",
                   "Commit the recipe, never the kitchen. Each file answers a different question")
    tiles = [
        ("requirements.txt", "for pip", ["numpy>=2.0", "matplotlib>=3.9", "ruff>=0.6"], BLUE, BLUE_F, False),
        ("pyproject.toml", "the standard project file", ["[project]", "name = \"what-broke-next\"", "[tool.ruff]"], PURPLE, PURPLE_F, False),
        ("environment.yml", "for conda", ["channels: [conda-forge]", "- python=3.12", "- pip: [-r ...]"], GREEN, GREEN_F, False),
        ("uv.lock", "exact versions of everything", ["numpy==2.1.3", "pillow==11.0.0", "... every package"], ORANGE, ORANGE_F, False),
        ("package.json", "JavaScript only!", ["\"dependencies\": {", "  \"react\": \"^19\"", "}"], QUIET, GREY_F, False),
        (".venv/", "the installed environment", ["hundreds of MB", "machine specific", "rebuild it instead"], PEN, "#fff1f2", True),
    ]
    for i, (name, who, lines, edge, fill, crossed) in enumerate(tiles):
        x = 40 + (i % 3) * 345
        y = 105 + (i // 3) * 200
        file_tile(ax, x, y, 315, 170, name, who, lines, edge, fill, crossed)
    scribble(ax, 720, 530, "recipe, not kitchen!", size=18, rotation=-3)
    ax.text(40, 530, "Green light: commit the first four.  Red cross: never commit .venv/", fontsize=12.5,
            color=QUIET)
    save(fig, "which_file.png")


def red_pen_review():
    H = 640
    fig, ax = card(H, "A code review in red pen: what PEP 8 asks for",
                   "Left: what Ananya submitted, marked by the reviewer. Right: the version that was approved")
    messy = ["import os, sys", "import numpy as np", "def TrainModel( LearningRate,epochs ):",
             "    if LearningRate == None :", "        LearningRate=0.01", "    try:",
             "        result = LearningRate*epochs", "    except:", "        result = 0",
             "    return result", "class data_loader:", "    pass"]
    clean = ['"""Toy training helpers."""', "", "DEFAULT_LR = 0.01", "", "",
             "def train_model(learning_rate, epochs):", "    if learning_rate is None:",
             "        learning_rate = DEFAULT_LR", "    return learning_rate * epochs", "", "",
             "class DataLoader:", '    """Placeholder."""']
    ax.add_patch(FancyBboxPatch((40, 100), 640, 440, boxstyle="round,pad=0,rounding_size=12", lw=1.8,
                                edgecolor=ORANGE, facecolor="#fffbf5"))
    ax.add_patch(FancyBboxPatch((700, 100), 360, 440, boxstyle="round,pad=0,rounding_size=12", lw=1.8,
                                edgecolor=GREEN, facecolor="#f6fef8"))
    ax.text(60, 128, "Before", fontsize=14, fontweight="bold", color=ORANGE)
    ax.text(716, 128, "After", fontsize=14, fontweight="bold", color=GREEN)
    cw, x0, y0 = 10.3, 60, 168
    for i, line in enumerate(messy):
        ax.text(x0, y0 + 28 * i, line, fontsize=11.5, family="monospace", color=INK)
    for i, line in enumerate(clean):
        ax.text(716, y0 + 28 * i, line, fontsize=9.8, family="monospace", color=INK)

    def mark_box(row, c0, c1):
        ax.add_patch(plt.Rectangle((x0 + c0 * cw - 4, y0 + 28 * row - 17), (c1 - c0) * cw + 8, 24,
                                   fill=False, ec=PEN, lw=2.2))

    def mark_line(row, c0, c1):
        ax.plot([x0 + c0 * cw, x0 + c1 * cw], [y0 + 28 * row + 6] * 2, color=PEN, lw=2.6)

    mark_box(0, 0, 14)
    mark_box(2, 4, 14)
    mark_line(3, 20, 27)
    mark_box(7, 4, 11)
    mark_box(10, 6, 17)
    for row, note in [(0, "one import per line!"), (2, "snake_case names!"),
                      (3, "use:  is None"), (7, "which error? name it!"), (10, "CapWords for classes")]:
        scribble(ax, 470, y0 + 28 * row - 6, note, size=13, rotation=-2)
    scribble(ax, 890, 262, "approved!", size=20, rotation=-6, color=GREEN)
    ax.text(40, 590, "Ruff fixes the spacing and imports automatically. Names and error types need a human decision.",
            fontsize=12.5, color=QUIET)
    save(fig, "red_pen_review.png")


# ------------------------------------------------------------ Chapter I.3 cards
def landscape(h=120, w=180):
    """A drawn grey 'photo' (sky, sun, hills, a house), so no download is needed. Same as in notebook I.3."""
    y, x = np.mgrid[0:h, 0:w]
    img = 0.45 + 0.45 * y / h                                  # sky, brighter towards the horizon
    img[(x - 140) ** 2 + (y - 28) ** 2 < 15 ** 2] = 1.0         # sun
    ridge = 62 + 10 * np.sin(x / 13) + 5 * np.sin(x / 4.7)
    hills = y > ridge
    img[hills] = (0.28 + 0.06 * np.sin(x / 2.5) + 0.04 * np.cos(y / 3.0))[hills]
    img[95:, :] = 0.55 + 0.05 * np.sin(x[95:, :] / 1.8)        # field
    img[70:100, 30:66] = 0.85                                   # house wall
    for i in range(16):                                         # roof
        img[54 + i, 30 + 18 - i - 2:30 + 18 + i + 2] = 0.15
    img[82:100, 44:52] = 0.1                                    # door
    img[76:84, 34:41] = 0.35                                    # window
    noise = np.random.default_rng(3).normal(0, 0.03, size=(h, w))
    return np.clip(img + noise, 0, 1)


def eigen_directions():
    H = 600
    fig, ax = card(H, "Eigenvectors: the directions a matrix only stretches",
                   "Apply A = [[2, 1], [1, 2]] to many arrows. Most of them turn. Two special ones do not")
    A = np.array([[2, 1], [1, 2]])
    ia = inset(fig, H, 40, 100, 430, 400)
    for t in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        v = np.array([np.cos(t), np.sin(t)])
        ia.plot([0, v[0]], [0, v[1]], color="#c3cad3", lw=1.2)
        a = A @ v
        ia.plot([0, a[0]], [0, a[1]], color="#f3b38f", lw=1.2)
    for v, col in [((1, 1), PURPLE), ((1, -1), GREEN)]:
        v = np.array(v) / np.sqrt(2)
        a = A @ v
        ia.annotate("", xy=a, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=3))
        ia.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6))
    v = np.array([1, 0])
    ia.annotate("", xy=A @ v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=3))
    ia.set_xlim(-3.2, 3.2)
    ia.set_ylim(-3.2, 3.2)
    ia.set_aspect("equal")
    ia.grid(alpha=0.3)
    ia.set_xticks([])
    ia.set_yticks([])
    ax.text(510, 130, "Grey: arrows before.   Orange: after A.", fontsize=12.5, color=QUIET)
    ax.text(510, 180, "[1, 0]  becomes  [2, 1]", fontsize=15, family="monospace", color=ORANGE, fontweight="bold")
    ax.text(510, 206, "it turned: an ordinary vector", fontsize=12.5, color=INK)
    ax.text(510, 256, "[1, 1]  becomes  [3, 3]  = 3 x [1, 1]", fontsize=15, family="monospace", color=PURPLE,
            fontweight="bold")
    ax.text(510, 282, "same line, 3 times longer: eigenvalue 3", fontsize=12.5, color=INK)
    ax.text(510, 332, "[1, -1] becomes [1, -1] = 1 x [1, -1]", fontsize=15, family="monospace", color=GREEN,
            fontweight="bold")
    ax.text(510, 358, "same line, same length: eigenvalue 1", fontsize=12.5, color=INK)
    cell(ax, 510, 395, 550, 80, "", PURPLE, PURPLE_F)
    ax.text(530, 425, "Eigen = 'own' in German. These are the matrix's", fontsize=13, color=INK)
    ax.text(530, 452, "own directions: it can only stretch them.", fontsize=13, color=INK)
    formula(fig, ax, 570, [("A", INK), (" @ ", INK), ("v", PURPLE), (" = ", INK), ("lambda", ORANGE),
                           (" x ", INK), ("v", PURPLE), ("      v: eigenvector,  lambda: eigenvalue", QUIET)],
            size=14)
    scribble(ax, 600, 505, "purple and green never turn!", size=16, rotation=-2)
    save(fig, "eigen_directions.png")


def data_spread():
    H = 600
    fig, ax = card(H, "Where does the data spread the most?",
                   "300 students: hours studied vs marks. The covariance matrix's eigenvectors point along the cloud")
    rng = np.random.default_rng(1)
    hours = rng.normal(5, 1.6, 300)
    marks = 8 * hours + rng.normal(0, 7, 300) + 20
    X = np.c_[hours, marks / 8]
    C = np.cov(X.T)
    vals, vecs = np.linalg.eigh(C)
    m = X.mean(axis=0)
    ia = inset(fig, H, 60, 100, 450, 360)
    ia.scatter(X[:, 0], X[:, 1], s=9, color="#9fb3c8", alpha=0.8)
    for val, vec, col, name in [(vals[1], vecs[:, 1], PURPLE, "PC1"), (vals[0], vecs[:, 0], GREEN, "PC2")]:
        end = m + 2 * np.sqrt(val) * vec * np.sign(vec[0] if abs(vec[0]) > 0.1 else vec[1])
        ia.annotate("", xy=end, xytext=m, arrowprops=dict(arrowstyle="-|>", color=col, lw=3.2))
        ia.text(end[0] + 0.2, end[1], name, color=col, fontsize=13, fontweight="bold")
    ia.set_xlabel("hours studied")
    ia.set_ylabel("marks / 8")
    ia.set_aspect("equal")
    ia.grid(alpha=0.3)
    ax.text(560, 140, "Covariance matrix C (2 x 2):", fontsize=13, fontweight="bold", color=INK)
    ax.text(560, 172, f"[[{C[0, 0]:.2f}, {C[0, 1]:.2f}],", fontsize=14, family="monospace", color=INK)
    ax.text(560, 198, f" [{C[1, 0]:.2f}, {C[1, 1]:.2f}]]", fontsize=14, family="monospace", color=INK)
    ax.text(560, 250, f"PC1: eigenvalue {vals[1]:.2f}", fontsize=14, family="monospace", color=PURPLE,
            fontweight="bold")
    ax.text(560, 276, "the direction of the most spread", fontsize=12.5, color=INK)
    ax.text(560, 320, f"PC2: eigenvalue {vals[0]:.2f}", fontsize=14, family="monospace", color=GREEN,
            fontweight="bold")
    ax.text(560, 346, "at right angles, the little that is left", fontsize=12.5, color=INK)
    cell(ax, 560, 380, 500, 80, "", PURPLE, PURPLE_F)
    ax.text(580, 410, f"PC1 alone keeps {100 * vals[1] / vals.sum():.0f}% of the spread.", fontsize=13.5,
            fontweight="bold", color=PURPLE)
    ax.text(580, 437, "Two columns of data, almost one idea.", fontsize=13, color=INK)
    formula(fig, ax, 570, [("C", INK), (" @ ", INK), ("v", PURPLE), (" = ", INK), ("lambda", ORANGE),
                           (" x ", INK), ("v", PURPLE), ("      lambda = variance along v.  This is PCA.", QUIET)],
            size=14)
    scribble(ax, 640, 500, "PC1 = the long way through the cloud!", size=16, rotation=-2)
    save(fig, "data_spread.png")


def svd_steps():
    H = 560
    fig, ax = card(H, "SVD: every matrix is rotate, stretch, rotate",
                   "Follow a circle of points through A = U @ S @ V.T, here for A = [[3, 1], [1.5, 2]]")
    A = np.array([[3.0, 1.0], [1.5, 2.0]])
    U, S, Vt = np.linalg.svd(A)
    t = np.linspace(0, 2 * np.pi, 200)
    circle = np.vstack([np.cos(t), np.sin(t)])
    mark = np.array([[1.0], [0.0]])
    stages = [("1. start: a circle", np.eye(2), QUIET),
              ("2. rotate by V.T", Vt, BLUE),
              ("3. stretch by S", np.diag(S) @ Vt, ORANGE),
              ("4. rotate by U", U @ np.diag(S) @ Vt, PURPLE)]
    for i, (name, M, col) in enumerate(stages):
        x = 40 + i * 262
        ia = inset(fig, H, x + 10, 140, 230, 230)
        pts = M @ circle
        ia.fill(*pts, color=col, alpha=0.18)
        ia.plot(*pts, color=col, lw=2.2)
        mk = M @ mark
        ia.plot([0, mk[0, 0]], [0, mk[1, 0]], color=INK, lw=2)
        ia.scatter(mk[0], mk[1], color=INK, zorder=3)
        ia.set_xlim(-4, 4)
        ia.set_ylim(-4, 4)
        ia.set_aspect("equal")
        ia.grid(alpha=0.3)
        ia.set_xticks([])
        ia.set_yticks([])
        ax.text(x + 125, 118, name, ha="center", fontsize=13, fontweight="bold", color=col)
        if i < 3:
            ax.text(x + 256, 255, ">", ha="center", va="center", fontsize=24, color=INK)
    ax.text(40, 410, f"The stretch amounts are the singular values: {S[0]:.2f} and {S[1]:.2f}, always sorted, never negative.",
            fontsize=12.5, color=INK)
    ax.text(40, 436, "Rotations do not change size, so all the 'action' of the matrix lives in those two numbers.",
            fontsize=12.5, color=QUIET)
    ax.text(40, 462, "Eigenvectors need a square matrix. The SVD works for every shape: 120 x 180 photos included.",
            fontsize=12.5, color=QUIET)
    formula(fig, ax, 528, [("A = ", INK), ("U", PURPLE), (" @ ", INK), ("S", ORANGE), (" @ ", INK), ("V.T", BLUE),
                           ("     U, V: rotations.  S: diagonal stretches, largest first", QUIET)], size=14)
    scribble(ax, 830, 72, "circle in, ellipse out!", size=16, rotation=2)
    save(fig, "svd_steps.png")


def rank1_layers():
    H = 650
    fig, ax = card(H, "A photo is a stack of simple layers, most important first",
                   "Each layer is one (column x row) strip times its singular value. Add layers to rebuild the photo")
    img = landscape()
    U, S, Vt = np.linalg.svd(img, full_matrices=False)
    m, n = img.shape
    for i, k in enumerate([1, 2, 3]):
        layer = S[k - 1] * np.outer(U[:, k - 1], Vt[k - 1])
        ia = inset(fig, H, 40 + i * 175, 125, 150, 100)
        ia.imshow(layer, cmap="gray")
        ia.axis("off")
        ax.text(115 + i * 175, 245, f"layer {k}", ha="center", fontsize=12, fontweight="bold", color=BLUE)
        ax.text(115 + i * 175, 268, f"sigma = {S[k - 1]:.1f}", ha="center", fontsize=11.5, family="monospace",
                color=ORANGE)
    ax.text(575, 175, "+  ...", fontsize=22, color=INK, va="center")
    ax.text(700, 150, f"{min(m, n)} layers in all", fontsize=13, fontweight="bold", color=INK)
    ax.text(700, 178, "each one is rank 1, like the", fontsize=12.5, color=QUIET)
    ax.text(700, 202, "multiplication table of I.2", fontsize=12.5, color=QUIET)
    for i, k in enumerate([1, 5, 20, 120]):
        approx = (U[:, :k] * S[:k]) @ Vt[:k]
        ia = inset(fig, H, 40 + i * 262, 310, 230, 154)
        ia.imshow(np.clip(approx, 0, 1), cmap="gray", vmin=0, vmax=1)
        ia.axis("off")
        cost = k * (m + n + 1)
        share = min(100, 100 * cost / (m * n))
        ax.text(155 + i * 262, 488, ("first layer" if k == 1 else f"first {k} layers") if k < 120 else "all layers (original)", ha="center",
                fontsize=12.5, fontweight="bold", color=PURPLE if k == 20 else INK)
        ax.text(155 + i * 262, 512, f"{cost:,} numbers ({share:.0f}%)" if k < 120 else f"{m * n:,} numbers",
                ha="center", fontsize=11.5, family="monospace", color=QUIET)
    formula(fig, ax, 618, [("A_k = ", INK), ("sigma1", ORANGE), (" u1 v1.T", BLUE), (" + ... + ", INK),
                           ("sigmak", ORANGE), (" uk vk.T", BLUE), ("    the best rank-k copy (Eckart and Young, 1936)", QUIET)],
            size=13.5)
    scribble(ax, 560, 548, "20 layers: the house is back, at 28% of the size!", size=16, rotation=-1)
    save(fig, "rank1_layers.png")


# ------------------------------------------------------------ Chapter I.4 cards
def slope_tangent():
    H = 600
    fig, ax = card(H, "A derivative is the slope: which way is downhill, and how steep?",
                   "The model's error for every value of its one knob w:  error(w) = (w - 3)^2 + 1")
    ia = inset(fig, H, 70, 100, 510, 365)
    w = np.linspace(-0.5, 6.5, 300)
    f = (w - 3) ** 2 + 1
    ia.plot(w, f, color=INK, lw=2.4)
    for w0, col in [(5, ORANGE), (1.5, BLUE), (3, GREEN)]:
        f0, s0 = (w0 - 3) ** 2 + 1, 2 * (w0 - 3)
        xs = np.array([w0 - 1.2, w0 + 1.2])
        ia.plot(xs, f0 + s0 * (xs - w0), color=col, lw=2.6)
        ia.scatter([w0], [f0], color=col, s=60, zorder=3)
    ia.set_xlim(-0.5, 6.5)
    ia.set_ylim(-1, 14)
    ia.set_xlabel("w (the knob)")
    ia.set_ylabel("error")
    ia.grid(alpha=0.3)
    ax.text(620, 140, "At w = 5:  slope = 2 x (5 - 3) = +4", fontsize=14, family="monospace", color=ORANGE,
            fontweight="bold")
    ax.text(620, 166, "uphill to the right: turn w DOWN", fontsize=12.5, color=INK)
    ax.text(620, 216, "At w = 1.5: slope = 2 x (1.5 - 3) = -3", fontsize=14, family="monospace", color=BLUE,
            fontweight="bold")
    ax.text(620, 242, "downhill to the right: turn w UP", fontsize=12.5, color=INK)
    ax.text(620, 292, "At w = 3:  slope = 0", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    ax.text(620, 318, "flat: the bottom, the best w", fontsize=12.5, color=INK)
    cell(ax, 620, 350, 440, 110, "", PURPLE, PURPLE_F)
    ax.text(640, 382, "The sign says which way.", fontsize=13.5, fontweight="bold", color=PURPLE)
    ax.text(640, 410, "The size says how steep. Nudge w by 0.01", fontsize=12.5, color=INK)
    ax.text(640, 434, "at w = 5 and the error grows by about 0.04.", fontsize=12.5, color=INK)
    formula(fig, ax, 570, [("f'(w) = ", INK), ("limit as h -> 0 of", QUIET), ("  (f(w + h) - f(w)) / h", ORANGE),
                           ("     here f'(w) = 2(w - 3)", BLUE)], size=13.5)
    scribble(ax, 640, 505, "always walk against the slope!", size=16, rotation=-2)
    save(fig, "slope_tangent.png")


def gradient_map():
    H = 620
    fig, ax = card(H, "Two knobs: the gradient points uphill, so we step the other way",
                   "Error(w, b) = w^2 + 3b^2 seen from above, like a map of a valley with contour lines")
    ia = inset(fig, H, 70, 100, 420, 400)
    g = np.linspace(-2.2, 2.2, 200)
    W, B = np.meshgrid(g, g)
    Z = W ** 2 + 3 * B ** 2
    ia.contourf(W, B, Z, levels=14, cmap="Blues", alpha=0.55)
    ia.contour(W, B, Z, levels=14, colors="#64748b", linewidths=0.6)
    for p in [(1.0, 1.0), (-1.5, 0.5), (1.6, -0.9)]:
        gw, gb = 2 * p[0], 6 * p[1]
        ia.annotate("", xy=(p[0] + 0.12 * gw, p[1] + 0.12 * gb), xytext=p,
                    arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.4))
        ia.annotate("", xy=(p[0] - 0.12 * gw, p[1] - 0.12 * gb), xytext=p,
                    arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.4))
        ia.scatter(*p, color=INK, s=30, zorder=3)
    ia.scatter([0], [0], marker="*", s=260, color=PURPLE, zorder=4)
    ia.set_xlabel("w")
    ia.set_ylabel("b")
    ia.set_aspect("equal")
    ia.set_xlim(-2.2, 2.2)
    ia.set_ylim(-2.2, 2.2)
    ax.text(560, 140, "At the point (w, b) = (1, 1):", fontsize=13.5, fontweight="bold", color=INK)
    ax.text(560, 176, "d error / dw = 2w = 2", fontsize=14, family="monospace", color=BLUE, fontweight="bold")
    ax.text(560, 204, "d error / db = 6b = 6", fontsize=14, family="monospace", color=BLUE, fontweight="bold")
    ax.text(560, 246, "gradient = [2, 6]", fontsize=15, family="monospace", color=ORANGE, fontweight="bold")
    ax.text(560, 272, "orange arrows: steepest way UP", fontsize=12.5, color=INK)
    ax.text(560, 312, "step = -0.1 x [2, 6] = [-0.2, -0.6]", fontsize=14, family="monospace", color=GREEN,
            fontweight="bold")
    ax.text(560, 338, "green arrows: steepest way DOWN", fontsize=12.5, color=INK)
    cell(ax, 560, 372, 500, 90, "", PURPLE, PURPLE_F)
    ax.text(580, 402, "A model with 7 billion weights has a gradient", fontsize=12.8, color=INK)
    ax.text(580, 428, "with 7 billion numbers. Same idea, more knobs.", fontsize=12.8, color=INK)
    formula(fig, ax, 590, [("gradient = ", INK), ("[d error/dw, d error/db]", ORANGE),
                           ("     new knobs = knobs - ", INK), ("lr", PURPLE), (" x gradient", ORANGE)], size=13.5)
    scribble(ax, 600, 510, "the star is the valley floor!", size=16, rotation=-2)
    save(fig, "gradient_map.png")


def chain_gears():
    H = 560
    fig, ax = card(H, "The chain rule: rates multiply along a chain",
                   "Turn x a little. y moves 3 times as much. z moves 2y times as much as y. So z moves 3 x 2y times x")
    from matplotlib.patches import Circle
    gears = [(170, 250, 70, BLUE, BLUE_F, "x"), (420, 250, 70, GREEN, GREEN_F, "y = 3x + 1"),
             (700, 250, 70, ORANGE, ORANGE_F, "z = y^2")]
    for cx, cy, r, col, fill, name in gears:
        ax.add_patch(Circle((cx, cy), r, facecolor=fill, edgecolor=col, lw=3))
        for k in range(10):
            a = 2 * np.pi * k / 10
            ax.add_patch(plt.Rectangle((cx + (r + 4) * np.cos(a) - 8, cy + (r + 4) * np.sin(a) - 8), 16, 16,
                                       facecolor=col, edgecolor=col))
        ax.text(cx, cy, name, ha="center", va="center", fontsize=14, fontweight="bold", color=col)
    ax.text(295, 160, "x 3", ha="center", fontsize=20, fontweight="bold", color=GREEN)
    ax.text(295, 186, "dy/dx = 3", ha="center", fontsize=12.5, family="monospace", color=GREEN)
    ax.text(560, 160, "x 2y", ha="center", fontsize=20, fontweight="bold", color=ORANGE)
    ax.text(560, 186, "dz/dy = 2y", ha="center", fontsize=12.5, family="monospace", color=ORANGE)
    ax.text(860, 200, "At x = 1:", fontsize=13.5, fontweight="bold", color=INK)
    ax.text(860, 228, "y = 4", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    ax.text(860, 254, "z = 16", fontsize=14, family="monospace", color=ORANGE, fontweight="bold")
    ax.text(860, 290, "dz/dx = 2y x 3", fontsize=14, family="monospace", color=PURPLE, fontweight="bold")
    ax.text(860, 316, "      = 8 x 3 = 24", fontsize=14, family="monospace", color=PURPLE, fontweight="bold")
    cell(ax, 40, 380, 1020, 76, "", PURPLE, PURPLE_F)
    ax.text(60, 408, "A neural network is a long chain of such gears.", fontsize=13, fontweight="bold", color=PURPLE)
    ax.text(60, 436, "Backpropagation is the chain rule, applied from the last gear back to the first.", fontsize=12.8,
            color=INK)
    formula(fig, ax, 528, [("dz/dx", PURPLE), (" = ", INK), ("dz/dy", ORANGE), (" x ", INK), ("dy/dx", GREEN),
                           ("      check: nudge x by 0.001, z grows by about 0.024", QUIET)], size=14)
    scribble(ax, 720, 345, "just multiply the gear ratios!", size=16, rotation=-2)
    save(fig, "chain_gears.png")


def backprop_graph():
    H = 640
    fig, ax = card(H, "Backpropagation on one neuron: forward for values, backward for blame",
                   "x = 2, w = 0.5, b = -0.5, target y = 1.  Black: forward values.  Red: gradients flowing back")
    x, w, b, y = 2.0, 0.5, -0.5, 1.0
    z = w * x + b
    a = 1 / (1 + np.exp(-z))
    loss = (a - y) ** 2
    dl_da = 2 * (a - y)
    da_dz = a * (1 - a)
    dl_dz = dl_da * da_dz
    nodes = [(130, 170, "x", f"{x:g}", BLUE), (130, 330, "w", f"{w:g}", BLUE), (390, 250, "z = w x + b", f"{z:.2f}", GREEN),
             (390, 430, "b", f"{b:g}", BLUE), (650, 250, "a = sigmoid(z)", f"{a:.4f}", ORANGE),
             (930, 250, "loss = (a - y)^2", f"{loss:.4f}", PURPLE)]
    for cx, cy, name, val, col in nodes:
        cell(ax, cx - 85, cy - 38, 170, 76, "", col, "white")
        ax.text(cx, cy - 12, name, ha="center", fontsize=12.5, fontweight="bold", color=col)
        ax.text(cx, cy + 16, val, ha="center", fontsize=14, family="monospace", color=INK, fontweight="bold")
    for (x0, y0), (x1, y1) in [((215, 175), (305, 235)), ((215, 325), (305, 265)), ((390, 392), (390, 288)),
                               ((475, 250), (565, 250)), ((735, 250), (845, 250))]:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6))
    red = PEN
    ax.text(790, 205, f"dL/da = {dl_da:.4f}", ha="center", fontsize=12.5, family="monospace", color=red, fontweight="bold")
    ax.text(520, 182, f"dL/dz = {dl_dz:.4f}", ha="center", fontsize=12.5, family="monospace", color=red, fontweight="bold")
    ax.text(520, 206, f"(= dL/da x {da_dz:.4f})", ha="center", fontsize=11.5, family="monospace", color=red)
    ax.text(130, 395, f"dL/dw = {dl_dz * x:.4f}", ha="center", fontsize=12.5, family="monospace", color=red,
            fontweight="bold")
    ax.text(390, 492, f"dL/db = {dl_dz:.4f}", ha="center", fontsize=12.5, family="monospace", color=red,
            fontweight="bold")
    ax.text(560, 360, "Both gradients are negative: raising w and b", fontsize=12.8, color=INK)
    ax.text(560, 386, "lowers the loss. Gradient descent does exactly that:", fontsize=12.8, color=INK)
    ax.text(560, 420, f"w <- 0.5 - 0.1 x ({dl_dz * x:.4f}) = {w - 0.1 * dl_dz * x:.4f}", fontsize=13.5,
            family="monospace", color=GREEN, fontweight="bold")
    formula(fig, ax, 608, [("dL/dw", red), (" = ", INK), ("dL/da", red), (" x ", INK), ("da/dz", ORANGE), (" x ", INK),
                           ("dz/dw", GREEN), ("    = 2(a - y) x a(1 - a) x x", QUIET)], size=14)
    scribble(ax, 640, 320, "blame flows backwards!", size=16, rotation=-3)
    save(fig, "backprop_graph.png")


def backprop_timeline():
    H = 740
    fig, ax = card(H, "Who gave us backpropagation? Almost nobody from AI",
                   "Thirty years, five fields, one idea: send the error backwards with the chain rule")
    events = [
        (1960, "Henry Kelley", "aerospace\nengineer", "Best flight paths\nfor rockets:\ngradients sent\nback through time", BLUE, BLUE_F),
        (1962, "Frank\nRosenblatt", "psychologist", "Names 'back-\npropagating error\ncorrection' but\ncannot make it work", ORANGE, ORANGE_F),
        (1969, "Minsky and\nPapert", "AI, MIT", "One-layer nets\ncannot learn XOR.\nHidden layers?\nNobody can train", PEN, "#fde8ec"),
        (1970, "Seppo\nLinnainmaa", "mathematician", "Thesis on rounding\nerrors: reverse\nmode in FORTRAN.\nNo neural nets", GREEN, GREEN_F),
        (1974, "Paul Werbos", "social\nscientist", "PhD thesis: use it\nto train neural\nnetworks. Almost\nnobody notices", PURPLE, PURPLE_F),
        (1986, "Rumelhart,\nHinton, Williams", "psychology,\ncognitive science", "Nature paper:\nhidden layers\nlearn features.\nThe field wakes up", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic",
                linespacing=1.1)
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.4, color=INK, linespacing=1.4)
    ax.text(40, 585, "The stuck problem (1969 to 1986): networks with hidden layers could in principle learn XOR and much more,",
            fontsize=12.5, color=INK)
    ax.text(40, 611, "but nobody could say how much blame each hidden weight deserved for an error: the credit assignment problem.",
            fontsize=12.5, color=INK)
    ax.text(40, 650, "The answer, the chain rule from Section 6, had been known since Leibniz. It was sitting in other departments.",
            fontsize=12.5, color=QUIET)
    scribble(ax, 470, 698, "rockets, rounding errors, economics, psychology!", size=16, rotation=-1)
    save(fig, "backprop_timeline.png")

# ------------------------------------------------------------ Chapter I.5 cards
def prob_counting():
    H = 600
    fig, ax = card(H, "Probability starts as counting",
                   "100 students in a class. 30 of them write Python every day. Pick one student at random")
    for i in range(100):
        r, c = divmod(i, 10)
        hl = i < 30
        ax.add_patch(plt.Circle((80 + c * 42, 130 + r * 42), 15, facecolor=BLUE if hl else "#e5e7eb",
                                edgecolor=BLUE if hl else "#9aa5b1", lw=1.5))
    ax.text(270, 560, "blue = writes Python daily", ha="center", fontsize=12.5, color=BLUE, fontweight="bold")
    ax.text(560, 140, "P(Python) = 30 / 100 = 0.30", fontsize=16, family="monospace", color=BLUE, fontweight="bold")
    ax.text(560, 168, "favourable cases / all equally likely cases", fontsize=12.5, color=QUIET)
    rules = [("Always between 0 and 1", "0 <= P(A) <= 1", INK),
             ("Something must happen", "P(all outcomes) = 1", GREEN),
             ("The rest is the complement", "P(not Python) = 1 - 0.30 = 0.70", ORANGE),
             ("No overlap? Just add", "P(A or B) = P(A) + P(B)", PURPLE)]
    for k, (title, f, col) in enumerate(rules):
        y = 215 + k * 72
        cell(ax, 560, y, 500, 60, "", col, "white")
        ax.text(580, y + 22, title, fontsize=12.5, fontweight="bold", color=col)
        ax.text(580, y + 45, f, fontsize=13, family="monospace", color=INK)
    scribble(ax, 600, 535, "every probability rule is a counting rule!", size=15, rotation=-2)
    save(fig, "prob_counting.png")


def conditional_table():
    H = 610
    fig, ax = card(H, "Conditional probability: change the room you count in",
                   "1,000 emails. How many are spam? How many contain the word 'free'?")
    xs, ys = [190, 380, 570], [140, 210, 280, 350]
    heads = ["contains 'free'", "no 'free'", "total"]
    rows = [("spam", [120, 80, 200]), ("not spam", [40, 760, 800]), ("total", [160, 840, 1000])]
    for j, h in enumerate(heads):
        cell(ax, xs[j], ys[0], 170, 56, h, QUIET, GREY_F, size=12.5)
    for i, (name, vals) in enumerate(rows):
        cell(ax, 40, ys[i + 1], 140, 56, name, QUIET, GREY_F, size=13)
        for j, v in enumerate(vals):
            col_hl = j == 0
            row_hl = i == 0
            edge = PURPLE if (col_hl and i < 2) else (GREEN if (row_hl and j < 2) else RULE)
            fill = PURPLE_F if (col_hl and i < 2) else (GREEN_F if (row_hl and j < 2) else "white")
            if i == 0 and j == 0:
                edge, fill = ORANGE, ORANGE_F
            cell(ax, xs[j], ys[i + 1], 170, 56, f"{v:,}", edge, fill, size=15)
    ax.text(780, 150, "Only look at the 'free' column:", fontsize=12.5, color=PURPLE, fontweight="bold")
    ax.text(780, 180, "P(spam | free) = 120 / 160", fontsize=14, family="monospace", color=PURPLE, fontweight="bold")
    ax.text(780, 206, "               = 0.75", fontsize=14, family="monospace", color=PURPLE, fontweight="bold")
    ax.text(780, 260, "Only look at the spam row:", fontsize=12.5, color=GREEN, fontweight="bold")
    ax.text(780, 290, "P(free | spam) = 120 / 200", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    ax.text(780, 316, "               = 0.60", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    cell(ax, 40, 440, 1020, 62, "Same 120 emails on top, different numbers below. 'Given' means: shrink the world to that row or column.",
         ORANGE, ORANGE_F, size=12.8, bold=False)
    formula(fig, ax, 575, [("P(A | B)", PURPLE), (" = ", INK), ("P(A and B)", ORANGE), (" / ", INK), ("P(B)", PURPLE),
                           ("      | is read 'given'", QUIET)], size=14)
    scribble(ax, 780, 380, "0.75 is not 0.60!", size=17, rotation=-3)
    save(fig, "conditional_table.png")


def bayes_tree():
    H = 640
    fig, ax = card(H, "Bayes with real people: a 99% accurate cheating detector",
                   "100,000 students. 1 in 1,000 really cheats. The detector catches 99% of cheaters and wrongly flags 1% of honest students")

    def node(x, y, w, text, sub, col, fill):
        cell(ax, x, y, w, 70, "", col, fill)
        ax.text(x + w / 2, y + 26, text, ha="center", fontsize=14, fontweight="bold", color=col)
        ax.text(x + w / 2, y + 52, sub, ha="center", fontsize=11.5, color=INK)

    node(420, 110, 260, "100,000 students", "everyone who sits the exam", INK, GREY_F)
    node(150, 250, 250, "100 cheat", "1 in 1,000", PEN, "#fde8ec")
    node(700, 250, 250, "99,900 honest", "the other 999 in 1,000", GREEN, GREEN_F)
    node(40, 400, 230, "99 flagged", "99% caught", PEN, "#fde8ec")
    node(290, 400, 200, "1 missed", "", QUIET, "white")
    node(600, 400, 230, "999 flagged", "1% false alarms", ORANGE, ORANGE_F)
    node(850, 400, 210, "98,901 cleared", "", QUIET, "white")
    for (x0, y0), (x1, y1) in [((520, 180), (290, 248)), ((580, 180), (810, 248)), ((240, 320), (160, 398)),
                               ((300, 320), (380, 398)), ((790, 320), (720, 398)), ((860, 320), (950, 398))]:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.5))
    cell(ax, 40, 495, 1020, 62, "", PURPLE, PURPLE_F)
    ax.text(60, 532, "Flagged students: 99 + 999 = 1,098.  Real cheaters among them: 99.  99 / 1,098 = 9%.",
            fontsize=14, fontweight="bold", color=PURPLE)
    formula(fig, ax, 612, [("P(cheat | flag) = ", INK), ("P(flag | cheat) P(cheat)", PEN), (" / ", INK),
                           ("P(flag)", ORANGE), ("  = 0.99 x 0.001 / 0.01098", QUIET)], size=13.5)
    scribble(ax, 720, 190, "91% of flagged students are innocent!", size=15, rotation=-3)
    save(fig, "bayes_tree.png")


def bayes_timeline():
    H = 720
    fig, ax = card(H, "A theorem nobody wanted, then everybody used",
                   "From a gambler's question to the next-word probabilities of a language model")
    events = [
        (1654, "Pascal and\nFermat", "mathematicians", "Letters on how to\nsplit the stakes of\nan unfinished game", BLUE, BLUE_F),
        (1763, "Thomas Bayes\n(and Richard Price)", "minister", "Bayes dies with it\nunpublished. Price\nfinds the essay and\npublishes it", PURPLE, PURPLE_F),
        (1812, "Pierre-Simon\nLaplace", "mathematician", "Rebuilds the idea\nand uses it on\nbirths, planets\nand courts", GREEN, GREEN_F),
        (1925, "Ronald\nFisher", "statistician", "Leads statistics\naway from prior\nbeliefs. Bayes falls\nout of favour", PEN, "#fde8ec"),
        (1941, "Alan Turing", "codebreaker", "At Bletchley Park,\nweighs Enigma\nguesses with\nBayesian scores", ORANGE, ORANGE_F),
        (2002, "Spam filters", "the web", "Bayesian filters\nlearn which words\nmean spam, email\nby email", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 310, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 318, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic")
        ax.text(cx, 430, what, ha="center", va="center", fontsize=10.4, color=INK, linespacing=1.4)
    ax.text(40, 580, "For much of the 20th century many statisticians distrusted Bayes, because it needs a prior belief.",
            fontsize=12.5, color=INK)
    ax.text(40, 606, "Codebreakers, spam filters and machine learning used it anyway, because it worked.", fontsize=12.5,
            color=INK)
    scribble(ax, 400, 670, "a gambler's question, a minister, a codebreaker!", size=16, rotation=-1)
    save(fig, "bayes_timeline.png")


# ------------------------------------------------------------ Chapter I.6 cards
def surprise_bits():
    H = 670
    fig, ax = card(H, "Surprise: rare news carries more information",
                   "How many yes/no questions would you need to learn the outcome? That count is measured in bits")
    items = [("fair coin lands heads", 1 / 2, BLUE), ("a die shows six", 1 / 6, GREEN),
             ("one card from a deck of 8", 1 / 8, PURPLE), ("rain in Jaisalmer today", 1 / 50, ORANGE),
             ("the sun rises tomorrow", 0.999999, QUIET)]
    for k, (name, p, col) in enumerate(items):
        y = 120 + k * 72
        bits = -np.log2(p)
        ax.text(40, y + 26, name, fontsize=13, color=INK, va="center")
        ax.text(340, y + 26, f"p = {p:.6g}" if p < 0.9 else "p = 0.999999", fontsize=12.5, family="monospace",
                color=QUIET, va="center")
        width = bits * 72
        ax.add_patch(FancyBboxPatch((520, y + 8), max(width, 3), 36, boxstyle="round,pad=0,rounding_size=6",
                                    facecolor=col, edgecolor=col, alpha=0.85))
        ax.text(530 + max(width, 3), y + 26, f"{bits:.2f} bits", fontsize=13, fontweight="bold", color=col, va="center")
    cell(ax, 40, 482, 1020, 50, "Three yes/no questions find one card among 8: 'top half?', 'top quarter?', 'left one?'  So 1/8 = 3 bits.",
         PURPLE, PURPLE_F, size=12.8, bold=False)
    formula(fig, ax, 640, [("surprise(x) = ", INK), ("-log2", ORANGE), (" p(x)", BLUE),
                           ("       certain news (p = 1) carries 0 bits", QUIET)], size=14)
    scribble(ax, 640, 562, "boring news = almost 0 bits!", size=16, rotation=-2)
    save(fig, "surprise_bits.png")


def entropy_bars():
    H = 660
    fig, ax = card(H, "Entropy: the average surprise of a whole distribution",
                   "Three weather forecasts for tomorrow. Which one tells you the least before it happens?")
    dists = [("Desert town", [0.97, 0.01, 0.01, 0.01], ORANGE), ("Hill town", [0.5, 0.3, 0.1, 0.1], GREEN),
             ("No idea at all", [0.25, 0.25, 0.25, 0.25], PURPLE)]
    labels = ["sun", "cloud", "rain", "snow"]
    for i, (name, p, col) in enumerate(dists):
        x = 40 + i * 352
        ia = inset(fig, H, x + 20, 140, 290, 230)
        ia.bar(labels, p, color=col, alpha=0.85)
        ia.set_ylim(0, 1)
        ia.grid(axis="y", alpha=0.3)
        ia.tick_params(labelsize=10)
        h = -sum(q * np.log2(q) for q in p)
        ax.text(x + 165, 118, name, ha="center", fontsize=14, fontweight="bold", color=col)
        ax.text(x + 165, 432, f"H = {h:.2f} bits", ha="center", fontsize=16, family="monospace", fontweight="bold",
                color=col)
    ax.text(40, 488, "Low entropy: you can almost guess tomorrow.  High entropy: every outcome is equally possible.",
            fontsize=12.8, color=INK)
    ax.text(40, 514, "For 4 outcomes the maximum is log2(4) = 2 bits, reached only when all four are equally likely.",
            fontsize=12.8, color=QUIET)
    formula(fig, ax, 630, [("H(p) = ", INK), ("- sum over x of ", QUIET), ("p(x)", BLUE), (" log2 ", ORANGE), ("p(x)", BLUE),
                           ("     = the expected surprise", QUIET)], size=14)
    scribble(ax, 700, 556, "uncertainty, measured!", size=16, rotation=-2)
    save(fig, "entropy_bars.png")


def cross_entropy_curve():
    H = 620
    fig, ax = card(H, "Cross-entropy loss: pay -log of the probability you gave the right answer",
                   "The correct next word is 'tea'. Three models, three different amounts of pain")
    ia = inset(fig, H, 60, 110, 470, 370)
    p = np.linspace(0.005, 1, 400)
    ia.plot(p, -np.log(p), color=INK, lw=2.4)
    for q, col in [(0.9, GREEN), (0.4, ORANGE), (0.02, PEN)]:
        ia.scatter([q], [-np.log(q)], s=90, color=col, zorder=3)
    ia.set_xlabel("probability given to the correct word")
    ia.set_ylabel("loss = -ln p")
    ia.set_ylim(0, 5.5)
    ia.grid(alpha=0.3)
    rows = [("confident and right", 0.9, GREEN), ("unsure", 0.4, ORANGE), ("confident and WRONG", 0.02, PEN)]
    for k, (name, q, col) in enumerate(rows):
        y = 140 + k * 90
        cell(ax, 580, y, 480, 72, "", col, "white")
        ax.text(600, y + 26, f"{name}: P(tea) = {q}", fontsize=13.5, fontweight="bold", color=col)
        ax.text(600, y + 54, f"loss = -ln {q} = {-np.log(q):.2f}", fontsize=13.5, family="monospace", color=INK)
    ax.text(580, 435, "The loss shoots up as p goes to 0: a confident", fontsize=12.8, color=INK)
    ax.text(580, 460, "mistake is punished far more than a shy one.", fontsize=12.8, color=INK)
    formula(fig, ax, 590, [("loss = ", INK), ("- ln ", ORANGE), ("p(correct)", BLUE),
                           ("      averaged over every token in the training data", QUIET)], size=14)
    scribble(ax, 620, 520, "this is how every LLM is trained!", size=16, rotation=-2)
    save(fig, "cross_entropy_curve.png")


def kl_two_dists():
    H = 600
    fig, ax = card(H, "KL divergence: the extra surprise of using the wrong distribution",
                   "Real weather p versus a model's forecast q. KL counts the bits wasted by believing q")
    labels = ["sun", "cloud", "rain", "snow"]
    p = np.array([0.5, 0.3, 0.1, 0.1])
    q = np.array([0.25, 0.25, 0.25, 0.25])
    ia = inset(fig, H, 60, 110, 470, 330)
    xs = np.arange(4)
    ia.bar(xs - 0.2, p, width=0.4, color=GREEN, label="p: real")
    ia.bar(xs + 0.2, q, width=0.4, color=PURPLE, alpha=0.75, label="q: model")
    ia.set_xticks(xs, labels)
    ia.set_ylim(0, 0.62)
    ia.legend()
    ia.grid(axis="y", alpha=0.3)
    h = -(p * np.log2(p)).sum()
    ce = -(p * np.log2(q)).sum()
    kl_pq = (p * np.log2(p / q)).sum()
    kl_qp = (q * np.log2(q / p)).sum()
    ax.text(580, 140, f"entropy H(p)        = {h:.3f} bits", fontsize=13.5, family="monospace", color=GREEN, fontweight="bold")
    ax.text(580, 176, f"cross-entropy H(p,q) = {ce:.3f} bits", fontsize=13.5, family="monospace", color=PURPLE,
            fontweight="bold")
    ax.text(580, 212, f"KL(p || q) = {ce:.3f} - {h:.3f} = {kl_pq:.3f}", fontsize=13.5, family="monospace", color=ORANGE,
            fontweight="bold")
    cell(ax, 580, 250, 480, 120, "", ORANGE, ORANGE_F)
    ax.text(600, 282, "Swap the roles and you get a", fontsize=13, color=INK)
    ax.text(600, 308, f"different number: KL(q || p) = {kl_qp:.3f}", fontsize=13, family="monospace", color=ORANGE,
            fontweight="bold")
    ax.text(600, 344, "So KL is not a distance. Order matters.", fontsize=13, fontweight="bold", color=INK)
    ax.text(580, 410, "KL = 0 only when the two distributions are equal.", fontsize=12.8, color=QUIET)
    formula(fig, ax, 570, [("KL(p || q) = ", INK), ("H(p, q)", PURPLE), (" - ", INK), ("H(p)", GREEN),
                           (" = sum p(x) log (p(x) / q(x))", QUIET)], size=14)
    scribble(ax, 640, 470, "wasted bits, never negative!", size=16, rotation=-2)
    save(fig, "kl_two_dists.png")


def info_timeline():
    H = 720
    fig, ax = card(H, "From steam engines to chatbots: one word, entropy",
                   "A physicist's measure of disorder became an engineer's measure of information, then every LLM's loss")
    events = [
        (1865, "Rudolf\nClausius", "physicist", "Names entropy\nwhile studying\nhow heat engines\nwaste energy", ORANGE, ORANGE_F),
        (1877, "Ludwig\nBoltzmann", "physicist", "Links entropy\nto counting the\nways a system\ncan be arranged", PEN, "#fde8ec"),
        (1948, "Claude\nShannon", "engineer,\nBell Labs", "Measures\ninformation in\nbits: entropy of\na message", BLUE, BLUE_F),
        (1951, "Kullback and\nLeibler", "mathematicians,\ncodebreakers", "Define the\ndivergence\nbetween two\ndistributions", GREEN, GREEN_F),
        (2015, "Hinton, Vinyals,\nDean", "Google", "Distillation:\na small model\ncopies a big one's\nprobabilities", PURPLE, PURPLE_F),
        (2022, "InstructGPT", "OpenAI", "RLHF with a\nKL penalty keeps\nthe chatbot near\nits base model", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic",
                linespacing=1.1)
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.4, color=INK, linespacing=1.4)
    ax.text(40, 590, "Boltzmann counted arrangements of molecules; Shannon counted yes/no questions. The formulas match,",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "and the name followed. Today the same quantity is the loss every language model minimises.",
            fontsize=12.5, color=INK)
    scribble(ax, 470, 672, "heat, telephones, then words!", size=16, rotation=-1)
    save(fig, "info_timeline.png")


# ------------------------------------------------------------ Chapter I.7 cards
def lr_three():
    H = 600
    fig, ax = card(H, "The learning rate: too small, just right, too large",
                   "Ten steps of gradient descent on error(w) = w^2, all starting at w = 4")
    cases = [("Too small: lr = 0.02", 0.02, BLUE, "crawls: still far after 10 steps"),
             ("Just right: lr = 0.3", 0.3, GREEN, "reaches the bottom quickly"),
             ("Too large: lr = 1.05", 1.05, PEN, "overshoots more each step")]
    w = np.linspace(-6.5, 6.5, 300)
    for i, (name, lr, col, note) in enumerate(cases):
        x = 40 + i * 352
        ia = inset(fig, H, x + 15, 135, 300, 280)
        ia.plot(w, w ** 2, color=INK, lw=2)
        pts = [4.0]
        for _ in range(10):
            pts.append(pts[-1] - lr * 2 * pts[-1])
        pts = np.array(pts)
        ia.plot(pts, pts ** 2, "-o", color=col, ms=4.5, lw=1.4)
        ia.set_xlim(-6.5, 6.5)
        ia.set_ylim(-2, 42)
        ia.set_xticks([])
        ia.set_yticks([])
        ax.text(x + 165, 118, name, ha="center", fontsize=13.5, fontweight="bold", color=col)
        ax.text(x + 165, 445, note, ha="center", fontsize=12, color=INK)
        ax.text(x + 165, 470, f"after 10 steps: w = {pts[-1]:.3g}", ha="center", fontsize=12, family="monospace", color=col)
    formula(fig, ax, 572, [("w <- w - ", INK), ("lr", PURPLE), (" x gradient", ORANGE),
                           ("      the single most important number you will tune", QUIET)], size=14)
    scribble(ax, 640, 510, "first thing to check when training fails!", size=15, rotation=-2)
    save(fig, "lr_three.png")


def _valley_paths(steps=60):
    A = np.array([1.0, 25.0])  # error = 0.5 * (x^2 + 25 y^2): a long narrow valley

    def grad(p):
        return A * p
    start = np.array([-9.0, 1.5])
    gd, p = [start], start.copy()
    for _ in range(steps):
        p = p - 0.075 * grad(p)
        gd.append(p)
    mom, p, v = [start], start.copy(), np.zeros(2)
    for _ in range(steps):
        v = 0.6 * v + grad(p)
        p = p - 0.06 * v
        mom.append(p)
    return np.array(gd), np.array(mom)


def momentum_valley():
    H = 620
    fig, ax = card(H, "Momentum: a heavy ball rolls through a narrow valley",
                   "Contours of a long, narrow error valley. The minimum is at the star. 60 steps each")
    gd, mom = _valley_paths()
    g = np.linspace(-10, 3, 300)
    X, Y = np.meshgrid(g, np.linspace(-2.2, 2.2, 200))
    Z = 0.5 * (X ** 2 + 25 * Y ** 2)
    for i, (path, col, name) in enumerate([(gd, PEN, "plain gradient descent"), (mom, GREEN, "with momentum")]):
        ia = inset(fig, H, 40 + i * 525, 130, 500, 300)
        ia.contour(X, Y, Z, levels=18, colors="#94a3b8", linewidths=0.7)
        ia.plot(path[:, 0], path[:, 1], "-o", color=col, ms=3, lw=1.3)
        ia.scatter([0], [0], marker="*", s=240, color=PURPLE, zorder=4)
        ia.set_xticks([])
        ia.set_yticks([])
        dist = np.linalg.norm(path[-1])
        ax.text(290 + i * 525, 118, name, ha="center", fontsize=14, fontweight="bold", color=col)
        ax.text(290 + i * 525, 458, f"distance from the star after 60 steps: {dist:.2g}", ha="center", fontsize=12.5,
                family="monospace", color=col)
    ax.text(40, 500, "Plain descent zigzags across the steep walls and crawls along the flat floor. Momentum adds up past",
            fontsize=12.5, color=INK)
    ax.text(40, 524, "steps: the zigzags cancel out, the steady downhill direction builds up speed.", fontsize=12.5, color=INK)
    formula(fig, ax, 592, [("v <- ", INK), ("beta", PURPLE), (" x v + gradient", ORANGE), ("     w <- w - lr x v", INK),
                           ("     here lr = 0.06, beta = 0.6", QUIET)], size=14)
    scribble(ax, 760, 70, "zigzags cancel, speed builds!", size=15, rotation=-2)
    save(fig, "momentum_valley.png")


def adam_recipe():
    H = 620
    fig, ax = card(H, "Adam = momentum + a personal learning rate for every weight",
                   "Three ingredients, one update. The default optimiser for training transformers")
    parts = [("1. Momentum (m)", "A running average of\nrecent gradients: which\nway has this weight been\npushed lately?",
              "m <- 0.9 m + 0.1 g", BLUE, BLUE_F),
             ("2. Scale (v)", "A running average of\nsquared gradients: how\nbig and noisy are this\nweight's gradients?",
              "v <- 0.999 v + 0.001 g^2", ORANGE, ORANGE_F),
             ("3. Bias correction", "m and v start at 0, so\nearly averages are too\nsmall. Divide by\n(1 - beta^t) to fix them.",
              "m_hat = m / (1 - 0.9^t)", GREEN, GREEN_F)]
    for i, (title, text, f, col, fill) in enumerate(parts):
        x = 40 + i * 345
        cell(ax, x, 110, 325, 250, "", col, fill)
        ax.text(x + 20, 145, title, fontsize=14.5, fontweight="bold", color=col)
        ax.text(x + 20, 225, text, fontsize=12, color=INK, va="center", linespacing=1.5)
        ax.text(x + 20, 320, f, fontsize=12.5, family="monospace", color=col, fontweight="bold")
    cell(ax, 40, 385, 1020, 115, "", PURPLE, PURPLE_F)
    ax.text(60, 418, "Step for each weight:  w <- w - lr x m_hat / (sqrt(v_hat) + eps)", fontsize=15, family="monospace",
            color=PURPLE, fontweight="bold")
    ax.text(60, 455, "A weight with huge, noisy gradients takes small careful steps; a weight that rarely gets a gradient",
            fontsize=12.3, color=INK)
    ax.text(60, 480, "takes relatively bigger ones. Each weight gets its own effective learning rate.", fontsize=12.3, color=INK)
    formula(fig, ax, 592, [("defaults: ", INK), ("lr = 0.001", PURPLE), (", beta1 = 0.9", BLUE), (", beta2 = 0.999", ORANGE),
                           (", eps = 1e-8", QUIET), ("   (Kingma and Ba, 2014)", QUIET)], size=13.5)
    scribble(ax, 690, 540, "two extra numbers stored per weight!", size=15, rotation=-2)
    save(fig, "adam_recipe.png")


def optim_timeline():
    H = 720
    fig, ax = card(H, "170 years of walking downhill",
                   "From planetary orbits to large language models: each step fixed what the previous one did badly")
    events = [
        (1847, "Augustin-Louis\nCauchy", "mathematician", "Gradient descent,\nto solve the\nequations of\nplanetary orbits", BLUE, BLUE_F),
        (1951, "Robbins and\nMonro", "statisticians", "Noisy steps still\nconverge: the root\nof stochastic\ngradient descent", ORANGE, ORANGE_F),
        (1964, "Boris\nPolyak", "mathematician", "The heavy ball:\nmomentum carries\nthe search through\nnarrow valleys", GREEN, GREEN_F),
        (2012, "Geoffrey\nHinton", "Coursera lecture", "RMSProp: scale\neach step by recent\ngradient size.\nOnly on a slide!", PEN, "#fde8ec"),
        (2014, "Kingma\nand Ba", "researchers", "Adam: momentum\nplus RMSProp plus\nbias correction", PURPLE, PURPLE_F),
        (2017, "Loshchilov\nand Hutter", "researchers", "AdamW: fix weight\ndecay. Now used to\ntrain most large\nlanguage models", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 318, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic")
        ax.text(cx, 440, what, ha="center", va="center", fontsize=10.4, color=INK, linespacing=1.4)
    ax.text(40, 590, "The first idea, 'walk against the slope', has never been replaced. Every later method changes only",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "how big each step is and how much it remembers about the steps before.", fontsize=12.5, color=INK)
    scribble(ax, 430, 672, "Cauchy wanted planets, we got chatbots!", size=16, rotation=-1)
    save(fig, "optim_timeline.png")


# ------------------------------------------------------------ Part II cards
def _placement():
    import pandas as pd
    return pd.read_csv(ROOT / "part02-classical-ml" / "data" / "placement.csv")


def dataframe_anatomy():
    H = 670
    fig, ax = card(H, "Anatomy of a DataFrame: a table that knows its own column names",
                   "The first rows of the placement dataset, read with pd.read_csv('placement.csv')")
    df = _placement()
    cols = ["branch", "cgpa", "backlogs", "communication", "aptitude", "placed"]
    rows = df.loc[[0, 1, 2, 3, 4], cols].copy()
    nan_row = df.index[df["communication"].isna()][0]
    rows.loc[nan_row] = df.loc[nan_row, cols]
    x0, cw, y0, rh = 160, 140, 170, 46
    for j, c in enumerate(cols):
        cell(ax, x0 + j * cw, y0, cw - 6, rh, c, BLUE, BLUE_F, size=12)
    dtypes = {"branch": "object", "cgpa": "float64", "backlogs": "int64", "communication": "float64",
              "aptitude": "float64", "placed": "int64"}
    for j, c in enumerate(cols):
        ax.text(x0 + j * cw + (cw - 6) / 2, y0 - 16, dtypes[c], ha="center", fontsize=10.5, family="monospace", color=QUIET)
    for i, (idx, r) in enumerate(rows.iterrows()):
        y = y0 + (i + 1) * (rh + 4)
        cell(ax, 60, y, 90, rh, str(idx), GREEN, GREEN_F, size=12)
        for j, c in enumerate(cols):
            v = r[c]
            is_nan = isinstance(v, float) and np.isnan(v)
            cell(ax, x0 + j * cw, y, cw - 6, rh, "NaN" if is_nan else (f"{v:g}" if not isinstance(v, str) else v),
                 PEN if is_nan else RULE, "#fde8ec" if is_nan else "white", size=12.5, bold=is_nan, color=PEN if is_nan else INK)
    ax.text(105, y0 + 23, "index", ha="center", fontsize=12, color=GREEN, fontweight="bold")
    ax.text(40, 575, "Columns have names and types (dtypes). Rows have an index. A missing value is NaN, 'not a number'.",
            fontsize=12.5, color=INK)
    formula(fig, ax, 640, [("df[", INK), ("'cgpa'", BLUE), ("]", INK), ("  one column (a Series)      ", QUIET),
                           ("df.loc[", INK), ("5", GREEN), (", ", INK), ("'cgpa'", BLUE), ("]", INK), ("  one cell", QUIET)], size=13.5)
    scribble(ax, 690, 120, "a spreadsheet you can program!", size=15, rotation=-2)
    save(fig, "dataframe_anatomy.png")


def groupby_split_apply():
    H = 600
    fig, ax = card(H, "groupby: split, apply, combine",
                   "Placement rate by branch, in one line: df.groupby('branch')['placed'].mean()")
    df = _placement()
    rates = df.groupby("branch")["placed"].agg(["mean", "count"])
    colors = {"CSE": BLUE, "ECE": GREEN, "EE": ORANGE, "ME": PURPLE, "CE": PEN}
    fills = {"CSE": BLUE_F, "ECE": GREEN_F, "EE": ORANGE_F, "ME": PURPLE_F, "CE": "#fde8ec"}
    cell(ax, 40, 120, 200, 320, "", QUIET, GREY_F)
    ax.text(140, 150, "1,200 students", ha="center", fontsize=13, fontweight="bold", color=INK)
    for k, b in enumerate(df["branch"].sample(60, random_state=1)):
        ax.add_patch(plt.Circle((65 + (k % 6) * 30, 185 + (k // 6) * 24), 9, color=colors[b]))
    ax.text(300, 262, "split", fontsize=15, fontweight="bold", color=INK, ha="center")
    ax.annotate("", xy=(355, 280), xytext=(250, 280), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    for k, b in enumerate(["CSE", "ECE", "EE", "ME", "CE"]):
        y = 120 + k * 66
        cell(ax, 370, y, 230, 54, f"{b}: {int(rates.loc[b, 'count'])} students", colors[b], fills[b], size=12.5)
    ax.text(666, 250, "apply\nmean()", fontsize=14, fontweight="bold", color=INK, ha="center", va="center")
    ax.annotate("", xy=(720, 280), xytext=(612, 280), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    for k, b in enumerate(["CSE", "ECE", "EE", "ME", "CE"]):
        y = 120 + k * 66
        r = rates.loc[b, "mean"]
        ax.add_patch(plt.Rectangle((740, y + 10), 300 * r, 34, color=colors[b], alpha=0.85))
        ax.text(748 + 300 * r, y + 27, f"{100 * r:.0f}%", va="center", fontsize=13, fontweight="bold", color=colors[b])
    ax.text(890, 470, "combine: one number per branch", ha="center", fontsize=12.5, color=QUIET)
    formula(fig, ax, 570, [("df.groupby(", INK), ("'branch'", BLUE), (")[", INK), ("'placed'", GREEN), ("].", INK),
                           ("mean()", ORANGE), ("     the mean of a 0/1 column is a rate", QUIET)], size=14)
    scribble(ax, 640, 505, "CSE places most, CE least!", size=16, rotation=-2)
    save(fig, "groupby_split_apply.png")


def sklearn_api():
    H = 600
    fig, ax = card(H, "scikit-learn: every model speaks the same three words",
                   "Learn the pattern once, and you can use hundreds of models")
    steps = [("1. create", "model = KNeighborsClassifier(n_neighbors=5)", "choose the model and its settings", BLUE, BLUE_F),
             ("2. fit", "model.fit(X_train, y_train)", "learn from examples with answers", GREEN, GREEN_F),
             ("3. predict", "model.predict(X_new)", "answer for students it has never seen", ORANGE, ORANGE_F),
             ("4. score", "model.score(X_test, y_test)", "accuracy on held-out students", PURPLE, PURPLE_F)]
    for k, (name, code_, what, col, fill) in enumerate(steps):
        y = 110 + k * 88
        cell(ax, 40, y, 160, 70, name, col, fill, size=15)
        ax.text(230, y + 28, code_, fontsize=14.5, family="monospace", color=col, fontweight="bold")
        ax.text(230, y + 54, what, fontsize=12.5, color=INK)
    cell(ax, 760, 110, 300, 334, "", QUIET, GREY_F)
    ax.text(780, 140, "Swap one line, keep the rest:", fontsize=12.5, fontweight="bold", color=INK)
    for k, name in enumerate(["KNeighborsClassifier()", "LogisticRegression()", "DecisionTreeClassifier()",
                              "RandomForestClassifier()", "SVC()", "DummyClassifier()"]):
        ax.text(780, 180 + k * 40, name, fontsize=12.5, family="monospace", color=INK)
    ax.text(40, 490, "X: a table of features (one row per student).  y: the answers (placed or not).", fontsize=12.8, color=INK)
    formula(fig, ax, 572, [("X", BLUE), (" -> ", INK), ("fit", GREEN), (" -> ", INK), ("predict", ORANGE), (" -> ", INK),
                           ("score", PURPLE), ("     transformers use fit + transform instead", QUIET)], size=14)
    scribble(ax, 700, 520, "same API for every model!", size=16, rotation=-2)
    save(fig, "sklearn_api.png")


def pydata_timeline():
    H = 720
    fig, ax = card(H, "The tools were built by people who were stuck",
                   "Each library in this chapter started as one person's fix for their own daily frustration")
    events = [
        (2001, "Fernando\nPerez", "physics PhD\nstudent", "IPython: a better\ninteractive shell.\nBecomes Jupyter\nin 2014", BLUE, BLUE_F),
        (2003, "John\nHunter", "neurobiologist", "Matplotlib, to plot\nbrain recordings of\nepilepsy patients\nwithout MATLAB", ORANGE, ORANGE_F),
        (2006, "Travis\nOliphant", "professor", "NumPy 1.0 unites\ntwo rival array\nlibraries that had\nsplit the community", GREEN, GREEN_F),
        (2007, "David\nCournapeau", "student,\nGoogle Summer\nof Code", "scikit-learn starts\nas a summer project;\nINRIA releases\nit in 2010", PEN, "#fde8ec"),
        (2008, "Wes\nMcKinney", "hedge-fund\nanalyst", "pandas, because\nhis financial data\ntools were too slow\nand clumsy", PURPLE, PURPLE_F),
        (2020, "Ritchie\nVink", "engineer", "Polars, a DataFrame\nlibrary in Rust,\nmuch faster on\nlarge tables", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 330, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 328, field, ha="center", va="center", fontsize=10.6, color=col, fontweight="bold", style="italic",
                linespacing=1.1)
        ax.text(cx, 452, what, ha="center", va="center", fontsize=10.4, color=INK, linespacing=1.4)
    ax.text(40, 598, "None of these began at a big company or with a grant for 'AI tools'. They began as someone's annoyance",
            fontsize=12.5, color=INK)
    ax.text(40, 624, "with their own work, shared for free, and improved by thousands of volunteers.", fontsize=12.5, color=INK)
    scribble(ax, 430, 676, "frustration, then open source!", size=16, rotation=-1)
    save(fig, "pydata_timeline.png")


def knn_vote():
    H = 620
    fig, ax = card(H, "k-nearest neighbours: ask the students most like you",
                   "Each dot is a past student. A new student (star) gets the majority answer of the k closest ones")
    df = _placement()
    d = df[(df["cgpa"] < 10) & df["aptitude"].notna()].sample(160, random_state=3)
    ia = inset(fig, H, 70, 100, 510, 380)
    for val, col, name in [(1, GREEN, "placed"), (0, PEN, "not placed")]:
        sub = d[d["placed"] == val]
        ia.scatter(sub["cgpa"], sub["aptitude"], s=22, color=col, alpha=0.75, label=name)
    q = np.array([6.8, 60.0])
    xs = (d["cgpa"] - q[0]) / d["cgpa"].std()
    ys = (d["aptitude"] - q[1]) / d["aptitude"].std()
    near = d.iloc[np.argsort(np.hypot(xs, ys).to_numpy())[:5]]
    for _, r in near.iterrows():
        ia.plot([q[0], r["cgpa"]], [q[1], r["aptitude"]], color=INK, lw=1.2)
    ia.scatter(*q, marker="*", s=380, color=PURPLE, zorder=4, edgecolor="white")
    ia.set_xlabel("CGPA")
    ia.set_ylabel("aptitude score")
    ia.legend(loc="lower right")
    ia.grid(alpha=0.3)
    votes = int(near["placed"].sum())
    ax.text(620, 150, "New student: CGPA 6.8, aptitude 60", fontsize=13.5, fontweight="bold", color=PURPLE)
    ax.text(620, 190, "Her 5 nearest past students:", fontsize=13, color=INK)
    for k, (_, r) in enumerate(near.iterrows()):
        col = GREEN if r["placed"] == 1 else PEN
        ax.text(640, 225 + k * 30, f"CGPA {r['cgpa']:.2f}, aptitude {r['aptitude']:.0f}:  "
                + ("placed" if r["placed"] == 1 else "not placed"), fontsize=12.5, color=col, family="monospace")
    cell(ax, 620, 390, 440, 70, f"{votes} of 5 placed, 3 not: predict " + ("PLACED" if votes >= 3 else "NOT PLACED"),
         PURPLE, PURPLE_F, size=14)
    formula(fig, ax, 590, [("prediction = ", INK), ("majority vote", GREEN), (" of the ", INK), ("k nearest", PURPLE),
                           (" training points", INK), ("    no formula learned", QUIET)], size=14)
    scribble(ax, 640, 520, "a close call: k matters!", size=16, rotation=-2)
    save(fig, "knn_vote.png")


def feature_scaling():
    H = 600
    fig, ax = card(H, "Scale your features, or one column shouts over the others",
                   "Distance between two students: CGPA differs by 2 points, aptitude by 5 marks")
    ax.text(40, 130, "Raw numbers", fontsize=15, fontweight="bold", color=PEN)
    ax.text(40, 170, "CGPA:     8.5 vs 6.5   difference 2", fontsize=13.5, family="monospace", color=INK)
    ax.text(40, 200, "aptitude: 60  vs 55    difference 5", fontsize=13.5, family="monospace", color=INK)
    ax.text(40, 240, "distance = sqrt(2^2 + 5^2) = 5.39", fontsize=13.5, family="monospace", color=PEN, fontweight="bold")
    ax.text(40, 268, "aptitude decides almost everything, because", fontsize=12.5, color=INK)
    ax.text(40, 292, "its numbers are simply bigger", fontsize=12.5, color=INK)
    ax.text(580, 130, "Standardised (z-scores)", fontsize=15, fontweight="bold", color=GREEN)
    ax.text(580, 170, "CGPA:     std 1.0 -> 2.0 std apart", fontsize=13.5, family="monospace", color=INK)
    ax.text(580, 200, "aptitude: std 15  -> 0.33 std apart", fontsize=13.5, family="monospace", color=INK)
    ax.text(580, 240, "distance = sqrt(2.0^2 + 0.33^2) = 2.03", fontsize=13.5, family="monospace", color=GREEN,
            fontweight="bold")
    ax.text(580, 268, "now the big CGPA gap counts and the", fontsize=12.5, color=INK)
    ax.text(580, 292, "small aptitude gap does not", fontsize=12.5, color=INK)
    for x, share, col, label in [(40, [4, 25], PEN, "raw"), (580, [4.0, 0.11], GREEN, "scaled")]:
        tot = sum(share)
        w1 = 440 * share[0] / tot
        ax.add_patch(plt.Rectangle((x, 340), w1, 44, color=BLUE))
        ax.add_patch(plt.Rectangle((x + w1, 340), 440 - w1, 44, color=ORANGE))
        ax.text(x, 405, f"share of the squared distance: CGPA {100 * share[0] / tot:.0f}%, aptitude {100 * share[1] / tot:.0f}%",
                fontsize=12, color=col)
    cell(ax, 40, 440, 1020, 54, "Any method built on distance (k-NN, k-means, SVMs) needs scaled features. Trees do not.",
         PURPLE, PURPLE_F, size=13)
    formula(fig, ax, 572, [("z = ", INK), ("(x - mean)", BLUE), (" / ", INK), ("std", ORANGE),
                           ("      StandardScaler in scikit-learn", QUIET)], size=14)
    scribble(ax, 720, 520, "units can lie to distances!", size=16, rotation=-2)
    save(fig, "feature_scaling.png")



def split_three():
    H = 600
    fig, ax = card(H, "Three piles of data, like studying for an exam",
                   "The model may learn from one pile, choose its settings on another, and is judged once on the last")
    piles = [("Training set", "60%", "the textbook", "the model learns from these\nexamples, as many times as it likes", BLUE, BLUE_F, 600),
             ("Validation set", "20%", "the practice papers", "used to choose settings (like k)\nand compare models", ORANGE, ORANGE_F, 200),
             ("Test set", "20%", "the final exam", "opened ONCE, at the very end,\nto report the result honestly", PEN, "#fde8ec", 200)]
    x = 40
    for name, share, analogy, what, col, fill, w in piles:
        ww = w * 1020 / 1000
        ax.add_patch(FancyBboxPatch((x, 110), ww - 8, 64, boxstyle="round,pad=0,rounding_size=8", facecolor=fill,
                                    edgecolor=col, lw=2))
        ax.text(x + (ww - 8) / 2, 142, f"{name} ({share})", ha="center", va="center", fontsize=13.5, fontweight="bold", color=col)
        x += ww
    for k, (name, share, analogy, what, col, fill, w) in enumerate(piles):
        y = 210 + k * 80
        ax.text(40, y + 14, name, fontsize=14, fontweight="bold", color=col)
        ax.text(240, y + 14, analogy, fontsize=13.5, color=INK, style="italic")
        ax.text(500, y + 4, what, fontsize=12.3, color=INK, va="center", linespacing=1.35)
    cell(ax, 40, 450, 1020, 50, "If you peek at the final exam while studying, your exam score stops meaning anything.",
         PURPLE, PURPLE_F, size=13)
    scribble(ax, 620, 560, "never study from the final exam!", size=16, rotation=-2)
    save(fig, "split_three.png")


def overfit_poly():
    H = 600
    fig, ax = card(H, "Underfit, good fit, overfit",
                   "Twelve noisy points from a smooth curve. Three models of growing flexibility")
    rng = np.random.default_rng(4)
    x = np.sort(rng.uniform(0, 1, 12))
    y = np.sin(2 * np.pi * x) + rng.normal(0, 0.25, 12)
    xs = np.linspace(0, 1, 300)
    xt = np.sort(rng.uniform(0, 1, 200))
    yt = np.sin(2 * np.pi * xt) + rng.normal(0, 0.25, 200)
    for i, (deg, name, col) in enumerate([(1, "Underfit: a straight line", BLUE), (3, "Good fit: a cubic", GREEN),
                                          (11, "Overfit: degree 11", PEN)]):
        coef = np.polyfit(x, y, deg)
        tr = np.mean((np.polyval(coef, x) - y) ** 2)
        te = np.mean((np.polyval(coef, xt) - yt) ** 2)
        xx = 40 + i * 352
        ia = inset(fig, H, xx + 15, 135, 310, 250)
        ia.scatter(x, y, color=INK, s=22, zorder=3)
        ia.plot(xs, np.sin(2 * np.pi * xs), color=QUIET, ls="--", lw=1)
        ia.plot(xs, np.clip(np.polyval(coef, xs), -2.5, 2.5), color=col, lw=2.4)
        ia.set_ylim(-2.2, 2.2)
        ia.set_xticks([])
        ia.set_yticks([])
        ax.text(xx + 170, 118, name, ha="center", fontsize=13, fontweight="bold", color=col)
        ax.text(xx + 170, 415, f"error on these 12 points: {tr:.3f}", ha="center", fontsize=12, family="monospace", color=INK)
        te_txt = f"{te:.2f}" if te < 100 else f"{te / 1e6:.1f} million!"
        ax.text(xx + 170, 440, f"error on 200 new points:  {te_txt}", ha="center", fontsize=12, family="monospace",
                color=col, fontweight="bold")
    ax.text(40, 492, "Grey dashes: the true curve. The overfit model passes through every training point, noise included,",
            fontsize=12.5, color=INK)
    ax.text(40, 516, "and swings wildly between them. Low training error is not the goal; low error on NEW data is.",
            fontsize=12.5, color=INK)
    scribble(ax, 690, 570, "perfect on old data, useless on new!", size=15, rotation=-2)
    save(fig, "overfit_poly.png")


def kfold_card():
    H = 610
    fig, ax = card(H, "5-fold cross-validation: every student gets a turn in the exam hall",
                   "Split the training data into 5 folds. Train on 4, validate on the 5th. Repeat 5 times and average")
    accs = [0.74, 0.77, 0.72, 0.76, 0.75]
    for r in range(5):
        y = 110 + r * 62
        ax.text(40, y + 26, f"round {r + 1}", fontsize=13, fontweight="bold", color=INK, va="center")
        for f in range(5):
            val = f == r
            cell(ax, 160 + f * 132, y, 124, 50, "validate" if val else "train", ORANGE if val else BLUE,
                 ORANGE_F if val else BLUE_F, size=12.5, bold=val)
        ax.text(840, y + 26, f"accuracy {accs[r]:.2f}", fontsize=13.5, family="monospace", color=ORANGE, va="center",
                fontweight="bold")
    m = np.mean(accs)
    cell(ax, 40, 430, 1020, 54, f"Cross-validated accuracy = mean of 5 = {m:.3f}  (spread {np.std(accs):.3f})",
         PURPLE, PURPLE_F, size=14)
    formula(fig, ax, 585, [("CV score = ", INK), ("(1/K)", PURPLE), (" x sum of ", INK), ("score on fold k", ORANGE),
                           ("    every example validates exactly once", QUIET)], size=14)
    scribble(ax, 850, 82, "no lucky split!", size=16, rotation=-3)
    save(fig, "kfold_card.png")



def least_squares_card():
    H = 620
    fig, ax = card(H, "Least squares: the line that makes the squares smallest",
                   "Package against CGPA for 10 placed students. Each square shows one prediction error, squared")
    rng = np.random.default_rng(5)
    x = np.sort(rng.uniform(6, 9.5, 10))
    y = 4.5 + 1.1 * (x - 7) + rng.normal(0, 0.7, 10)
    b1, b0 = np.polyfit(x, y, 1)
    ia = inset(fig, H, 60, 100, 520, 420)
    xs = np.linspace(5.8, 9.7, 50)
    ia.plot(xs, b0 + b1 * xs, color=GREEN, lw=2.6)
    for xi, yi in zip(x, y):
        yh = b0 + b1 * xi
        side = abs(yi - yh)
        ia.add_patch(plt.Rectangle((xi, min(yi, yh)), side * 0.55, side, facecolor=ORANGE, alpha=0.25, edgecolor=ORANGE))
        ia.plot([xi, xi], [yi, yh], color=ORANGE, lw=1.5)
    ia.scatter(x, y, color=INK, s=30, zorder=3)
    ia.set_xlabel("CGPA")
    ia.set_ylabel("package (lakh per year)")
    ia.set_aspect(0.55)
    ia.grid(alpha=0.3)
    sse = np.sum((y - (b0 + b1 * x)) ** 2)
    ax.text(620, 150, "The green line:", fontsize=13.5, fontweight="bold", color=GREEN)
    ax.text(620, 182, f"package = {b0:.2f} + {b1:.2f} x CGPA", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    ax.text(620, 232, "Orange: each error (actual - predicted),", fontsize=12.8, color=INK)
    ax.text(620, 256, "drawn as a square of that size.", fontsize=12.8, color=INK)
    ax.text(620, 296, f"Total area of the squares = {sse:.2f}", fontsize=13.5, family="monospace", color=ORANGE, fontweight="bold")
    cell(ax, 620, 330, 440, 110, "", PURPLE, PURPLE_F)
    ax.text(640, 362, "Move or tilt the line in any way and", fontsize=13, color=INK)
    ax.text(640, 388, "the total area grows. That is what", fontsize=13, color=INK)
    ax.text(640, 414, "'least squares' means.", fontsize=13, fontweight="bold", color=PURPLE)
    formula(fig, ax, 590, [("minimise  ", INK), ("sum of ", QUIET), ("(y - ", ORANGE), ("Xw", GREEN), (")^2", ORANGE),
                           ("     solution: w = (X^T X)^-1 X^T y", PURPLE)], size=14)
    scribble(ax, 640, 500, "smallest total square = best line!", size=15, rotation=-2)
    save(fig, "least_squares_card.png")


def regression_timeline():
    H = 720
    fig, ax = card(H, "A lost planet, a priority fight, and tall parents",
                   "How the most used formula in statistics was born, and why it is called 'regression'")
    events = [
        (1801, "Giuseppe\nPiazzi", "astronomer", "Finds the dwarf\nplanet Ceres, then\nloses it behind\nthe Sun", ORANGE, ORANGE_F),
        (1801, "Carl Friedrich\nGauss, age 24", "mathematician", "Predicts where Ceres\nwill reappear. It is\nfound there on\n31 December", BLUE, BLUE_F),
        (1805, "Adrien-Marie\nLegendre", "mathematician", "First to publish\nleast squares, for\nthe orbits of\ncomets", GREEN, GREEN_F),
        (1809, "Gauss\nagain", "mathematician", "Publishes it and\nsays he used it\nsince 1795. Legendre\nis furious", PEN, "#fde8ec"),
        (1886, "Francis\nGalton", "polymath", "Tall parents' children\nare tall, but less so:\n'regression towards\nmediocrity'", PURPLE, PURPLE_F),
        (2020, "Scaling\nlaws", "AI labs", "A straight line on\na log-log plot\nplans billion-dollar\ntraining runs", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 318, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic")
        ax.text(cx, 440, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "The method was invented to find planets and comets from a few noisy telescope readings. The name came",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "eighty years later from heights of families, and stuck to the method forever.", fontsize=12.5, color=INK)
    scribble(ax, 420, 670, "a planet found with a pencil!", size=16, rotation=-1)
    save(fig, "regression_timeline.png")



def sigmoid_squash():
    H = 620
    fig, ax = card(H, "Bend the line: from any number to a probability",
                   "40 students, placed (1) or not (0), against one score. A straight line escapes; the S-curve cannot")
    rng = np.random.default_rng(3)
    z = np.sort(rng.uniform(-6, 6, 40))
    yv = (rng.random(40) < 1 / (1 + np.exp(-1.1 * z))).astype(int)
    b1, b0 = np.polyfit(z, yv, 1)
    zs = np.linspace(-7, 7, 200)
    for k, (title, col) in enumerate([("A straight line", ORANGE), ("The sigmoid", GREEN)]):
        a = inset(fig, H, 50 + k * 540, 110, 490, 330)
        a.scatter(z, yv + rng.uniform(-0.03, 0.03, 40), s=22, color=INK, zorder=3)
        if k == 0:
            a.plot(zs, b0 + b1 * zs, color=col, lw=2.6)
            a.axhspan(1, 1.6, color=ORANGE, alpha=0.12)
            a.axhspan(-0.6, 0, color=ORANGE, alpha=0.12)
            a.text(-6.8, 1.35, "'probability' above 1 ?", color=ORANGE, fontsize=11, fontweight="bold")
            a.text(1.2, -0.4, "below 0 ?", color=ORANGE, fontsize=11, fontweight="bold")
        else:
            a.plot(zs, 1 / (1 + np.exp(-1.1 * zs)), color=col, lw=2.6)
            a.axhline(0.5, color=PURPLE, ls="--", lw=1.4)
            a.text(-6.8, 0.56, "0.5: the decision line", color=PURPLE, fontsize=11, fontweight="bold")
        a.set_ylim(-0.6, 1.6)
        a.set_title(title, fontsize=13, color=col, fontweight="bold")
        a.set_xlabel("score z = w . x + b")
        a.grid(alpha=0.3)
    formula(fig, ax, 590, [("p = ", INK), ("sigma(z)", GREEN), (" = 1 / (1 + e^(-z))", INK),
                           ("     always between 0 and 1", QUIET)], size=14.5)
    scribble(ax, 640, 500, "squash, don't stretch!", size=16, rotation=-2)
    save(fig, "sigmoid_squash.png")


def log_loss_card():
    H = 620
    fig, ax = card(H, "Log loss: a confident mistake is expensive",
                   "The penalty for one student, depending on the probability the model gave to 'placed'")
    a = inset(fig, H, 60, 100, 560, 380)
    pp = np.linspace(0.01, 0.99, 200)
    a.plot(pp, -np.log(pp), color=GREEN, lw=2.8, label="student was placed (y = 1): -log p")
    a.plot(pp, -np.log(1 - pp), color=PEN, lw=2.8, label="student was not placed (y = 0): -log(1 - p)")
    for x0, c in [(0.9, GREEN), (0.1, GREEN)]:
        a.scatter([x0], [-np.log(x0)], s=60, color=c, zorder=3)
    a.annotate("said 0.9, right:\ncost 0.11", (0.9, 0.105), (0.36, 0.12), fontsize=11, color=GREEN,
               arrowprops=dict(arrowstyle="->", color=GREEN))
    a.annotate("said 0.1, wrong:\ncost 2.30", (0.1, 2.30), (0.2, 3.6), fontsize=11, color=GREEN,
               arrowprops=dict(arrowstyle="->", color=GREEN))
    a.set_xlabel("probability the model gave to 'placed'")
    a.set_ylabel("penalty")
    a.set_ylim(0, 4.7)
    a.legend(fontsize=10, loc="upper center")
    a.grid(alpha=0.3)
    cell(ax, 660, 130, 420, 150, "", BLUE, BLUE_F)
    ax.text(680, 165, "This is cross-entropy from Chapter I.6,", fontsize=12.8, color=INK)
    ax.text(680, 191, "with only two classes.", fontsize=12.8, color=INK)
    ax.text(680, 230, "Squared error on a sigmoid gives a bumpy", fontsize=12.8, color=INK)
    ax.text(680, 256, "loss; log loss gives one smooth bowl.", fontsize=12.8, color=BLUE, fontweight="bold")
    cell(ax, 660, 310, 420, 110, "", PURPLE, PURPLE_F)
    ax.text(680, 346, "Its gradient is beautifully simple:", fontsize=12.8, color=INK)
    ax.text(680, 384, "(p - y) x", fontsize=17, family="monospace", color=PURPLE, fontweight="bold")
    formula(fig, ax, 590, [("L = ", INK), ("-[ y log p", GREEN), ("  +  ", INK), ("(1 - y) log(1 - p) ]", PEN),
                           ("   averaged over students", QUIET)], size=14.5)
    scribble(ax, 700, 480, "being sure and wrong hurts most", size=15, rotation=-2)
    save(fig, "log_loss_card.png")


def logistic_timeline():
    H = 720
    fig, ax = card(H, "One S-shaped curve, from population growth to chatbot leaderboards",
                   "The logistic curve was found again and again, long before machine learning picked it up")
    events = [
        (1838, "Pierre-François\nVerhulst", "mathematician", "Population cannot\ngrow forever: it\nfollows an S-curve\nand levels off", ORANGE, ORANGE_F),
        (1920, "Raymond Pearl &\nLowell Reed", "biologists", "Rediscover the\ncurve to forecast\nthe US population", BLUE, BLUE_F),
        (1929, "Ernst\nZermelo", "set theorist", "Ranks chess players\nfrom who beat whom:\nthe same curve,\nin disguise", GREEN, GREEN_F),
        (1944, "Joseph\nBerkson", "medical\nstatistician", "Coins 'logit' and\nuses it for drug\ndoses, against the\nprobit fans", PEN, "#fde8ec"),
        (1958, "David\nCox", "statistician", "Logistic regression\nfor 0/1 outcomes\nwith many features,\nas we use it today", PURPLE, PURPLE_F),
        (2024, "Chatbot\nArena", "LLM leaderboard", "Ranks chatbots from\nmillions of human\nvotes with a\nlogistic model", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic",
                linespacing=1.1)
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Each time, someone needed a quantity that grows, but cannot go past a ceiling. A probability is exactly",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "such a quantity: it can rise with evidence, but never above 1.", fontsize=12.5, color=INK)
    scribble(ax, 400, 670, "same curve, five different jobs!", size=16, rotation=-1)
    save(fig, "logistic_timeline.png")



def mean_median_card():
    H = 620
    fig, ax = card(H, "One student, one crore: the mean moves, the median does not",
                   "Packages of 11 placed students (lakh per year), before and after one dream offer")
    base = np.array([3.2, 3.6, 3.8, 4.0, 4.2, 4.5, 4.8, 5.0, 5.5, 6.0, 6.5])
    for k, (vals, title) in enumerate([(base, "Without the outlier"), (np.r_[base[:-1], 100.0], "One student gets 100")]):
        a = inset(fig, H, 50 + k * 540, 125, 490, 250)
        show = np.minimum(vals, 14)
        a.scatter(show, np.zeros_like(show), s=90, color=BLUE, zorder=3)
        if vals.max() > 14:
            a.annotate("100 lakh\n(off the chart)", (14, 0), (11.2, 0.55), fontsize=11, color=PEN, fontweight="bold",
                       arrowprops=dict(arrowstyle="->", color=PEN))
        a.axvline(np.mean(vals), color=ORANGE, lw=2.6)
        a.axvline(np.median(vals), color=GREEN, lw=2.6, ls="--")
        a.text(np.mean(vals) + (0.15 if vals.max() < 14 else -2.6), -0.7, f"mean {np.mean(vals):.1f}", color=ORANGE, fontsize=12, fontweight="bold")
        a.text(np.median(vals) + 0.15, 0.75, f"median {np.median(vals):.1f}", color=GREEN, fontsize=12, fontweight="bold")
        a.set_xlim(2.5, 14.5)
        a.set_ylim(-1, 1.2)
        a.set_yticks([])
        a.set_xlabel("package (lakh per year)")
        a.set_title(title, fontsize=13, color=INK, fontweight="bold")
        a.grid(alpha=0.3, axis="x")
    cell(ax, 60, 440, 1000, 80, "", PURPLE, PURPLE_F)
    ax.text(80, 472, "Brochure: 'Average package 13.1 lakh!'   Typical student: about 4.5 lakh.", fontsize=13.5,
            color=INK, fontweight="bold")
    ax.text(80, 500, "Both numbers are true. Only one of them describes the typical student.", fontsize=12.8, color=PURPLE)
    formula(fig, ax, 590, [("mean = sum / n", ORANGE), ("   (pulled by every value)      ", QUIET),
                           ("median = the middle value", GREEN), ("   (ignores how far)", QUIET)], size=13.5)
    scribble(ax, 650, 562, "always ask: mean or median?", size=15, rotation=-2)
    save(fig, "mean_median_card.png")


def anscombe_card():
    H = 640
    fig, ax = card(H, "Anscombe's quartet: same numbers, different stories",
                   "Four datasets with the same mean, variance, correlation and best-fit line (Anscombe, 1973)")
    x = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5], float)
    ys = [np.array([8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
          np.array([9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
          np.array([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73])]
    x4 = np.array([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], float)
    y4 = np.array([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])
    sets = [(x, ys[0], "I: a straight line"), (x, ys[1], "II: a curve"), (x, ys[2], "III: one outlier"),
            (x4, y4, "IV: one point decides")]
    xs = np.linspace(2, 20, 10)
    for i, (xx, yy, t) in enumerate(sets):
        a = inset(fig, H, 40 + i * 270, 125, 240, 250)
        a.scatter(xx, yy, s=22, color=BLUE, zorder=3)
        a.plot(xs, 3 + 0.5 * xs, color=ORANGE, lw=2)
        a.set_xlim(2, 20)
        a.set_ylim(2, 14)
        a.set_title(t, fontsize=11.5, color=INK, fontweight="bold")
        a.tick_params(labelsize=8)
        a.grid(alpha=0.3)
    cell(ax, 60, 410, 1000, 110, "", GREEN, GREEN_F)
    ax.text(80, 445, "All four: mean x = 9, mean y = 7.50, variance of x = 11, correlation = 0.82, line y = 3 + 0.5x.",
            fontsize=13, color=INK, fontweight="bold")
    ax.text(80, 478, "A summary number squeezes a whole dataset into one value. Plot first, summarise second.",
            fontsize=12.8, color=GREEN)
    scribble(ax, 330, 590, "never trust a statistic you have not plotted", size=16, rotation=-1)
    save(fig, "anscombe_card.png")


def stats_timeline():
    H = 720
    fig, ax = card(H, "From coin tosses to the average man to the wisdom of crowds",
                   "How the bell curve and the summary statistic were born")
    events = [
        (1733, "Abraham\nde Moivre", "mathematician", "Shows coin-toss\ncounts follow a\nbell curve, while\nadvising gamblers", ORANGE, ORANGE_F),
        (1835, "Adolphe\nQuetelet", "astronomer", "Invents 'the\naverage man' from\nchest sizes and\ncrime records", BLUE, BLUE_F),
        (1889, "Francis\nGalton", "polymath", "A board of pins\nturns falling beads\ninto a bell curve,\nevery time", GREEN, GREEN_F),
        (1895, "Karl\nPearson", "statistician", "Puts correlation\ninto one number\nbetween -1 and 1", PEN, "#fde8ec"),
        (1907, "Galton\nagain", "at a fair", "787 guesses of an\nox's weight: the\nmedian is within\n1% of the truth", PURPLE, PURPLE_F),
        (1952, "US Air\nForce", "cockpit design", "4,063 pilots, 10\nbody sizes: not\none is average\nin all ten", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 318, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic")
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Statistics began as gamblers' arithmetic and astronomers' error curves, then turned to people, and the",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "same two lessons keep returning: averages are powerful, and no single person is average.", fontsize=12.5,
            color=INK)
    scribble(ax, 380, 670, "the middle of 787 guesses: almost exact!", size=16, rotation=-1)
    save(fig, "stats_timeline.png")



def ci_card():
    H = 640
    fig, ax = card(H, "A 95% confidence interval: the net, not the fish",
                   "40 different samples of 30 students each; each gives an interval for the true average package")
    rng = np.random.default_rng(11)
    mu, sd, n = 4.8, 1.76, 30
    a = inset(fig, H, 60, 100, 600, 405)
    miss = 0
    for i in range(40):
        smp = rng.normal(mu, sd, n)
        m, se = smp.mean(), smp.std(ddof=1) / np.sqrt(n)
        lo, hi = m - 1.96 * se, m + 1.96 * se
        ok = lo <= mu <= hi
        miss += not ok
        a.plot([lo, hi], [i, i], color=GREEN if ok else PEN, lw=2.4)
        a.scatter([m], [i], s=14, color=INK, zorder=3)
    a.axvline(mu, color=BLUE, lw=2, ls="--")
    a.text(mu + 0.03, 40.5, "true mean (unknown in real life)", color=BLUE, fontsize=11, fontweight="bold")
    a.set_ylim(-1, 43)
    a.set_yticks([])
    a.set_xlabel("average package (lakh)")
    a.grid(alpha=0.3, axis="x")
    ax.text(700, 150, f"{40 - miss} of 40 intervals catch the true mean", fontsize=14, fontweight="bold", color=GREEN)
    ax.text(700, 180, f"{miss} miss it (red)", fontsize=14, fontweight="bold", color=PEN)
    cell(ax, 690, 220, 400, 160, "", PURPLE, PURPLE_F)
    ax.text(710, 255, "'95%' describes the method:", fontsize=12.8, color=INK, fontweight="bold")
    ax.text(710, 283, "about 95 in 100 nets thrown this", fontsize=12.8, color=INK)
    ax.text(710, 309, "way catch the true value.", fontsize=12.8, color=INK)
    ax.text(710, 345, "Any one net either caught it or not.", fontsize=12.8, color=PURPLE, fontweight="bold")
    formula(fig, ax, 600, [("mean ", INK), ("+/- 1.96 x ", ORANGE), ("s / sqrt(n)", GREEN),
                           ("     standard error from Chapter I.8", QUIET)], size=14)
    scribble(ax, 720, 460, "throw the net, check the catch", size=15, rotation=-2)
    save(fig, "ci_card.png")


def testing_timeline():
    H = 720
    fig, ax = card(H, "A brewer, a tea party and a bootstrap",
                   "How we learned to tell a real difference from luck")
    events = [
        (1908, "W. S. Gosset\n('Student')", "Guinness brewer", "Small samples of\nbarley need a new\ncurve: the t\ndistribution", ORANGE, ORANGE_F),
        (1925, "Ronald\nFisher", "statistician", "His textbook makes\n'p below 0.05' a\nconvenient rule\nof thumb", BLUE, BLUE_F),
        (1933, "Neyman and\nPearson", "statisticians", "Tests as decisions:\ntwo kinds of error,\nfalse alarms and\nmisses", GREEN, GREEN_F),
        (1935, "The lady\ntasting tea", "Fisher's story", "Can she taste\nwhether milk went\nin first? 8 cups\ndecide", PEN, "#fde8ec"),
        (1979, "Bradley\nEfron", "statistician", "The bootstrap:\nresample your own\ndata to measure\nuncertainty", PURPLE, PURPLE_F),
        (2024, "Error bars\nfor evals", "LLM evaluation", "Benchmarks for\nlanguage models\nget confidence\nintervals", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 318, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic")
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Every step answered the same question with better tools: is this difference real, or would it",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "disappear if we looked again with a fresh sample?", fontsize=12.5, color=INK)
    scribble(ax, 420, 670, "the t-test was born in a brewery!", size=16, rotation=-1)
    save(fig, "testing_timeline.png")



def bayes_update_card():
    from scipy import stats as st
    H = 640
    fig, ax = card(H, "Bayesian updating: belief before data, plus data, gives belief after",
                   "A new company's placement rate. Prior: 'usually around 50%'. Data: 7 of 10 students placed")
    a = inset(fig, H, 60, 100, 620, 400)
    pp = np.linspace(0, 1, 400)
    a.plot(pp, st.beta.pdf(pp, 5, 5), color=QUIET, lw=2.4, ls="--", label="before: Beta(5, 5)")
    a.plot(pp, st.beta.pdf(pp, 8, 4), color=BLUE, lw=1.6, alpha=0.7, label="data alone: 7 of 10")
    post = st.beta(12, 8)
    a.plot(pp, post.pdf(pp), color=GREEN, lw=3, label="after: Beta(12, 8)")
    lo, hi = post.ppf([0.025, 0.975])
    sel = (pp >= lo) & (pp <= hi)
    a.fill_between(pp[sel], post.pdf(pp[sel]), color=GREEN, alpha=0.18)
    a.set_xlabel("placement rate p")
    a.set_ylabel("belief (density)")
    a.legend(fontsize=10.5, loc="upper left")
    a.grid(alpha=0.3)
    ax.text(720, 150, "Posterior mean", fontsize=13, color=INK, fontweight="bold")
    ax.text(720, 180, "(5 + 7) / (10 + 10) = 0.60", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    ax.text(720, 225, "95% credible interval", fontsize=13, color=INK, fontweight="bold")
    ax.text(720, 255, f"{lo:.2f} to {hi:.2f}", fontsize=14, family="monospace", color=GREEN, fontweight="bold")
    cell(ax, 710, 290, 380, 160, "", PURPLE, PURPLE_F)
    ax.text(730, 325, "The prior acts like 10 imaginary", fontsize=12.8, color=INK)
    ax.text(730, 351, "students (5 placed, 5 not). With", fontsize=12.8, color=INK)
    ax.text(730, 377, "1,000 real students, it hardly", fontsize=12.8, color=INK)
    ax.text(730, 403, "matters any more.", fontsize=12.8, color=PURPLE, fontweight="bold")
    formula(fig, ax, 600, [("posterior ", GREEN), ("is proportional to ", INK), ("likelihood ", BLUE), ("x ", INK),
                           ("prior", QUIET), ("     Bayes, Chapter I.5", QUIET)], size=14)
    scribble(ax, 740, 500, "this time we can say 'probably'!", size=14, rotation=-2)
    save(fig, "bayes_update_card.png")


def distribution_zoo():
    from scipy import stats as st
    H = 700
    fig, ax = card(H, "The distributions machine learning actually uses",
                   "Each one is a shape of randomness, and each has a job somewhere in this book")
    items = [
        ("Uniform", "weight initialisation,\nrandom search", lambda a: a.bar([0, 1, 2, 3], [0.25] * 4, color=BLUE)),
        ("Bernoulli / Binomial", "dropout, accuracy,\nplaced or not", lambda a: a.bar(range(11), st.binom.pmf(range(11), 10, 0.3), color=ORANGE)),
        ("Categorical", "softmax over the\nnext token", lambda a: a.bar(range(5), [0.45, 0.25, 0.15, 0.1, 0.05], color=PURPLE)),
        ("Poisson", "counts: requests,\nbacklogs", lambda a: a.bar(range(9), st.poisson.pmf(range(9), 1.5), color=PEN)),
        ("Exponential", "waiting time,\nlatency", lambda a: a.plot(np.linspace(0, 4, 100), st.expon.pdf(np.linspace(0, 4, 100)), color=GREEN, lw=2.5)),
        ("Normal", "noise, init, diffusion\nmodels, averages", lambda a: a.plot(np.linspace(-3, 3, 100), st.norm.pdf(np.linspace(-3, 3, 100)), color=BLUE, lw=2.5)),
        ("Log-normal", "packages, incomes,\nfile sizes", lambda a: a.plot(np.linspace(0.01, 4, 100), st.lognorm.pdf(np.linspace(0.01, 4, 100), 0.5), color=ORANGE, lw=2.5)),
        ("Beta", "belief about a\nrate (Bayes)", lambda a: a.plot(np.linspace(0, 1, 100), st.beta.pdf(np.linspace(0, 1, 100), 12, 8), color=GREEN, lw=2.5)),
    ]
    for i, (name, job, draw) in enumerate(items):
        r, c = divmod(i, 4)
        x0, y0 = 40 + c * 268, 105 + r * 270
        cell(ax, x0, y0, 250, 250, "", RULE, "#ffffff")
        a = inset(fig, H, x0 + 25, y0 + 45, 200, 110)
        draw(a)
        a.set_xticks([])
        a.set_yticks([])
        for sp in a.spines.values():
            sp.set_visible(False)
        ax.text(x0 + 125, y0 + 28, name, ha="center", fontsize=13, fontweight="bold", color=INK)
        ax.text(x0 + 125, y0 + 205, job, ha="center", va="center", fontsize=11, color=QUIET, linespacing=1.3)
    scribble(ax, 420, 670, "know the shape, know the job", size=16, rotation=-1)
    save(fig, "distribution_zoo.png")


def bayes_history_timeline():
    H = 720
    fig, ax = card(H, "A minister, a sunrise, a codebreaker and a casino",
                   "How Bayesian thinking and random sampling grew up")
    events = [
        (1763, "Thomas\nBayes", "minister", "His friend Richard\nPrice publishes his\nrule after Bayes\ndies", ORANGE, ORANGE_F),
        (1814, "Pierre-Simon\nLaplace", "mathematician", "Asks: what is the\nchance the Sun\nrises tomorrow?", BLUE, BLUE_F),
        (1933, "William R.\nThompson", "pathologist", "Proposes testing\ntreatments by\nsampling from your\nbeliefs", GREEN, GREEN_F),
        (1941, "Alan\nTuring", "codebreaker", "Weighs evidence\nwith Bayes to break\nNaval Enigma at\nBletchley Park", PEN, "#fde8ec"),
        (1946, "Stanislaw\nUlam", "mathematician", "Playing solitaire,\ninvents Monte Carlo\nsimulation", PURPLE, PURPLE_F),
        (2011, "Air France\n447", "search team", "A Bayesian map\nfinds the wreck\nafter two years\nof searching", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 318, field, ha="center", va="center", fontsize=10.8, color=col, fontweight="bold", style="italic")
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Bayes' rule waited almost two centuries for its moment: it needed hard problems with little data,",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "and computers to do the sums.", fontsize=12.5, color=INK)
    scribble(ax, 420, 670, "a rule published by a friend!", size=16, rotation=-1)
    save(fig, "bayes_history_timeline.png")



def penalty_shapes():
    H = 690
    fig, ax = card(H, "Why L1 makes weights exactly zero and L2 only makes them small",
                   "Two weights. Ellipses: equal loss. Shaded: the weights the penalty allows. The answer is where they first touch")
    w1, w2 = np.meshgrid(np.linspace(-1.5, 2.5, 300), np.linspace(-1.5, 2.5, 300))
    loss = 2.2 * (w1 - 1.6) ** 2 + 0.9 * (w2 - 0.9) ** 2 + 1.0 * (w1 - 1.6) * (w2 - 0.9)
    for k, (title, col, fill) in enumerate([("L2 (ridge): a circle", BLUE, BLUE_F), ("L1 (lasso): a diamond", ORANGE, ORANGE_F)]):
        a = inset(fig, H, 60 + k * 540, 130, 440, 370)
        a.contour(w1, w2, loss, levels=[0.15, 0.6, 1.3, 2.3, 3.6], colors=QUIET, linewidths=1)
        a.scatter([1.6], [0.9], color=INK, s=40, zorder=4)
        a.text(1.68, 0.98, "no penalty", fontsize=10.5, color=INK)
        if k == 0:
            a.add_patch(plt.Circle((0, 0), 1.0, color=col, alpha=0.25))
            a.scatter([0.913], [0.408], color=col, s=80, zorder=5)
            a.text(0.35, -0.35, "touches at (0.91, 0.41):\nboth weights small,\nneither zero", fontsize=10.5, color=col, fontweight="bold")
        else:
            a.add_patch(plt.Polygon([[1.2, 0], [0, 1.2], [-1.2, 0], [0, -1.2]], color=col, alpha=0.25))
            a.scatter([1.2], [0.0], color=col, s=80, zorder=5)
            a.text(0.3, -0.75, "touches at a corner:\nw2 = 0 exactly", fontsize=10.5, color=col, fontweight="bold")
        a.axhline(0, color=RULE, lw=1)
        a.axvline(0, color=RULE, lw=1)
        a.set_xlim(-1.5, 2.5)
        a.set_ylim(-1.5, 2.5)
        a.set_aspect("equal")
        a.set_xlabel("w1")
        a.set_ylabel("w2")
        a.set_title(title, fontsize=13, color=col, fontweight="bold")
    formula(fig, ax, 600, [("loss ", INK), ("+ lambda x sum w^2", BLUE), ("    or    ", QUIET), ("loss ", INK),
                           ("+ lambda x sum |w|", ORANGE)], size=14)
    scribble(ax, 600, 668, "corners stick out, so they get hit first!", size=15, rotation=-1)
    save(fig, "penalty_shapes.png")


def bias_variance_card():
    H = 620
    fig, ax = card(H, "Bias and variance: the price of being too free or too strict",
                   "Ridge regression on 60 students at a time, repeated 300 times; error split into its two parts")
    alphas = np.array([0.01, 1, 10, 30, 100, 300])
    bias2 = np.array([0.093, 0.094, 0.238, 0.507, 1.011, 1.538])
    var = np.array([4.629, 2.505, 0.813, 0.415, 0.165, 0.079])
    a = inset(fig, H, 60, 100, 640, 400)
    a.plot(alphas, var, "-o", color=PEN, lw=2.4, label="variance (wobble between training sets)")
    a.plot(alphas, bias2, "-o", color=BLUE, lw=2.4, label="bias squared (systematic miss)")
    a.plot(alphas, bias2 + var, "-o", color=INK, lw=3, label="total error")
    a.set_xscale("log")
    a.set_xlabel("penalty strength lambda (log scale)")
    a.set_ylabel("squared error (lakh squared)")
    a.axvspan(15, 60, color=GREEN, alpha=0.12)
    a.text(16, 3.4, "sweet\nspot", color=GREEN, fontsize=12, fontweight="bold")
    a.legend(fontsize=10, loc="upper right")
    a.grid(alpha=0.3)
    cell(ax, 740, 140, 350, 150, "", PEN, "#fde8ec")
    ax.text(760, 175, "Small lambda: free weights.", fontsize=12.8, color=INK, fontweight="bold")
    ax.text(760, 203, "Each training set gives a very", fontsize=12.5, color=INK)
    ax.text(760, 228, "different model: high variance.", fontsize=12.5, color=INK)
    cell(ax, 740, 320, 350, 150, "", BLUE, BLUE_F)
    ax.text(760, 355, "Large lambda: weights pinned", fontsize=12.8, color=INK, fontweight="bold")
    ax.text(760, 383, "near zero. Stable, but wrong", fontsize=12.5, color=INK)
    ax.text(760, 408, "in the same way: high bias.", fontsize=12.5, color=INK)
    formula(fig, ax, 590, [("expected error = ", INK), ("bias^2", BLUE), (" + ", INK), ("variance", PEN),
                           (" + noise", QUIET)], size=14.5)
    scribble(ax, 760, 520, "regularisation buys stability", size=15, rotation=-2)
    save(fig, "bias_variance_card.png")


def regularisation_timeline():
    H = 720
    fig, ax = card(H, "Taming wild weights: from Moscow to modern LLM training",
                   "The same idea, a small penalty for complexity, invented again and again")
    events = [
        (1943, "Andrey\nTikhonov", "mathematician", "Stabilises unsolvable\n'ill-posed' equations\nby preferring\nsmall solutions", ORANGE, ORANGE_F),
        (1970, "Hoerl and\nKennard", "industrial\nstatisticians", "Ridge regression:\nadd a ridge to the\ndiagonal, fix\ncollinearity", BLUE, BLUE_F),
        (1991, "Krogh and\nHertz", "physicists", "Weight decay makes\nneural networks\ngeneralise\nbetter", GREEN, GREEN_F),
        (1996, "Robert\nTibshirani", "statistician", "The lasso: the\nabsolute-value\npenalty selects\nfeatures", PEN, "#fde8ec"),
        (2012, "Hinton's\ngroup", "deep learning", "Dropout: switch\noff random neurons\nwhile training", PURPLE, PURPLE_F),
        (2017, "Loshchilov\nand Hutter", "AdamW", "Decoupled weight\ndecay, now in\nalmost every LLM\ntraining run", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic",
                linespacing=1.1)
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "A mathematician's trick for unstable equations became the default setting of logistic regression in",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "scikit-learn and of every large language model's optimiser.", fontsize=12.5, color=INK)
    scribble(ax, 420, 670, "one tiny penalty, five inventions", size=16, rotation=-1)
    save(fig, "regularisation_timeline.png")



def confusion_card():
    H = 640
    fig, ax = card(H, "The confusion matrix: four kinds of answer, not one",
                   "1,200 students; the model flags 'at risk' (not placed) when P(at risk) is 0.5 or more")
    cells_ = [(0, 0, "True negative", "458", "safe, called safe", GREEN, GREEN_F),
              (0, 1, "False positive", "150", "safe, but flagged:\nan extra mock interview", ORANGE, ORANGE_F),
              (1, 0, "False negative", "148", "at risk, but missed:\nthe costly mistake", PEN, "#fde8ec"),
              (1, 1, "True positive", "444", "at risk, and caught", BLUE, BLUE_F)]
    ox, oy, w, h = 170, 140, 240, 170
    ax.text(ox + w, 112, "model says", ha="center", fontsize=13, color=QUIET, fontweight="bold")
    ax.text(ox + w / 2, 132, "safe", ha="center", fontsize=12, color=INK)
    ax.text(ox + 1.5 * w, 132, "at risk", ha="center", fontsize=12, color=INK)
    ax.text(60, oy + h, "truth", ha="center", fontsize=13, color=QUIET, fontweight="bold", rotation=90)
    ax.text(122, oy + h / 2, "safe", ha="center", va="center", fontsize=12, color=INK)
    ax.text(122, oy + 1.5 * h, "at risk", ha="center", va="center", fontsize=12, color=INK)
    for r, c, name, num, desc, col, fill in cells_:
        x, y = ox + c * w, oy + r * h
        cell(ax, x + 4, y + 4, w - 8, h - 8, "", col, fill)
        ax.text(x + w / 2, y + 40, name, ha="center", fontsize=13, fontweight="bold", color=col)
        ax.text(x + w / 2, y + 85, num, ha="center", fontsize=26, fontweight="bold", color=INK)
        ax.text(x + w / 2, y + 130, desc, ha="center", va="center", fontsize=10.8, color=INK, linespacing=1.3)
    ax.text(680, 170, "Precision = 444 / 594 = 0.75", fontsize=13.5, family="monospace", color=BLUE, fontweight="bold")
    ax.text(680, 198, "of the students we flag, how many need help", fontsize=11.5, color=QUIET)
    ax.text(680, 250, "Recall = 444 / 592 = 0.75", fontsize=13.5, family="monospace", color=PEN, fontweight="bold")
    ax.text(680, 278, "of the students who need help, how many we flag", fontsize=11.5, color=QUIET)
    ax.text(680, 330, "Accuracy = 902 / 1200 = 0.75", fontsize=13.5, family="monospace", color=INK, fontweight="bold")
    ax.text(680, 358, "treats both mistakes as equally bad", fontsize=11.5, color=QUIET)
    cell(ax, 670, 400, 380, 90, "", PURPLE, PURPLE_F)
    ax.text(690, 435, "Mrs. F. One cares most about the", fontsize=12.8, color=INK)
    ax.text(690, 462, "148 missed students: recall.", fontsize=12.8, color=PURPLE, fontweight="bold")
    formula(fig, ax, 600, [("precision = TP / (TP + FP)", BLUE), ("      ", INK), ("recall = TP / (TP + FN)", PEN)], size=14)
    scribble(ax, 760, 540, "which mistake hurts more?", size=15, rotation=-2)
    save(fig, "confusion_card.png")


def threshold_card():
    H = 640
    fig, ax = card(H, "Move the threshold, trade one mistake for the other",
                   "Scores of safe and at-risk students overlap. Wherever the line goes, someone is on the wrong side")
    rng = np.random.default_rng(4)
    safe = rng.normal(-1.0, 1.0, 4000)
    risk = rng.normal(1.0, 1.0, 4000)
    a = inset(fig, H, 60, 100, 660, 400)
    bins = np.linspace(-4.5, 4.5, 60)
    a.hist(safe, bins=bins, color=GREEN, alpha=0.5, label="safe students")
    a.hist(risk, bins=bins, color=PEN, alpha=0.5, label="at-risk students")
    for t, col, lab in [(0.0, INK, "threshold 0.5"), (-0.9, PURPLE, "lower threshold")]:
        a.axvline(t, color=col, lw=2.5, ls="-" if t == 0 else "--")
        a.text(t + 0.08 if t == 0 else t - 2.5, 262, lab, color=col, fontsize=11, fontweight="bold")
    a.set_xlabel("model score (log-odds of 'at risk')")
    a.set_ylabel("students")
    a.legend(fontsize=10.5, loc="upper left")
    a.set_ylim(0, 280)
    a.grid(alpha=0.3)
    for t, y0, col in [(0.0, 150, INK), (-0.9, 300, PURPLE)]:
        rec = np.mean(risk >= t)
        prec = np.sum(risk >= t) / (np.sum(risk >= t) + np.sum(safe >= t))
        ax.text(760, y0, "threshold 0.5" if t == 0 else "lower threshold", fontsize=13, color=col, fontweight="bold")
        ax.text(760, y0 + 30, f"recall {rec:.2f}   precision {prec:.2f}", fontsize=13, family="monospace", color=col)
    cell(ax, 750, 380, 340, 110, "", BLUE, BLUE_F)
    ax.text(770, 415, "Lower the line: catch more at-risk", fontsize=12.5, color=INK)
    ax.text(770, 442, "students, but flag more safe ones.", fontsize=12.5, color=INK)
    ax.text(770, 469, "No line removes both mistakes.", fontsize=12.5, color=BLUE, fontweight="bold")
    formula(fig, ax, 600, [("best threshold on P(at risk) = ", INK), ("cost of a false alarm", ORANGE), (" / (", INK),
                           ("false alarm", ORANGE), (" + ", INK), ("miss", PEN), (")", INK)], size=13.5)
    scribble(ax, 780, 548, "the threshold is a business decision", size=14, rotation=-2)
    save(fig, "threshold_card.png")


def metrics_timeline():
    H = 720
    fig, ax = card(H, "From radar screens to library catalogues to code benchmarks",
                   "Where the metrics of this chapter were born")
    events = [
        (1941, "Pearl\nHarbor", "radar", "A radar blip of\nincoming planes is\ndismissed as\nfriendly bombers", ORANGE, ORANGE_F),
        (1954, "Peterson,\nBirdsall, Fox", "signal detection", "The 'receiver\noperating\ncharacteristic'\ncurve", BLUE, BLUE_F),
        (1955, "Kent and\ncolleagues", "information\nscientists", "Measure search\nby 'relevance' and\nby what fraction\nis found", GREEN, GREEN_F),
        (1979, "C. J. van\nRijsbergen", "information\nretrieval", "Combines precision\nand recall into one\nmeasure: the\nF-score", PEN, "#fde8ec"),
        (1982, "Hanley and\nMcNeil", "radiologists", "The area under the\nROC curve, read as\na probability", PURPLE, PURPLE_F),
        (2021, "pass@k", "code models", "Was any of k\ngenerated programs\ncorrect? An\nunbiased estimate", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic",
                linespacing=1.1)
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Every field that had to make yes-or-no calls under uncertainty reinvented the same four boxes, and",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "each named them differently: hits and false alarms, sensitivity and specificity, precision and recall.",
            fontsize=12.5, color=INK)
    scribble(ax, 430, 670, "hits, misses and false alarms", size=16, rotation=-1)
    save(fig, "metrics_timeline.png")

def tree_rule_card():
    H = 660
    fig, ax = card(H, "A tree asks one question at a time",
                   "Mrs. Root's rule as a tree (left) and as boxes on the CGPA-internships map (right)")
    # the tree, drawn by hand
    nodes = {"root": (180, 110, "CGPA > 8 ?"), "intern": (90, 230, "internships >= 2 ?"),
             "cg65": (190, 350, "CGPA > 6.5 ?")}
    for key, (x, y, t) in nodes.items():
        cell(ax, x, y, 200, 56, t, BLUE, BLUE_F, size=13.5)
    leaves = [(380, 230, "safe", GREEN, GREEN_F), (20, 350, "not safe", PEN, "#fde8ec"),
              (110, 470, "not safe", PEN, "#fde8ec"), (300, 470, "safe", GREEN, GREEN_F)]
    for x, y, t, e, f in leaves:
        cell(ax, x, y, 120, 50, t, e, f, size=13.5)
    edges = [((330, 166), (440, 230), "yes"), ((230, 166), (190, 230), "no"),
             ((150, 286), (80, 350), "no"), ((230, 286), (290, 350), "yes"),
             ((240, 406), (170, 470), "no"), ((330, 406), (360, 470), "yes")]
    for (x0, y0), (x1, y1), lab in edges:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6))
        ax.text((x0 + x1) / 2 + 6, (y0 + y1) / 2, lab, fontsize=11.5, color=QUIET, fontweight="bold")
    # the map
    rng = np.random.default_rng(7)
    cg = rng.uniform(5, 10, 260)
    it = rng.integers(0, 4, 260) + rng.uniform(-0.2, 0.2, 260)
    safe = (cg > 8) | ((cg > 6.5) & (np.round(it) >= 2))
    a = inset(fig, H, 600, 110, 450, 420)
    a.add_patch(plt.Rectangle((8, -0.5), 2, 4, color=GREEN, alpha=0.12))
    a.add_patch(plt.Rectangle((6.5, 1.5), 1.5, 2, color=GREEN, alpha=0.12))
    a.scatter(cg[safe], it[safe], s=16, color=GREEN, label="safe")
    a.scatter(cg[~safe], it[~safe], s=16, color=PEN, label="not safe")
    a.plot([5, 10], [3.6, -0.9], color=ORANGE, lw=2.4, ls="--", label="one straight line")
    a.set_xlim(5, 10)
    a.set_ylim(-1.2, 3.5)
    a.set_xlabel("CGPA")
    a.set_ylabel("internships")
    a.legend(fontsize=10, loc="lower center", ncol=3)
    a.grid(alpha=0.3)
    formula(fig, ax, 630, [("safe = ", INK), ("(CGPA > 8)", GREEN), (" OR ", PURPLE), ("(CGPA > 6.5", BLUE),
                           (" AND ", PURPLE), ("internships >= 2)", BLUE)], label="Written as a rule:", size=14)
    scribble(ax, 40, 560, "boxes, not one line", size=15, rotation=-3)
    save(fig, "tree_rule_card.png")


def impurity_card():
    H = 640
    fig, ax = card(H, "How mixed is a group? Three answers",
                   "Impurity of a two-class group against the share p of one class. All are 0 when pure, largest at 50:50")
    a = inset(fig, H, 60, 100, 560, 400)
    pp = np.linspace(0, 1, 401)
    ent = -(np.where(pp > 0, pp * np.log2(np.clip(pp, 1e-12, 1)), 0)
            + np.where(pp < 1, (1 - pp) * np.log2(np.clip(1 - pp, 1e-12, 1)), 0))
    a.plot(pp, ent, color=PURPLE, lw=2.8, label="entropy (bits)")
    a.plot(pp, 2 * pp * (1 - pp), color=BLUE, lw=2.8, label="Gini = 1 - p^2 - (1-p)^2")
    a.plot(pp, np.minimum(pp, 1 - pp), color=ORANGE, lw=2.4, ls="--", label="error = min(p, 1-p)")
    p0 = 8 / 13
    a.scatter([p0], [2 * p0 * (1 - p0)], s=60, color=BLUE, zorder=3)
    a.annotate("hostel root, 8 of 13:\nGini 0.473", (p0, 0.473), (0.7, 0.6), fontsize=11, color=BLUE,
               arrowprops=dict(arrowstyle="->", color=BLUE))
    a.set_xlabel("p, share of one class in the group")
    a.set_ylabel("impurity")
    a.legend(fontsize=10.5, loc="upper left")
    a.grid(alpha=0.3)
    cell(ax, 660, 120, 400, 110, "", BLUE, BLUE_F)
    ax.text(680, 152, "Gini: pick two students at random.", fontsize=12.5, color=INK)
    ax.text(680, 180, "How often do their labels differ?", fontsize=12.5, color=INK)
    ax.text(680, 208, "(Corrado Gini, 1912)", fontsize=12, color=BLUE, fontweight="bold")
    cell(ax, 660, 250, 400, 110, "", PURPLE, PURPLE_F)
    ax.text(680, 282, "Entropy: how many yes-or-no", fontsize=12.5, color=INK)
    ax.text(680, 310, "questions to learn the label?", fontsize=12.5, color=INK)
    ax.text(680, 338, "(Shannon, 1948; Chapter I.6)", fontsize=12, color=PURPLE, fontweight="bold")
    cell(ax, 660, 380, 400, 110, "", ORANGE, ORANGE_F)
    ax.text(680, 412, "Error: too flat to choose between", fontsize=12.5, color=INK)
    ax.text(680, 440, "splits, so it is used for pruning,", fontsize=12.5, color=INK)
    ax.text(680, 468, "not for growing.", fontsize=12.5, color=ORANGE, fontweight="bold")
    formula(fig, ax, 610, [("Gini = 1 - ", BLUE), ("sum p_k^2", BLUE), ("      entropy = - ", PURPLE),
                           ("sum p_k log2 p_k", PURPLE)], size=14)
    scribble(ax, 640, 535, "a split is good if the children are purer", size=14, rotation=-2)
    save(fig, "impurity_card.png")


def trees_timeline():
    H = 720
    fig, ax = card(H, "From a survey office to every spreadsheet of tables",
                   "Where decision trees came from")
    events = [
        (1912, "Corrado\nGini", "statistics", "A measure of how\nmixed a set of\ncategories is", ORANGE, ORANGE_F),
        (1963, "Morgan and\nSonquist", "survey research", "AID: split survey\ndata again and\nagain, the first\nregression tree", BLUE, BLUE_F),
        (1984, "Breiman, Friedman,\nOlshen, Stone", "statistics", "CART: binary\nsplits, Gini, and\npruning by cost-\ncomplexity", GREEN, GREEN_F),
        (1986, "J. R.\nQuinlan", "machine learning", "ID3: entropy and\ninformation gain;\nC4.5 followed\nin 1993", PEN, "#fde8ec"),
        (2001, "Leo\nBreiman", "statistics", "Random forests:\nmany trees vote\n(Chapter II.8)", PURPLE, PURPLE_F),
        (2022, "Grinsztajn,\nOyallon, Varoquaux", "benchmarks", "Tree ensembles still\nbeat deep nets on\nmedium-sized\ntables", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Statisticians and computer scientists invented trees separately, with different impurity measures,",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "and met in the middle: scikit-learn's trees are CART, but accept Quinlan's entropy as an option.",
            fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "sixty years old, still winning on tables", size=15, rotation=-2)
    save(fig, "trees_timeline.png")

def forest_vote_card():
    H = 640
    fig, ax = card(H, "Many shaky trees, one steady vote",
                   "Each tree sees a different bootstrap sample of students; together they vote")
    cell(ax, 40, 110, 200, 300, "", BLUE, BLUE_F)
    ax.text(140, 135, "training students", ha="center", fontsize=12.5, fontweight="bold", color=BLUE)
    names = ["A", "B", "C", "D", "E", "F"]
    for i, n in enumerate(names):
        ax.text(70 + (i % 3) * 55, 190 + (i // 3) * 70, n, fontsize=20, fontweight="bold", color=INK)
    bags = [("A A C D F F", "tree 1", "placed", GREEN, GREEN_F),
            ("B C C D E E", "tree 2", "not placed", PEN, "#fde8ec"),
            ("A B D D E F", "tree 3", "placed", GREEN, GREEN_F)]
    for k, (bag, t, vote, col, fill) in enumerate(bags):
        y = 110 + k * 105
        ax.annotate("", xy=(330, y + 40), xytext=(245, 260), arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.4))
        cell(ax, 330, y, 230, 80, "", PURPLE, PURPLE_F)
        ax.text(445, y + 25, "bootstrap: " + bag, ha="center", fontsize=11.5, color=INK, family="monospace")
        ax.text(445, y + 55, t, ha="center", fontsize=13, fontweight="bold", color=PURPLE)
        ax.annotate("", xy=(640, y + 40), xytext=(565, y + 40), arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.4))
        cell(ax, 640, y + 10, 150, 60, vote, col, fill, size=13)
        ax.annotate("", xy=(880, 260), xytext=(795, y + 40), arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.4))
    cell(ax, 880, 215, 180, 90, "vote 2 : 1\nplaced", GREEN, GREEN_F, size=15)
    ax.text(40, 460, "Bootstrap: draw n students with replacement, so some repeat and about 37% are left out.", fontsize=12.5, color=INK)
    ax.text(40, 488, "Random forest adds one more twist: each split may look at only a random few features.", fontsize=12.5, color=INK)
    formula(fig, ax, 610, [("Var(average) = ", INK), ("rho sigma^2", ORANGE), (" + ", INK),
                           ("(1 - rho) sigma^2 / B", GREEN), ("     less alike trees, smaller rho", QUIET)], size=14)
    scribble(ax, 700, 410, "wisdom of a crowd of trees", size=15, rotation=-3)
    save(fig, "forest_vote_card.png")


def boosting_card():
    H = 640
    fig, ax = card(H, "Boosting: each new tree fixes what is still wrong",
                   "Three students' packages, a flat start, and small steps towards the residuals")
    a = inset(fig, H, 60, 100, 600, 400)
    yv = np.array([4.0, 5.0, 9.0])
    xs = np.array([1, 2, 3])
    preds = [np.full(3, 6.0)]
    F = preds[0].copy()
    for _ in range(3):
        r = yv - F
        step = np.where(xs < 3, r[:2].mean(), r[2])
        F = F + 0.5 * step
        preds.append(F.copy())
    a.scatter(xs, yv, s=120, color=INK, zorder=4, label="actual package")
    for k, (pr, col) in enumerate(zip(preds, [QUIET, ORANGE, PURPLE, GREEN])):
        a.plot(xs, pr, "o--", color=col, lw=2, ms=7, label=f"after {k} tree{'s' if k != 1 else ''}")
    a.set_xticks(xs)
    a.set_xticklabels(["student 1", "student 2", "student 3"])
    a.set_ylabel("package (lakh)")
    a.set_ylim(3, 10)
    a.legend(fontsize=10, loc="upper left")
    a.grid(alpha=0.3)
    cell(ax, 700, 130, 360, 330, "", BLUE, BLUE_F)
    lines = ["1. start with the average: 6", "2. residuals: -2, -1, +3", "3. fit a small tree to the",
             "    residuals: -1.5, -1.5, +3", "4. take half a step:", "    5.25, 5.25, 7.5",
             "5. repeat on the new residuals"]
    for i, t in enumerate(lines):
        ax.text(720, 170 + i * 40, t, fontsize=12.5, color=INK, family="monospace")
    formula(fig, ax, 610, [("F_m(x) = F_(m-1)(x) + ", INK), ("eta", ORANGE), (" * ", INK),
                           ("tree_m(x)", GREEN), ("    tree_m fits the residuals", QUIET)], size=14)
    scribble(ax, 720, 520, "small steps, never one big leap", size=15, rotation=-2)
    save(fig, "boosting_card.png")


def ensembles_timeline():
    H = 720
    fig, ax = card(H, "From a county fair to every leaderboard of tables", "Where ensembles came from")
    events = [
        (1907, "Francis\nGalton", "statistics", "787 guesses of an\nox's weight; the\nmiddle one is off\nby under 1%", ORANGE, ORANGE_F),
        (1990, "Robert\nSchapire", "learning theory", "Weak learners can\nbe combined into\na strong one", BLUE, BLUE_F),
        (1996, "Leo\nBreiman", "statistics", "Bagging: train on\nbootstrap samples,\nthen average", GREEN, GREEN_F),
        (1997, "Freund and\nSchapire", "learning theory", "AdaBoost: reweight\nthe mistakes;\nGodel Prize 2003", PEN, "#fde8ec"),
        (2001, "Breiman;\nFriedman", "statistics", "Random forests;\ngradient boosting\nmachines", PURPLE, PURPLE_F),
        (2016, "Chen and\nGuestrin", "systems", "XGBoost: fast,\nregularised\nboosting at scale", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 262, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 322, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 445, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Two families grew from one idea: average many independent models to cancel their noise (bagging),",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "or add many small models one after another, each fixing the last one's errors (boosting).",
            fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "a crowd beats an expert, if it disagrees", size=15, rotation=-2)
    save(fig, "ensembles_timeline.png")


def xgboost_card():
    H = 660
    fig, ax = card(H, "XGBoost scores a split with two sums per side",
                   "Four students, start at p = 0.5, lambda = 1: g = p - y and h = p(1 - p)")
    cell(ax, 40, 105, 420, 300, "", BLUE, BLUE_F)
    ax.text(250, 132, "the students", ha="center", fontsize=13, fontweight="bold", color=BLUE)
    rows = [("CGPA", "placed", "g", "h"), ("6", "0", "+0.5", "0.25"), ("7", "0", "+0.5", "0.25"),
            ("8", "1", "-0.5", "0.25"), ("9", "1", "-0.5", "0.25")]
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            ax.text(90 + j * 100, 175 + i * 45, t, ha="center", fontsize=13, family="monospace",
                    fontweight="bold" if i == 0 else "normal", color=INK)
    splits = [("CGPA < 6.5", "G 0.5 | H 0.25", "G -0.5 | H 0.75", "gain 0.171", QUIET, "#f3f4f6"),
              ("CGPA < 7.5", "G 1.0 | H 0.5", "G -1.0 | H 0.5", "gain 0.667", GREEN, GREEN_F),
              ("CGPA < 8.5", "G 0.5 | H 0.75", "G -0.5 | H 0.25", "gain 0.171", QUIET, "#f3f4f6")]
    for k, (q, left, right, gain, col, fill) in enumerate(splits):
        y = 105 + k * 100
        cell(ax, 500, y, 560, 85, "", col, fill)
        ax.text(520, y + 30, q, fontsize=13, fontweight="bold", color=INK)
        ax.text(680, y + 30, "left  " + left, fontsize=11.5, color=INK, family="monospace")
        ax.text(680, y + 62, "right " + right, fontsize=11.5, color=INK, family="monospace")
        ax.text(520, y + 62, gain, fontsize=12.5, fontweight="bold", color=col)
    ax.text(40, 450, "Best split: CGPA < 7.5. Leaf weights -G/(H + lambda) = -1/1.5 = -0.667 and +0.667;", fontsize=12.5, color=INK)
    ax.text(40, 478, "times the learning rate 0.3: -0.2 and +0.2, so p becomes 0.450 and 0.550.", fontsize=12.5, color=INK)
    ax.text(40, 506, "Each child has H = 0.5. With the default min_child_weight = 1, XGBoost would refuse this split.", fontsize=12.5, color=PEN)
    formula(fig, ax, 625, [("gain = 1/2 [ ", INK), ("GL^2/(HL+lambda)", ORANGE), (" + ", INK), ("GR^2/(HR+lambda)", GREEN),
                           (" - G^2/(H+lambda) ] - gamma", INK)], size=14)
    scribble(ax, 760, 420, "sums of g and h, nothing more", size=15, rotation=-2)
    save(fig, "xgboost_card.png")


def svm_margin_card():
    H = 660
    fig, ax = card(H, "Many lines separate them; one leaves the widest street",
                   "Two groups of students, three perfect lines, and the maximum-margin one")
    neg = np.array([[1.0, 2.0], [2.0, 1.0], [0.8, 0.6], [1.5, 0.3], [0.3, 1.4], [1.6, 1.0]])
    pos = np.array([[3.0, 4.0], [4.0, 3.0], [4.4, 4.2], [3.6, 4.8], [4.9, 3.3], [3.6, 3.6]])
    xs = np.linspace(-0.5, 5.5, 50)
    for k, (title, lines, street) in enumerate([("any line that separates", [(-0.5, 3.5), (-2.0, 6.5), (-1.0, 4.2)], False),
                                                ("the widest street", [], True)]):
        a = inset(fig, H, 60 + k * 520, 110, 440, 380)
        a.scatter(neg[:, 0], neg[:, 1], s=70, color=ORANGE, label="not placed", zorder=3)
        a.scatter(pos[:, 0], pos[:, 1], s=70, color=GREEN, marker="s", label="placed", zorder=3)
        for m, c in lines:
            a.plot(xs, m * xs + c, "--", color=QUIET, lw=1.6)
        if street:
            a.fill_between(xs, 3 - xs, 7 - xs, color=BLUE_F, alpha=0.9, zorder=1)
            a.plot(xs, 5 - xs, color=BLUE, lw=2.4)
            a.plot(xs, 3 - xs, ":", color=BLUE, lw=1.6)
            a.plot(xs, 7 - xs, ":", color=BLUE, lw=1.6)
            for px, py in [(1, 2), (2, 1), (3, 4), (4, 3)]:
                a.scatter([px], [py], s=260, facecolors="none", edgecolors=INK, lw=1.8, zorder=4)
        a.set_xlim(-0.2, 5.4)
        a.set_ylim(-0.2, 5.4)
        a.set_title(title, fontsize=13, color=INK)
        a.legend(fontsize=9.5, loc="upper left")
        a.grid(alpha=0.25)
    ax.text(40, 530, "Circled students touch the street: the support vectors. Move any other student and the line does not change.",
            fontsize=12.5, color=INK)
    formula(fig, ax, 625, [("margin = ", INK), ("2 / ||w||", GREEN), ("     minimise ", QUIET), ("||w||^2 / 2", ORANGE),
                           ("  so that every  ", QUIET), ("y (w . x + b) >= 1", BLUE)], size=14)
    scribble(ax, 640, 575, "the safest line is the farthest from both", size=15, rotation=-2)
    save(fig, "svm_margin_card.png")


def kernel_card():
    H = 660
    fig, ax = card(H, "No straight line? Lift the data, then cut",
                   "A ring of placed students around a core of not placed ones")
    rng = np.random.default_rng(0)
    r = np.r_[rng.uniform(0, 1, 40), rng.uniform(1.6, 2.4, 40)]
    t = rng.uniform(0, 2 * np.pi, 80)
    P = np.c_[r * np.cos(t), r * np.sin(t)]
    lab = np.r_[np.zeros(40), np.ones(40)]
    a = inset(fig, H, 60, 110, 420, 350)
    a.scatter(P[lab == 0, 0], P[lab == 0, 1], s=40, color=ORANGE, label="inside: not placed")
    a.scatter(P[lab == 1, 0], P[lab == 1, 1], s=40, color=GREEN, marker="s", label="ring: placed")
    a.set_title("in (x1, x2): no line works", fontsize=13, color=INK)
    a.set_aspect("equal")
    a.legend(fontsize=9, loc="upper right")
    a.grid(alpha=0.25)
    b = inset(fig, H, 600, 110, 440, 350)
    z = (P ** 2).sum(1)
    b.scatter(P[lab == 0, 0], z[lab == 0], s=40, color=ORANGE)
    b.scatter(P[lab == 1, 0], z[lab == 1], s=40, color=GREEN, marker="s")
    b.axhline(1.8, color=BLUE, lw=2.4)
    b.set_xlabel("x1")
    b.set_ylabel("new feature x1^2 + x2^2")
    b.set_title("add x1^2 + x2^2: one flat cut works", fontsize=13, color=INK)
    b.grid(alpha=0.25)
    ax.annotate("", xy=(555, 300), xytext=(495, 300), arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=2))
    ax.text(40, 540, "A kernel does this lift without ever building the new features: it only needs dot products in the lifted space.",
            fontsize=12.5, color=INK)
    formula(fig, ax, 625, [("k(x, z) = ", INK), ("(x . z)^2", ORANGE), (" = ", INK), ("phi(x) . phi(z)", GREEN),
                           ("     RBF: k = exp(-gamma ||x - z||^2)", BLUE)], size=14)
    scribble(ax, 700, 575, "curved in 2-D, straight when lifted", size=15, rotation=-2)
    save(fig, "kernel_card.png")


def svm_timeline():
    H = 720
    fig, ax = card(H, "From a Moscow institute to Bell Labs", "Where support vector machines came from")
    events = [
        (1963, "Vapnik and\nLerner", "Moscow", "The generalized\nportrait: the line\nwith the widest gap", ORANGE, ORANGE_F),
        (1964, "Aizerman,\nBraverman,\nRozonoer", "Moscow", "Potential functions:\nthe first kernel\ntrick", BLUE, BLUE_F),
        (1992, "Boser, Guyon\nand Vapnik", "Bell Labs", "Widest gap plus\nkernels: the SVM", GREEN, GREEN_F),
        (1995, "Cortes and\nVapnik", "Bell Labs", "Soft margin: allow\nmistakes, priced\nby C", PEN, "#fde8ec"),
        (1998, "John\nPlatt", "Microsoft", "SMO: solve the dual\ntwo numbers at\na time", PURPLE, PURPLE_F),
        (2002, "DeCoste and\nScholkopf", "JPL, MPI", "0.56% error on\nhandwritten digits\n(MNIST)", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "The widest-gap idea waited almost thirty years for its partner, the kernel, which came from a rival",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "group at the same Moscow institute. Joined at Bell Labs, they led machine learning until deep networks took over.",
            fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "two old ideas, one office", size=15, rotation=-2)
    save(fig, "svm_timeline.png")


def kmeans_card():
    H = 660
    fig, ax = card(H, "k-means: assign, move, repeat",
                   "Five students' CGPA, k = 2, a deliberately poor start at 5 and 6")
    pts = [5, 6, 7, 9, 10]
    rounds = [([5, 6], [0, 1, 1, 1, 1]), ([5, 8], [0, 0, 1, 1, 1]), ([5.5, 8.667], [0, 0, 0, 1, 1]), ([6, 9.5], [0, 0, 0, 1, 1])]
    cols = [ORANGE, GREEN]
    for r, (cent, lab) in enumerate(rounds):
        yy = 150 + r * 95
        ax.plot([120, 1000], [yy, yy], color=RULE, lw=2)
        ax.text(40, yy + 5, f"round {r}" if r else "start", fontsize=12.5, color=INK, va="center", fontweight="bold")
        for x, g in zip(pts, lab):
            px = 120 + (x - 4.5) * 140
            ax.scatter([px], [yy], s=170, color=cols[g], zorder=3)
            if r == 0:
                ax.text(px, yy - 32, str(x), ha="center", fontsize=12, color=INK)
        for c, col in zip(cent, cols):
            px = 120 + (c - 4.5) * 140
            ax.scatter([px], [yy], s=420, marker="x", color=col, lw=3.5, zorder=4)
            ax.text(px, yy + 34, f"{c:g}", ha="center", fontsize=11, color=col, fontweight="bold")
    ax.text(40, 545, "1. pick k centres   2. give each student the nearest centre   3. move each centre to its students' mean   4. repeat",
            fontsize=12.3, color=INK)
    ax.text(40, 572, "Nobody changes group in the last round, so it stops: groups {5, 6, 7} and {9, 10}, total squared distance 2.5.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 640, [("WCSS = ", INK), ("sum over clusters", ORANGE), (" of ", INK), ("sum ||x - centre||^2", GREEN),
                           ("     each step can only lower it", QUIET)], size=14)
    scribble(ax, 820, 70, "x = centre, dot = student", size=14, rotation=-2)
    save(fig, "kmeans_card.png")


def linkage_card():
    H = 640
    fig, ax = card(H, "Hierarchical clustering: merge the closest, draw the family tree",
                   "Five points on a line, 1, 2, 5, 7, 12: single and complete linkage merge in the same order at different heights")
    from scipy.cluster.hierarchy import dendrogram, linkage
    pts = np.array([[1.0], [2.0], [5.0], [7.0], [12.0]])
    for k, (meth, col, note) in enumerate([("single", BLUE, "distance between the closest pair"),
                                           ("complete", PEN, "distance between the farthest pair")]):
        a = inset(fig, H, 60 + k * 520, 110, 440, 330)
        dendrogram(linkage(pts, meth), labels=["1", "2", "5", "7", "12"], ax=a, color_threshold=0,
                   above_threshold_color=col, link_color_func=lambda _k: col)
        a.set_title(f"{meth} linkage: {note}", fontsize=12, color=INK)
        a.set_ylabel("merge height")
        a.grid(alpha=0.25, axis="y")
    ax.text(40, 500, "Single: {1,2} at 1, {5,7} at 2, both groups at 3, then 12 at 5.   Complete: 1, 2, then 6, then 11.",
            fontsize=12.3, color=INK)
    ax.text(40, 527, "Cut the tree at any height to get clusters. Ward linkage merges the pair that raises WCSS the least.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 620, [("single: ", INK), ("min d(a, b)", BLUE), ("    complete: ", INK), ("max d(a, b)", PEN),
                           ("    average: ", INK), ("mean d(a, b)", GREEN)], size=14)
    scribble(ax, 720, 565, "no k needed in advance", size=15, rotation=-2)
    save(fig, "linkage_card.png")


def dbscan_card():
    H = 640
    fig, ax = card(H, "DBSCAN: crowds are clusters, loners are noise",
                   "eps = 1.5, min_samples = 3 (counting the point itself)")
    pts = [1, 2, 3, 8, 9, 10, 20]
    kind = ["border", "core", "border", "border", "core", "border", "noise"]
    colmap = {"core": GREEN, "border": BLUE, "noise": PEN}
    ax.plot([80, 1040], [250, 250], color=RULE, lw=2)
    for x, k in zip(pts, kind):
        px = 80 + (x - 0.5) * 48
        if k == "core":
            ax.add_patch(plt.Circle((px, 250), 1.5 * 48, color=GREEN_F, alpha=0.6, zorder=1))
        ax.scatter([px], [250], s=260, color=colmap[k], zorder=3)
        ax.text(px, 205, str(x), ha="center", fontsize=13, color=INK)
        ax.text(px, 305, k, ha="center", fontsize=11, color=colmap[k], fontweight="bold")
    rows = ["core: at least 3 points (itself included) within eps.   2 has {1, 2, 3}; 9 has {8, 9, 10}.",
            "border: not core, but within eps of a core point.   1, 3, 8, 10.",
            "noise: neither.   20 is alone, so DBSCAN refuses to put it in any cluster.",
            "clusters grow from core points through their neighbours: {1, 2, 3} and {8, 9, 10}. No k was chosen."]
    for i, t in enumerate(rows):
        ax.text(40, 390 + i * 32, t, fontsize=12.3, color=INK)
    formula(fig, ax, 620, [("core point: ", INK), ("|{ j : d(x, x_j) <= eps }|", GREEN), (" >= min_samples", BLUE)], size=14)
    scribble(ax, 760, 140, "any shape, plus an outlier list", size=15, rotation=-2)
    save(fig, "dbscan_card.png")


def pca_card():
    H = 660
    fig, ax = card(H, "PCA: turn the axes to follow the spread",
                   "Four students, two centred scores: one new axis keeps 90% of the variance")
    P = np.array([[-2.0, -1.0], [-1.0, -2.0], [1.0, 2.0], [2.0, 1.0]])
    a = inset(fig, H, 60, 110, 420, 380)
    a.scatter(P[:, 0], P[:, 1], s=90, color=INK, zorder=3)
    t = np.linspace(-3, 3, 10)
    a.plot(t, t, color=GREEN, lw=2.6, label="PC1: direction (1, 1)/root 2")
    a.plot(t, -t, color=ORANGE, lw=2, ls="--", label="PC2: direction (1, -1)/root 2")
    for x, yv in P:
        m = (x + yv) / 2
        a.plot([x, m], [yv, m], color=QUIET, lw=1.2, ls=":")
    a.set_xlim(-3, 3)
    a.set_ylim(-3, 3)
    a.set_aspect("equal")
    a.axhline(0, color=RULE, lw=1)
    a.axvline(0, color=RULE, lw=1)
    a.legend(fontsize=9.5, loc="upper left")
    a.set_title("dotted: each student's shadow on PC1", fontsize=12, color=INK)
    lines = ["1. centre each feature (mean 0)", "2. covariance matrix:  [[2.5, 2], [2, 2.5]]",
             "3. its eigenvectors are the new axes", "    eigenvalues 4.5 and 0.5", "4. share of variance: 4.5 / 5 = 90%",
             "5. keep PC1: one number per student,", "    -2.12, -2.12, 2.12, 2.12"]
    cell(ax, 540, 120, 500, 340, "", BLUE, BLUE_F)
    for i, tx in enumerate(lines):
        ax.text(560, 160 + i * 42, tx, fontsize=12.5, color=INK, family="monospace")
    formula(fig, ax, 630, [("Sigma w = ", INK), ("lambda", ORANGE), (" w", INK), ("     variance along w = ", QUIET),
                           ("lambda", ORANGE), ("     keep the largest", QUIET)], size=14)
    scribble(ax, 600, 520, "same data, better axes", size=15, rotation=-2)
    save(fig, "pca_card.png")


def unsupervised_timeline():
    H = 720
    fig, ax = card(H, "From planes of closest fit to clusters of everything", "Where unsupervised learning came from")
    events = [
        (1901, "Karl\nPearson", "statistics", "Lines and planes\nof closest fit:\nthe idea of PCA", ORANGE, ORANGE_F),
        (1933, "Harold\nHotelling", "statistics", "Names principal\ncomponents;\neigenvectors", BLUE, BLUE_F),
        (1957, "Stuart\nLloyd", "Bell Labs", "k-means for\nsignal coding\n(published 1982)", GREEN, GREEN_F),
        (1963, "Joe H.\nWard", "statistics", "Hierarchical\nclustering by\nleast increase", PEN, "#fde8ec"),
        (1996, "Ester, Kriegel,\nSander, Xu", "databases", "DBSCAN: clusters\nof any shape,\nplus noise", PURPLE, PURPLE_F),
        (2007, "Arthur and\nVassilvitskii", "algorithms", "k-means++: smart\nstarts, proven\nguarantee", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "None of these needed a single label. They ask what the data looks like on its own: which points",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "belong together, and which few directions carry most of the variation.",
            fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "structure first, labels later", size=15, rotation=-2)
    save(fig, "unsupervised_timeline.png")


def missing_types_card():
    H = 640
    fig, ax = card(H, "Why is it missing? Three answers, three different problems",
                   "The partner college's file: each column lost values for a different reason")
    panels = [("MCAR", "missing completely at random", "communication", BLUE, BLUE_F,
               ["absent on test day,", "by pure chance", "", "gaps look like", "everyone else"],
               "safe to ignore the reason"),
              ("MAR", "missing at random (given what we see)", "aptitude", ORANGE, ORANGE_F,
               ["CGPA below 6.8:", "48% missing", "CGPA 6.8 or above:", "5% missing", ""],
               "use the other columns"),
              ("MNAR", "missing not at random", "internships", PEN, "#fde8ec",
               ["0 internships:", "35% left it blank", "1 or more:", "4% left it blank", ""],
               "the gap itself is a clue")]
    for i, (short, long, col, c, f, lines, fix) in enumerate(panels):
        x = 40 + i * 345
        cell(ax, x, 110, 320, 380, "", c, f)
        ax.text(x + 160, 145, short, ha="center", fontsize=22, fontweight="bold", color=c)
        ax.text(x + 160, 180, long, ha="center", fontsize=11, color=INK, style="italic")
        ax.text(x + 160, 222, "column: " + col, ha="center", fontsize=12.5, color=INK, family="monospace")
        for j, t in enumerate(lines):
            ax.text(x + 160, 270 + j * 30, t, ha="center", fontsize=12.5, color=INK)
        ax.text(x + 160, 460, fix, ha="center", fontsize=12.5, color=c, fontweight="bold")
    ax.text(40, 530, "Only MCAR is harmless. MAR can be repaired from other columns. MNAR cannot be detected from the data",
            fontsize=12.3, color=INK)
    ax.text(40, 556, "alone: it needs knowledge of how the data was collected.", fontsize=12.3, color=INK)
    formula(fig, ax, 625, [("MCAR: ", BLUE), ("P(miss) constant   ", QUIET), ("MAR: ", ORANGE),
                           ("P(miss) depends on seen columns   ", QUIET), ("MNAR: ", PEN), ("on the value", QUIET)], size=14)
    save(fig, "missing_types_card.png")


def imputers_card():
    H = 660
    fig, ax = card(H, "Seven ways to fill one gap",
                   "Five students; B and E have no aptitude score. Their true scores were 42 and 50")
    rows = [("student", "CGPA", "aptitude"), ("A", "8.0", "70"), ("B", "6.0", "?"), ("C", "7.0", "55"),
            ("D", "9.0", "80"), ("E", "6.5", "?")]
    cell(ax, 40, 110, 300, 300, "", BLUE, BLUE_F)
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            ax.text(90 + j * 95, 145 + i * 48, t, ha="center", fontsize=13, family="monospace",
                    fontweight="bold" if i == 0 else "normal", color=PEN if t == "?" else INK)
    methods = [("mean", "68.3 and 68.3", "keeps the mean, shrinks the spread"),
               ("median", "70 and 70", "robust to outliers"),
               ("random sample", "e.g. 80 and 55", "keeps the spread, adds noise"),
               ("end of distribution", "mean + 3 sd", "marks gaps as extreme"),
               ("arbitrary value", "-1 and -1", "a flag trees can split on"),
               ("k-nearest (k = 2, by CGPA)", "62.5 and 62.5", "borrows from similar students"),
               ("iterative (regress on CGPA)", "43.3 and 49.6", "closest to the truth here")]
    for i, (m, v, note) in enumerate(methods):
        y = 120 + i * 52
        col = GREEN if i == 6 else INK
        ax.text(380, y + 14, m, fontsize=12.5, fontweight="bold", color=col)
        ax.text(680, y + 14, v, fontsize=12.5, color=col, family="monospace")
        ax.text(380, y + 36, note, fontsize=11, color=QUIET)
    ax.text(40, 520, "B and E have low CGPA, and low-CGPA students skipped the first test (MAR). Mean and median fill them",
            fontsize=12.3, color=INK)
    ax.text(40, 546, "with the typical high-CGPA score; a method that uses CGPA gets much closer.", fontsize=12.3, color=INK)
    formula(fig, ax, 630, [("add a flag: ", INK), ("aptitude_missing = 1", ORANGE),
                           ("   so the model can still see where the gaps were", QUIET)], size=14)
    scribble(ax, 760, 470, "fill, but remember", size=15, rotation=-2)
    save(fig, "imputers_card.png")


def missing_timeline():
    H = 720
    fig, ax = card(H, "From survey gaps to learned imputers", "How the treatment of missing data grew up")
    events = [
        (1976, "Donald\nRubin", "statistics", "Names MCAR, MAR\nand MNAR", ORANGE, ORANGE_F),
        (1977, "Dempster, Laird\nand Rubin", "statistics", "The EM algorithm:\nestimate as if\nthe gaps were filled", BLUE, BLUE_F),
        (1987, "Donald\nRubin", "surveys", "Multiple imputation:\nfill several times,\ncombine", GREEN, GREEN_F),
        (1999, "van Buuren and\nOudshoorn", "medicine", "MICE: chained\nequations, one\ncolumn at a time", PEN, "#fde8ec"),
        (2001, "Troyanskaya\net al.", "biology", "KNNimpute for\ngene expression\narrays", PURPLE, PURPLE_F),
        (2012, "Stekhoven and\nBuhlmann", "statistics", "missForest:\nrandom forests\nfill the gaps", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "The big shift was from asking \"what number goes in the gap?\" to asking \"why is it a gap?\".",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "The answer to the second question decides which answers to the first are safe.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "a gap is data too", size=15, rotation=-2)
    save(fig, "missing_timeline.png")


def encodings_card():
    H = 700
    fig, ax = card(H, "One column of words, seven columns of numbers",
                   "Eight students, branch and placed; every common encoding of branch, worked out")
    head = ["branch", "placed", "one-hot (C E M CE)", "count", "freq", "target rank", "mean", "smoothed", "ratio"]
    rows = [["CSE", "1", "1 0 0 0", "3", ".375", "3", ".667", ".60", "1.50"],
            ["CSE", "1", "1 0 0 0", "3", ".375", "3", ".667", ".60", "1.50"],
            ["ECE", "1", "0 1 0 0", "2", ".25", "2", ".50", ".50", "1.00"],
            ["ME", "0", "0 0 1 0", "2", ".25", "1", ".00", ".25", "0.33"],
            ["CSE", "0", "1 0 0 0", "3", ".375", "3", ".667", ".60", "1.50"],
            ["ECE", "0", "0 1 0 0", "2", ".25", "2", ".50", ".50", "1.00"],
            ["ME", "0", "0 0 1 0", "2", ".25", "1", ".00", ".25", "0.33"],
            ["CE", "1", "0 0 0 1", "1", ".125", "4", "1.00", ".67", "2.00"]]
    xs = [70, 150, 280, 420, 500, 590, 690, 790, 900]
    cols = [INK, INK, BLUE, ORANGE, ORANGE, GREEN, PEN, PURPLE, PURPLE]
    cell(ax, 30, 100, 1000, 450, "", QUIET, "#fafafa")
    for x, h, c in zip(xs, head, cols):
        ax.text(x, 130, h, ha="center", fontsize=11, fontweight="bold", color=c)
    for i, r in enumerate(rows):
        for x, v, c in zip(xs, r, cols):
            ax.text(x, 175 + i * 44, v, ha="center", fontsize=12.5, color=c, family="monospace")
    ax.text(40, 590, "The lone CE student gets a mean of 1.00 from their own label: smoothing towards the overall 0.5",
            fontsize=12.3, color=INK)
    ax.text(40, 616, "with a = 2 imaginary students pulls it to 0.67. The ratio column is P(placed) / P(not placed), from the smoothed share.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 680, [("smoothed = ", INK), ("(k + a p)", PURPLE), (" / ", INK), ("(n + a)", PURPLE),
                           ("    k placed of n in the category, overall share p", QUIET)], size=14)
    save(fig, "encodings_card.png")


def dummy_trap_card():
    H = 600
    fig, ax = card(H, "The dummy variable trap", "Keep all four branch columns and an intercept, and one column is a copy of the others")
    head = ["intercept", "CSE", "ECE", "ME", "CE", "CSE+ECE+ME+CE"]
    rows = [["1", "1", "0", "0", "0", "1"], ["1", "0", "1", "0", "0", "1"], ["1", "0", "0", "1", "0", "1"],
            ["1", "0", "0", "0", "1", "1"], ["1", "1", "0", "0", "0", "1"]]
    xs = [110, 230, 330, 430, 530, 720]
    for x, h in zip(xs, head):
        ax.text(x, 130, h, ha="center", fontsize=12.5, fontweight="bold", color=PEN if "+" in h or h == "intercept" else BLUE)
    for i, r in enumerate(rows):
        for x, v in zip(xs, r):
            ax.text(x, 175 + i * 42, v, ha="center", fontsize=13.5, family="monospace", color=PEN if x in (110, 720) else INK)
    ax.annotate("", xy=(140, 395), xytext=(690, 395), arrowprops=dict(arrowstyle="<->", color=PEN, lw=2))
    ax.text(415, 425, "identical columns", ha="center", fontsize=12.5, color=PEN, fontweight="bold")
    ax.text(40, 480, "Weights (b, w1, w2, w3, w4) and (b - c, w1 + c, w2 + c, w3 + c, w4 + c) give the same predictions for every c:",
            fontsize=12.3, color=INK)
    ax.text(40, 506, "infinitely many best fits, and X^T X cannot be inverted. Drop one column (drop=\"first\"): it becomes the baseline.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 580, [("k categories ", INK), ("+ intercept", PEN), (" -> keep ", INK), ("k - 1", GREEN), (" columns", INK)], size=15)
    scribble(ax, 800, 330, "perfect multicollinearity", size=15, rotation=-3)
    save(fig, "dummy_trap_card.png")


def encoding_timeline():
    H = 720
    fig, ax = card(H, "From dummy variables to embeddings", "How categories became numbers")
    events = [
        (1957, "Daniel\nSuits", "econometrics", "Dummy variables\nin regression", ORANGE, ORANGE_F),
        (2001, "Daniele\nMicci-Barreca", "fraud detection", "Target encoding\nwith shrinkage for\nmany categories", BLUE, BLUE_F),
        (2009, "Weinberger\net al.", "Yahoo!", "The hashing trick:\nhash labels into\na fixed size", GREEN, GREEN_F),
        (2013, "Mikolov\net al.", "Google", "word2vec: every\nword a learned\nvector", PEN, "#fde8ec"),
        (2016, "Guo and\nBerkhahn", "Kaggle", "Entity embeddings\nfor categories\nin tables", PURPLE, PURPLE_F),
        (2018, "Prokhorenkova\net al.", "Yandex", "CatBoost: ordered\ntarget statistics\n(Chapter II.8)", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "A word in a language model is a category with 50,000 labels. The road from one-hot columns to learned",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "embeddings is the road from this chapter to Part IV.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "every token is a category", size=15, rotation=-2)
    save(fig, "encoding_timeline.png")


def scalers_card():
    H = 660
    fig, ax = card(H, "Three ways to put a column on a common scale",
                   "Five students' GitHub commits, one of them a heavy committer")
    vals = np.array([10.0, 20.0, 30.0, 40.0, 400.0])
    z = (vals - vals.mean()) / vals.std()
    mm = (vals - vals.min()) / (vals.max() - vals.min())
    q1, med, q3 = np.percentile(vals, [25, 50, 75])
    rb = (vals - med) / (q3 - q1)
    rows = [("raw commits", vals, INK, "%.0f"), ("standardise: (x - mean) / sd", z, BLUE, "%.2f"),
            ("min-max: (x - min) / (max - min)", mm, ORANGE, "%.2f"), ("robust: (x - median) / IQR", rb, GREEN, "%.2f")]
    for i, (name, v, col, f) in enumerate(rows):
        yy = 140 + i * 95
        ax.text(40, yy, name, fontsize=13, fontweight="bold", color=col)
        for j, x in enumerate(v):
            ax.text(560 + j * 105, yy, f % x, ha="center", fontsize=13.5, color=PEN if j == 4 else col, family="monospace")
    ax.text(40, 520, "Min-max squeezes the four ordinary students into 0 to 0.08 because one value sets the maximum.",
            fontsize=12.3, color=INK)
    ax.text(40, 546, "Standardising also lets the outlier set the scale. The robust scaler uses the median and IQR, which one",
            fontsize=12.3, color=INK)
    ax.text(40, 572, "extreme value cannot move: the ordinary students stay spread out from -1 to 0.5.", fontsize=12.3, color=INK)
    formula(fig, ax, 640, [("mean 100, sd 150.3", BLUE), ("    min 10, max 400", ORANGE), ("    median 30, IQR 40 - 20 = 20", GREEN)], size=14)
    save(fig, "scalers_card.png")


def skew_card():
    H = 660
    fig, ax = card(H, "A log turns a long tail into a hill",
                   "GitHub commits of 1,200 students: most commit a little, a few commit a lot")
    rng = np.random.default_rng(7)
    c = np.round(np.exp(rng.normal(3.3, 1.2, 1200))) + 1
    a = inset(fig, H, 60, 110, 440, 360)
    a.hist(c, bins=60, color=ORANGE, alpha=0.85)
    a.set_title("raw: a long right tail", fontsize=12.5, color=INK)
    a.set_xlabel("commits")
    b = inset(fig, H, 600, 110, 440, 360)
    b.hist(np.log(c), bins=40, color=GREEN, alpha=0.85)
    b.set_title("log(commits): nearly symmetric", fontsize=12.5, color=INK)
    b.set_xlabel("log(commits)")
    ax.annotate("", xy=(590, 290), xytext=(515, 290), arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=2))
    ax.text(40, 525, "On the log scale, 10 to 100 commits is the same step as 100 to 1,000: a ratio becomes a difference.",
            fontsize=12.3, color=INK)
    ax.text(40, 551, "Box-Cox searches the whole ladder of powers for the best one; here it lands almost exactly on the log.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 635, [("Box-Cox: ", INK), ("(x^lambda - 1) / lambda", BLUE), ("   ->   ", QUIET), ("log x", GREEN),
                           ("  as lambda -> 0", QUIET)], size=14)
    save(fig, "skew_card.png")


def cyclic_card():
    H = 640
    fig, ax = card(H, "Hours go round: put them on a circle",
                   "As a plain number, 23:00 and 00:00 are 23 apart; on the circle they are neighbours")
    a = inset(fig, H, 60, 110, 380, 380)
    t = np.linspace(0, 2 * np.pi, 200)
    a.plot(np.cos(t), np.sin(t), color=RULE, lw=2)
    for h in range(24):
        ang = 2 * np.pi * h / 24
        a.scatter([np.sin(ang)], [np.cos(ang)], s=30, color=QUIET)
        if h % 3 == 0:
            a.text(1.18 * np.sin(ang), 1.18 * np.cos(ang), str(h), ha="center", va="center", fontsize=10, color=INK)
    for h, col in [(23, PEN), (0, PEN), (12, BLUE)]:
        ang = 2 * np.pi * h / 24
        a.scatter([np.sin(ang)], [np.cos(ang)], s=120, color=col, zorder=3)
    a.set_aspect("equal")
    a.set_xlim(-1.4, 1.4)
    a.set_ylim(-1.4, 1.4)
    a.set_xticks([])
    a.set_yticks([])
    a.set_title("(sin, cos) of 2 pi h / 24", fontsize=12, color=INK)
    rows = [("pair", "as a number", "on the circle"), ("23:00 and 00:00", "23", "0.26"), ("00:00 and 01:00", "1", "0.26"),
            ("00:00 and 12:00", "12", "2.00")]
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            ax.text([500, 760, 930][j], 170 + i * 55, v, fontsize=13, fontweight="bold" if i == 0 else "normal",
                    color=PEN if (i == 1 and j == 1) else INK, family="monospace" if i else None)
    ax.text(520, 430, "Same for days of the week (7) and months (12).", fontsize=12.3, color=INK)
    formula(fig, ax, 615, [("x = ", INK), ("sin(2 pi h / 24)", BLUE), ("   y = ", INK), ("cos(2 pi h / 24)", GREEN),
                           ("   distance = 2 sin(pi |h1 - h2| / 24)", QUIET)], size=14)
    save(fig, "cyclic_card.png")


def transform_timeline():
    H = 720
    fig, ax = card(H, "From log tables to learned normalisation", "How data scientists learned to change the shape of a column")
    events = [
        (1879, "Donald\nMcAlister", "statistics", "The log-normal\nlaw, at Galton's\nsuggestion", ORANGE, ORANGE_F),
        (1935, "Charles\nRichter", "seismology", "A log scale for\nearthquakes", BLUE, BLUE_F),
        (1964, "George Box\nand David Cox", "statistics", "Choose the power\nlambda by\nlikelihood", GREEN, GREEN_F),
        (1968, "Wilk and\nGnanadesikan", "Bell Labs", "Q-Q plots:\ncompare quantiles\nby eye", PEN, "#fde8ec"),
        (1977, "John\nTukey", "statistics", "The ladder of\npowers in\nExploratory Data Analysis", PURPLE, PURPLE_F),
        (2000, "In-Kwon Yeo and\nRichard Johnson", "statistics", "Power transforms\nthat allow zero\nand negatives", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Deep networks took the idea inside the model: batch and layer normalisation rescale every layer's",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "numbers during training, the same standardising this chapter does once, before training.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "same data, kinder shape", size=15, rotation=-2)
    save(fig, "transform_timeline.png")


def next_token_card():
    H = 640
    fig, ax = card(H, "A language model is a probability for the next word",
                   "Given the words so far, it spreads 100% of probability over every possible next word")
    ax.text(40, 150, "the placement drive starts on", fontsize=20, color=INK, family="monospace")
    ax.text(560, 150, "_____ ?", fontsize=20, color=PEN, family="monospace", fontweight="bold")
    words = ["Monday", "the", "Friday", "time", "campus", "banana"]
    probs = [0.31, 0.24, 0.18, 0.07, 0.04, 0.0001]
    a = inset(fig, H, 120, 190, 500, 260)
    a.barh(words[::-1], probs[::-1], color=[QUIET, QUIET, BLUE, BLUE, BLUE, GREEN])
    a.set_xlim(0, 0.36)
    a.set_xlabel("P(next word | the words so far)")
    for i, pv in enumerate(probs[::-1]):
        a.text(pv + 0.005, i, f"{pv:g}", va="center", fontsize=10)
    a.set_title("a toy model's guesses (the rest share 16%)", fontsize=11.5, color=INK)
    lines = ["1. read the words so far", "2. score every word in the vocabulary",
             "3. softmax: scores become probabilities", "4. pick one (sample or take the top)",
             "5. append it, and repeat"]
    cell(ax, 680, 200, 360, 260, "", BLUE, BLUE_F)
    for i, t in enumerate(lines):
        ax.text(700, 240 + i * 44, t, fontsize=12.3, color=INK)
    ax.text(40, 560, "An n-gram model looks only at the last few words; GPT looks at all of them. The question is the same.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 618, [("P(w1 ... wn) = ", INK), ("P(w1)", BLUE), (" P(w2 | w1)", BLUE), (" ... ", QUIET),
                           ("P(wn | w1 ... wn-1)", GREEN)], size=15)
    save(fig, "next_token_card.png")


def bigram_card():
    H = 640
    fig, ax = card(H, "A bigram model is a table of counts",
                   "Corpus: \"the cat sat on the mat . the cat ate the fish .\"")
    rows = [("after", "next word", "count", "P(next | after)"),
            ("the", "cat", "2", "2/4 = 0.50"), ("the", "mat", "1", "1/4 = 0.25"), ("the", "fish", "1", "1/4 = 0.25"),
            ("cat", "sat", "1", "1/2 = 0.50"), ("cat", "ate", "1", "1/2 = 0.50"), ("sat", "on", "1", "1/1 = 1.00"),
            ("on", "the", "1", "1/1 = 1.00")]
    xs = [90, 260, 430, 620]
    cell(ax, 40, 105, 760, 410, "", QUIET, "#fafafa")
    for i, r in enumerate(rows):
        for x, v in zip(xs, r):
            ax.text(x, 140 + i * 46, v, ha="center", fontsize=13, family="monospace" if i else None,
                    fontweight="bold" if i == 0 else "normal", color=BLUE if (i and x == 620) else INK)
    ax.text(830, 160, "P(cat sat on the mat)", fontsize=12, color=INK, fontweight="bold")
    ax.text(830, 195, "= P(sat|cat) P(on|sat)", fontsize=12, color=INK)
    ax.text(830, 225, "  x P(the|on) P(mat|the)", fontsize=12, color=INK)
    ax.text(830, 255, "= 0.5 x 1 x 1 x 0.25", fontsize=12, color=INK)
    ax.text(830, 285, "= 0.125", fontsize=12, color=GREEN, fontweight="bold")
    ax.text(830, 345, "P(fish sat on the mat)", fontsize=12, color=INK, fontweight="bold")
    ax.text(830, 375, "= P(sat|fish) x ...", fontsize=12, color=INK)
    ax.text(830, 405, "= 0 x ... = 0", fontsize=12, color=PEN, fontweight="bold")
    ax.text(830, 440, "fish was only ever", fontsize=11, color=QUIET)
    ax.text(830, 465, "followed by \".\"", fontsize=11, color=QUIET)
    ax.text(40, 555, "Counting is the maximum-likelihood answer. Its flaw: any pair it never saw gets probability 0.",
            fontsize=12.3, color=INK)
    formula(fig, ax, 620, [("P(w | v) = ", INK), ("count(v, w)", BLUE), (" / ", INK), ("count(v)", ORANGE)], size=15)
    save(fig, "bigram_card.png")


def lm_timeline():
    H = 720
    fig, ax = card(H, "From counting letters to large language models", "A century of predicting the next symbol")
    events = [
        (1913, "Andrey\nMarkov", "probability", "Counts vowel and\nconsonant pairs in\nEugene Onegin", ORANGE, ORANGE_F),
        (1948, "Claude\nShannon", "Bell Labs", "n-gram text and\nthe entropy of\nEnglish", BLUE, BLUE_F),
        (1976, "Frederick\nJelinek", "IBM", "n-gram models\nrun speech\nrecognition", GREEN, GREEN_F),
        (1995, "Kneser\nand Ney", "speech", "Smarter\nsmoothing for\nunseen n-grams", PEN, "#fde8ec"),
        (2003, "Yoshua Bengio\net al.", "Montreal", "A neural network\nlanguage model\nwith embeddings", PURPLE, PURPLE_F),
        (2007, "Thorsten Brants\net al.", "Google", "\"Large language\nmodels\" in translation:\n2 trillion tokens", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Every model on this line predicts the next symbol from the ones before it. GPT (2018) asked the same",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "question with a transformer and far more text; Chapter IX.2 picks up the story there.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "same question, better guesser", size=15, rotation=-2)
    save(fig, "lm_timeline.png")


def neuron_card():
    H = 640
    fig, ax = card(H, "An artificial neuron: weigh the evidence, then decide",
                   "Professor Weights's hackathon seat rule, written as one neuron")
    ins = [("CGPA", "8.2", "x 2.0"), ("aptitude", "0.7", "x 3.0"), ("backlogs", "1", "x -1.5")]
    for i, (name, v, w) in enumerate(ins):
        y = 150 + i * 120
        cell(ax, 40, y, 190, 70, f"{name} = {v}", BLUE, BLUE_F, size=14)
        ax.annotate("", xy=(520, 330), xytext=(232, y + 35),
                    arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.6, mutation_scale=14))
        ax.text(330, y + 30 + (330 - y - 35) * 0.35, w, fontsize=13, color=ORANGE, fontweight="bold")
    ax.add_patch(plt.Circle((590, 330), 72, facecolor=PURPLE_F, edgecolor=PURPLE, lw=2.2))
    ax.text(590, 312, "sum + bias", ha="center", fontsize=13, fontweight="bold", color=PURPLE)
    ax.text(590, 345, "16.4 + 2.1 - 1.5", ha="center", fontsize=10.5, color=INK)
    ax.text(590, 368, "- 15 = 2.0", ha="center", fontsize=10.5, color=INK)
    ax.annotate("", xy=(760, 330), xytext=(664, 330),
                arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.8, mutation_scale=16))
    cell(ax, 762, 290, 150, 80, "step:\n2.0 > 0", GREEN, GREEN_F, size=13)
    ax.annotate("", xy=(960, 330), xytext=(914, 330),
                arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.8, mutation_scale=16))
    ax.text(968, 330, "1\nseat", fontsize=14, color=GREEN, fontweight="bold", va="center")
    ax.text(40, 530, "Inputs times weights, plus a bias, then a yes or no. The perceptron learns the weights from mistakes.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 460, "the bias is the bar to clear", size=15, rotation=-2)
    formula(fig, ax, 600, [("y = step(", INK), ("w", ORANGE), (" . ", INK), ("x", BLUE), (" + ", INK), ("b", PURPLE),
                           (")", INK)], size=15)
    save(fig, "neuron_card.png")


def xor_card():
    H = 640
    fig, ax = card(H, "One line can do AND and OR, but not XOR",
                   "Four points, two classes: green = 1, red = 0")
    cases = [("AND", [0, 0, 0, 1], True), ("OR", [0, 1, 1, 1], True), ("XOR", [0, 1, 1, 0], False)]
    pts = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for i, (name, ys, ok) in enumerate(cases):
        a = inset(fig, H, 60 + i * 350, 110, 280, 280)
        for (x0, x1), y in zip(pts, ys):
            a.scatter(x0, x1, s=380, color=GREEN if y else PEN, edgecolor="white", lw=2, zorder=3)
        xx = np.linspace(-0.5, 1.5, 10)
        if name == "AND":
            a.plot(xx, 1.5 - xx, color=PURPLE, lw=2.5)
        elif name == "OR":
            a.plot(xx, 0.5 - xx, color=PURPLE, lw=2.5)
        a.set_xlim(-0.4, 1.4)
        a.set_ylim(-0.4, 1.4)
        a.set_xticks([0, 1])
        a.set_yticks([0, 1])
        a.set_title(f"{name}: {'one line works' if ok else 'no line works'}", color=GREEN if ok else PEN,
                    fontsize=13, fontweight="bold")
        a.set_aspect("equal")
    ax.text(40, 450, "XOR is 1 when exactly one input is 1. Its two green points sit on one diagonal and its two red points",
            fontsize=12.3, color=INK)
    ax.text(40, 476, "on the other, so any straight line leaves a mistake. A hidden layer fixes it: XOR = OR and not AND.",
            fontsize=12.3, color=INK)
    scribble(ax, 760, 535, "Minsky and Papert, 1969", size=15, rotation=-2)
    formula(fig, ax, 610, [("XOR(a, b) = ", INK), ("OR(a, b)", GREEN), (" AND NOT ", INK), ("AND(a, b)", PEN)], size=15)
    save(fig, "xor_card.png")


def neuron_timeline():
    H = 720
    fig, ax = card(H, "From a logic neuron to deep learning", "The first winter and the way out")
    events = [
        (1943, "McCulloch\nand Pitts", "logic", "A neuron as\na threshold\nunit", BLUE, BLUE_F),
        (1958, "Frank\nRosenblatt", "Cornell", "The perceptron\nlearns its\nweights", GREEN, GREEN_F),
        (1960, "Widrow\nand Hoff", "Stanford", "ADALINE: learn\nfrom the error,\nnot the step", ORANGE, ORANGE_F),
        (1969, "Minsky\nand Papert", "MIT", "Perceptrons:\none layer cannot\ndo XOR", PEN, "#fde8ec"),
        (1986, "Rumelhart,\nHinton, Williams", "UCSD", "Backpropagation\ntrains hidden\nlayers", PURPLE, PURPLE_F),
        (2012, "Krizhevsky,\nSutskever, Hinton", "Toronto", "AlexNet: deep\nnetworks on GPUs\nwin ImageNet", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "A neuron is old; learning many layers of them is what took decades. Chapter III.2 builds", fontsize=12.5,
            color=INK)
    ax.text(40, 616, "backpropagation, the tool that made hidden layers trainable.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "the idea waited for data and GPUs", size=15, rotation=-2)
    save(fig, "neuron_timeline.png")


def conv_card():
    H = 660
    fig, ax = card(H, "Convolution: slide a small filter over the image",
                   "A 3 x 3 vertical-edge filter on a 5 x 5 image: dark on the left, bright on the right")
    img = np.array([[0, 0, 9, 9, 9]] * 5)
    k = np.array([[-1, 0, 1]] * 3)
    out = np.array([[27, 27, 0]] * 3)
    def grid(x0, y0, arr, size, hl=None, fill_fn=None, col=INK):
        n, m = arr.shape
        for i in range(n):
            for j in range(m):
                inside = hl is not None and hl[0] <= i < hl[0] + 3 and hl[1] <= j < hl[1] + 3
                fc = fill_fn(arr[i, j]) if fill_fn else "white"
                ax.add_patch(plt.Rectangle((x0 + j * size, y0 + i * size), size, size, facecolor=fc,
                                           edgecolor=ORANGE if inside else RULE, lw=2.6 if inside else 1))
                ax.text(x0 + j * size + size / 2, y0 + i * size + size / 2, str(arr[i, j]), ha="center",
                        va="center", fontsize=13, color=col if not (fill_fn and arr[i, j] > 4) else INK)
    grid(40, 140, img, 56, hl=(0, 0), fill_fn=lambda v: "#fde68a" if v else "#e5e7eb")
    ax.text(180, 125, "image", ha="center", fontsize=13, color=QUIET, fontweight="bold")
    ax.text(345, 285, "x", fontsize=24, color=INK, ha="center")
    grid(385, 200, k, 56, fill_fn=lambda v: BLUE_F if v > 0 else ("#fde8ec" if v < 0 else "white"))
    ax.text(469, 185, "filter", ha="center", fontsize=13, color=QUIET, fontweight="bold")
    ax.text(600, 285, "=", fontsize=24, color=INK, ha="center")
    grid(640, 200, out, 56, fill_fn=lambda v: GREEN_F if v else "white")
    ax.text(724, 185, "feature map", ha="center", fontsize=13, color=QUIET, fontweight="bold")
    ax.text(820, 220, "top-left 3 x 3 window:", fontsize=11.5, color=INK)
    ax.text(820, 248, "3 x (-1 x 0 + 0 x 0 + 1 x 9)", fontsize=11.5, color=INK, family="monospace")
    ax.text(820, 276, "= 27", fontsize=12, color=GREEN, fontweight="bold", family="monospace")
    ax.text(820, 320, "last window: -9 + 9", fontsize=11.5, color=INK)
    ax.text(820, 348, "per row = 0", fontsize=11.5, color=INK)
    ax.text(40, 470, "Each output is a dot product of the filter with one window. The same 9 weights are reused at every",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "position, so the filter finds its pattern anywhere: move the edge, and the 27s move with it.",
            fontsize=12.3, color=INK)
    scribble(ax, 700, 555, "big where the edge is", size=15, rotation=-2)
    formula(fig, ax, 630, [("out[i, j] = ", INK), ("sum", INK), (" K[a, b]", BLUE), (" x ", INK),
                           ("X[i + a, j + b]", ORANGE)], size=15)
    save(fig, "conv_card.png")


def shift_card():
    H = 560
    fig, ax = card(H, "Move a digit by one pixel and a pixel model is lost",
                   "Logistic regression on raw pixels, tested on the same digits shifted right")
    bars = [("0 pixels", 96.9, GREEN), ("1 pixel", 39.6, ORANGE), ("2 pixels", 5.6, PEN)]
    for i, (lab, v, col) in enumerate(bars):
        y = 140 + i * 90
        ax.text(40, y + 25, lab, fontsize=14, color=INK, va="center", fontweight="bold")
        ax.add_patch(plt.Rectangle((180, y), 6.5 * v, 50, facecolor=col, alpha=0.85))
        ax.text(190 + 6.5 * v, y + 25, f"{v:.1f}%", fontsize=14, color=col, va="center", fontweight="bold")
    ax.text(40, 440, "Weight 37 only knows pixel 37. After a shift, the stroke lands on pixels with other weights.",
            fontsize=12.3, color=INK)
    ax.text(40, 466, "Guessing at random scores 10%. Two pixels of movement is worse than guessing.", fontsize=12.3,
            color=INK)
    scribble(ax, 720, 520, "same digit, new pixels", size=15, rotation=-2)
    save(fig, "shift_card.png")


def vision_timeline():
    H = 720
    fig, ax = card(H, "From a cat's visual cortex to vision transformers", "Sixty years of learning to see")
    events = [
        (1959, "Hubel and\nWiesel", "neuroscience", "Cells in a cat's\ncortex fire for\nedges at angles", BLUE, BLUE_F),
        (1980, "Kunihiko\nFukushima", "NHK, Tokyo", "Neocognitron:\nlayers of local\nfilters and pooling", GREEN,
         GREEN_F),
        (1989, "Yann LeCun\net al.", "Bell Labs", "Convolution learned\nby backprop reads\nzip codes", ORANGE,
         ORANGE_F),
        (1998, "LeCun, Bottou,\nBengio, Haffner", "AT&T", "LeNet-5 reads\nmillions of bank\nchecks a day", PEN,
         "#fde8ec"),
        (2012, "Krizhevsky,\nSutskever, Hinton", "Toronto", "AlexNet wins\nImageNet on\ntwo GPUs", PURPLE, PURPLE_F),
        (2020, "Dosovitskiy\net al.", "Google", "Vision transformer:\nan image as a\nsequence of patches", INK,
         GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Local filters, reused everywhere, then pooling: the recipe came from biology in 1959 and", fontsize=12.5,
            color=INK)
    ax.text(40, 616, "ran the field until transformers learned to see without it (Chapter VIII.6).", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "same filter, every position", size=15, rotation=-2)
    save(fig, "vision_timeline.png")


def bow_card():
    H = 640
    fig, ax = card(H, "Bag of words: one column per word, one row per message",
                   "Three messages become a table of counts; the order of the words is thrown away")
    msgs = ["win a free prize now", "are you free now", "call me now"]
    for i, m in enumerate(msgs):
        cell(ax, 40, 120 + i * 80, 260, 56, f"\"{m}\"", BLUE, BLUE_F, size=12.5, bold=False)
    vocab = ["are", "call", "free", "me", "now", "prize", "win", "you"]
    counts = [[0, 0, 1, 0, 1, 1, 1, 0], [1, 0, 1, 0, 1, 0, 0, 1], [0, 1, 0, 1, 1, 0, 0, 0]]
    ax.annotate("", xy=(360, 230), xytext=(310, 230),
                arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.8, mutation_scale=16))
    for j, w in enumerate(vocab):
        ax.text(400 + j * 82, 108, w, ha="center", fontsize=12, fontweight="bold",
                color=ORANGE if w in ("free", "now") else INK)
    for i, row in enumerate(counts):
        for j, v in enumerate(row):
            ax.add_patch(plt.Rectangle((362 + j * 82, 120 + i * 80), 76, 56,
                                       facecolor=GREEN_F if v else "white", edgecolor=RULE))
            ax.text(400 + j * 82, 148 + i * 80, str(v), ha="center", va="center", fontsize=14,
                    color=GREEN if v else QUIET, fontweight="bold" if v else "normal")
    ax.text(40, 400, "\"a\" is dropped: the usual tokeniser keeps words of two or more letters or digits, in lower case.",
            fontsize=12.3, color=INK)
    ax.text(40, 428, "\"now\" is in every message, so it says nothing about which message is spam. TF-IDF turns it down.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 490, "\"now free\" = \"free now\"", size=15, rotation=-2)
    formula(fig, ax, 600, [("x[d, w] = ", INK), ("count of word w", GREEN), (" in ", INK), ("message d", BLUE)], size=15)
    save(fig, "bow_card.png")


def tfidf_card():
    H = 640
    fig, ax = card(H, "TF-IDF: count a word, then divide out how common it is",
                   "The same three messages; N = 3 messages in all")
    rows = [("word", "in how many\nmessages (df)", "idf = ln((1 + N)/(1 + df)) + 1", "in \"are you free now\""),
            ("now", "3", "ln(4/4) + 1 = 1.000", "0.345"), ("free", "2", "ln(4/3) + 1 = 1.288", "0.445"),
            ("are, you", "1", "ln(4/2) + 1 = 1.693", "0.584 each")]
    xs = [110, 300, 580, 900]
    cell(ax, 40, 100, 1020, 330, "", QUIET, "#fafafa")
    for i, r in enumerate(rows):
        for x, v in zip(xs, r):
            ax.text(x, 150 + i * 80, v, ha="center", va="center", fontsize=12.5 if i else 11.5,
                    fontweight="bold" if i == 0 else "normal",
                    color=(PEN if (i and x == 900 and r[0] == "now") else GREEN if (i and x == 900) else INK))
    ax.text(40, 470, "Rare words get high weights, words in every message get the lowest. Each row is then scaled to",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "length 1: 1.693, 1.693, 1.288 and 1 become 0.584, 0.584, 0.445 and 0.345.", fontsize=12.3,
            color=INK)
    scribble(ax, 700, 548, "common = uninformative", size=15, rotation=-2)
    formula(fig, ax, 610, [("tfidf = ", INK), ("count", GREEN), (" x ", INK), ("idf", ORANGE),
                           (", then divide by the row's length", INK)], size=14)
    save(fig, "tfidf_card.png")


def nlp_timeline():
    H = 720
    fig, ax = card(H, "From counting words to meaning in numbers", "How text became something a model can multiply")
    events = [
        (1958, "Hans Peter\nLuhn", "IBM", "Word counts pick\nthe key sentences\nof an article", BLUE, BLUE_F),
        (1972, "Karen\nSpärck Jones", "Cambridge", "Inverse document\nfrequency: rare\nwords matter more", GREEN,
         GREEN_F),
        (1975, "Gerard Salton\net al.", "Cornell", "Documents as\nvectors; search\nby cosine", ORANGE, ORANGE_F),
        (1998, "Sahami\net al.", "Stanford and\nMicrosoft", "Naive Bayes\nfilters junk\ne-mail", PEN, "#fde8ec"),
        (2002, "Paul\nGraham", "essay", "\"A Plan for Spam\"\nmakes Bayesian\nfilters popular", PURPLE, PURPLE_F),
        (2013, "Tomas Mikolov\net al.", "Google", "word2vec: words\nas dense vectors\nof meaning", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 345, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "For forty years, a document was a bag of counted words. Chapter VI.3 gives each word a vector",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "that knows \"great\" and \"excellent\" are close.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "count first, mean later", size=15, rotation=-2)
    save(fig, "nlp_timeline.png")


def generative_card():
    H = 620
    fig, ax = card(H, "A classifier answers \"which?\"; a generative model answers \"what else?\"",
                   "Same data, two questions")
    rng = np.random.default_rng(3)
    a = rng.normal([2, 2], 0.6, (40, 2))
    b = rng.normal([4.5, 4], 0.7, (40, 2))
    left = inset(fig, H, 60, 140, 420, 300)
    left.scatter(*a.T, color=BLUE, s=22)
    left.scatter(*b.T, color=ORANGE, s=22)
    xx = np.linspace(0, 6.5, 10)
    left.plot(xx, 6.2 - xx, color=PURPLE, lw=2.5)
    left.set_title("discriminative: P(label | x), a boundary", fontsize=12, color=PURPLE)
    right = inset(fig, H, 600, 140, 420, 300)
    gx, gy = np.meshgrid(np.linspace(0, 6.5, 120), np.linspace(0, 6.5, 120))
    dens = np.exp(-((gx - 2) ** 2 + (gy - 2) ** 2) / (2 * 0.36)) + np.exp(-((gx - 4.5) ** 2 + (gy - 4) ** 2) / (2 * 0.49))
    right.contourf(gx, gy, dens, levels=8, cmap="Greens", alpha=0.7)
    new = np.r_[rng.normal([2, 2], 0.6, (6, 2)), rng.normal([4.5, 4], 0.7, (6, 2))]
    right.scatter(*a.T, color="#9ca3af", s=14)
    right.scatter(*b.T, color="#9ca3af", s=14)
    right.scatter(*new.T, color=PEN, s=70, marker="*", zorder=3)
    right.set_title("generative: P(x); red stars are new samples", fontsize=12, color=GREEN)
    for a_ in (left, right):
        a_.set_xticks([])
        a_.set_yticks([])
    ax.text(40, 500, "A classifier only needs the boundary. A generative model needs the whole shape of the data, so it can",
            fontsize=12.3, color=INK)
    ax.text(40, 526, "score how typical an example is and draw new examples that were never in the training set.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 580, "learn the shape, then sample it", size=15, rotation=-2)
    save(fig, "generative_card.png")


def em_card():
    H = 640
    fig, ax = card(H, "Expectation-maximisation: guess the groups, refit, repeat",
                   "Two Gaussian bumps fitted to points whose group nobody told us")
    steps = [("start", "two bumps placed\nanywhere", GREY_F, INK),
             ("E step", "each point asks: how\nlikely is each bump to\nhave made me?\n(soft shares, sum to 1)",
              BLUE_F, BLUE),
             ("M step", "each bump moves to the\nshare-weighted mean and\nspread of its points", GREEN_F, GREEN),
             ("repeat", "the fit can only\nimprove; stop when\nit stops improving", PURPLE_F, PURPLE)]
    for i, (t, body, fill, col) in enumerate(steps):
        x = 40 + i * 262
        cell(ax, x, 110, 230, 230, "", col, fill)
        ax.text(x + 115, 145, t, ha="center", fontsize=15, fontweight="bold", color=col)
        ax.text(x + 115, 250, body, ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.4)
        if i < 3:
            ax.annotate("", xy=(x + 262, 225), xytext=(x + 232, 225),
                        arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.8, mutation_scale=16))
    ax.text(40, 400, "By hand, points 0, 1 and 10, bumps at 0 and 10 (spread 1): the point 1 belongs to the first bump",
            fontsize=12.3, color=INK)
    ax.text(40, 426, "with share e^-0.5 / (e^-0.5 + e^-40.5), essentially 1. The M step moves that bump to (0 + 1) / 2 = 0.5.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 480, "k-means with soft edges", size=15, rotation=-2)
    formula(fig, ax, 610, [("r[n, k] = ", INK), ("w_k N(x_n | mu_k, S_k)", BLUE), (" / sum over j", INK),
                           ("   mu_k = ", INK), ("sum r[n, k] x_n / sum r[n, k]", GREEN)], size=13)
    save(fig, "em_card.png")


def genai_timeline():
    H = 720
    fig, ax = card(H, "From fitting bumps to painting with words", "Fifty years of models that make new data")
    events = [
        (1977, "Dempster, Laird\nand Rubin", "Harvard", "The EM algorithm\nfits mixtures with\nhidden groups", BLUE, BLUE_F),
        (1985, "Ackley, Hinton\nand Sejnowski", "CMU", "Boltzmann machines\nlearn a probability\nfor every pattern",
         GREEN, GREEN_F),
        (2013, "Kingma\nand Welling", "Amsterdam", "Variational\nautoencoders", ORANGE, ORANGE_F),
        (2014, "Goodfellow\net al.", "Montreal", "GANs: a generator\nagainst a\ndiscriminator", PEN, "#fde8ec"),
        (2020, "Ho, Jain\nand Abbeel", "Berkeley", "Diffusion models\n(DDPM) learn to\nremove noise", PURPLE,
         PURPLE_F),
        (2022, "Rombach et al.;\nOpenAI", "Munich; SF", "Stable Diffusion\nand DALL-E 2:\ntext to image", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Every model on this line learns where the data lives and samples from it. They differ in how they",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "describe the shape: bumps, energies, a decoder, a forger, or a denoiser (Chapters X.2 to X.6).",
            fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "same goal, sharper pictures", size=15, rotation=-2)
    save(fig, "genai_timeline.png")


def patch_card():
    H = 640
    Z = np.load(ROOT / "part04-deep-vision" / "data" / "doodles.npz")
    img = Z["images"][Z["labels"] == 0][3] / 255
    fig, ax = card(H, "A vision transformer reads an image as a sentence of patches",
                   "A 28 x 28 doodle of a cat becomes 16 patches of 7 x 7 pixels, plus one summary token")
    a = inset(fig, H, 40, 110, 260, 260)
    a.imshow(img, cmap="gray")
    for k in range(1, 4):
        a.axhline(k * 7 - 0.5, color=ORANGE, lw=2)
        a.axvline(k * 7 - 0.5, color=ORANGE, lw=2)
    a.set_xticks([])
    a.set_yticks([])
    ax.annotate("", xy=(360, 240), xytext=(310, 240),
                arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.8, mutation_scale=16))
    for i in range(16):
        r, c = divmod(i, 4)
        b = inset(fig, H, 375 + i * 42, 205, 36, 36)
        b.imshow(img[r * 7:(r + 1) * 7, c * 7:(c + 1) * 7], cmap="gray", vmin=0, vmax=1)
        b.set_xticks([])
        b.set_yticks([])
        for sp in b.spines.values():
            sp.set_color(ORANGE)
    ax.text(375, 190, "16 patches in reading order, each flattened to 49 numbers", fontsize=11.5, color=QUIET)
    cell(ax, 375, 270, 130, 50, "[CLS]", PURPLE, PURPLE_F, size=13)
    ax.text(520, 300, "+ 16 patch tokens: each patch x a matrix = a 64-number token", fontsize=11.5, color=INK)
    ax.text(375, 352, "+ a learned position vector for each of the 17 slots, so order is not lost", fontsize=11.5,
            color=INK)
    ax.text(40, 440, "Then every token looks at every other token (attention), layer after layer. The [CLS] token gathers",
            fontsize=12.3, color=INK)
    ax.text(40, 466, "a summary of the whole image, and a final linear layer turns it into class scores.", fontsize=12.3,
            color=INK)
    scribble(ax, 640, 520, "an image is worth 16 words", size=15, rotation=-2)
    formula(fig, ax, 610, [("z0 = [", INK), ("x_cls", PURPLE), ("; ", INK), ("x_1 E", ORANGE), ("; ... ; ", INK),
                           ("x_16 E", ORANGE), ("] + ", INK), ("E_pos", BLUE)], size=15)
    save(fig, "patch_card.png")


def attention_card():
    H = 660
    fig, ax = card(H, "Attention: each token takes a weighted average of the others",
                   "Three tokens (1, 0), (0, 1) and (1, 1); here query = key = value = the token itself")
    rows = [("token 1 asks", "score = q . k / sqrt(2)", "softmax weight", "times value"),
            ("token 1 (1, 0)", "1 / 1.414 = 0.707", "0.401", "(0.401, 0)"),
            ("token 2 (0, 1)", "0 / 1.414 = 0", "0.198", "(0, 0.198)"),
            ("token 3 (1, 1)", "1 / 1.414 = 0.707", "0.401", "(0.401, 0.401)")]
    xs = [140, 410, 660, 900]
    cell(ax, 40, 100, 1020, 330, "", QUIET, "#fafafa")
    for i, r in enumerate(rows):
        for x, v in zip(xs, r):
            ax.text(x, 150 + i * 75, v, ha="center", va="center", fontsize=12.5 if i else 12,
                    fontweight="bold" if i == 0 else "normal", color=BLUE if (i and x == 660) else INK)
    ax.text(40, 470, "Token 1's new value is the sum of the last column: (0.802, 0.599). It mixes in the tokens that",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "resemble it most. In a real model, queries, keys and values are three different learned projections.",
            fontsize=12.3, color=INK)
    scribble(ax, 660, 548, "look everywhere, weigh by match", size=15, rotation=-2)
    formula(fig, ax, 630, [("Attention(Q, K, V) = softmax(", INK), ("Q", BLUE), (" ", INK), ("K", ORANGE),
                           ("^T / sqrt(d)) ", INK), ("V", GREEN)], size=15)
    save(fig, "attention_card.png")


def vit_timeline():
    H = 720
    fig, ax = card(H, "How attention learned to see", "From translating sentences to reading images")
    events = [
        (2014, "Bahdanau, Cho\nand Bengio", "Montreal", "Attention lets a\ntranslator look\nback at the input",
         BLUE, BLUE_F),
        (2017, "Vaswani\net al.", "Google", "The transformer:\nattention is\nall you need", GREEN, GREEN_F),
        (2020, "Dosovitskiy\net al.", "Google", "ViT: 16 x 16\npatches as words;\nneeds huge data", ORANGE,
         ORANGE_F),
        (2021, "Touvron\net al.", "Facebook AI", "DeiT: ViTs trained\non ImageNet alone\nwith strong tricks", PEN,
         "#fde8ec"),
        (2021, "Radford\net al.", "OpenAI", "CLIP: images and\ntext in one\nspace", PURPLE, PURPLE_F),
        (2023, "Oquab et al.;\nKirillov et al.", "Meta", "DINOv2 and SAM:\nViT backbones\nfor everything", INK,
         GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Convolutions build in \"look locally, everywhere\". A transformer must learn it from data, which",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "is why it loses on small datasets and wins on huge ones.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "less built in, more learned", size=15, rotation=-2)
    save(fig, "vit_timeline.png")


def pixel_card():
    H = 640
    fig, ax = card(H, "To a computer, a picture is a grid of numbers",
                   "A 6 x 6 greyscale smiley: 0 is black, 255 is white, everything between is a shade of grey")
    face = np.array([[255, 255, 255, 255, 255, 255],
                     [255, 0, 255, 255, 0, 255],
                     [255, 0, 255, 255, 0, 255],
                     [255, 255, 255, 255, 255, 255],
                     [128, 255, 255, 255, 255, 128],
                     [255, 128, 128, 128, 128, 255]])
    s = 52
    for i in range(6):
        for j in range(6):
            v = face[i, j]
            ax.add_patch(plt.Rectangle((40 + j * s, 125 + i * s), s, s, facecolor=str(v / 255), edgecolor=RULE))
            ax.add_patch(plt.Rectangle((440 + j * s, 125 + i * s), s, s, facecolor="white", edgecolor=RULE))
            ax.text(440 + j * s + s / 2, 125 + i * s + s / 2, str(v), ha="center", va="center", fontsize=11,
                    color=INK if v else PEN, fontweight="bold" if v != 255 else "normal")
    ax.text(196, 112, "what you see", ha="center", fontsize=12.5, color=QUIET, fontweight="bold")
    ax.text(596, 112, "what the computer stores", ha="center", fontsize=12.5, color=QUIET, fontweight="bold")
    ax.text(820, 160, "one number per pixel", fontsize=12, color=INK)
    ax.text(820, 190, "8 bits: 2^8 = 256 levels", fontsize=12, color=INK)
    ax.text(820, 220, "0 = no light (black)", fontsize=12, color=INK)
    ax.text(820, 250, "255 = full light (white)", fontsize=12, color=INK)
    ax.text(820, 280, "128 = middle grey", fontsize=12, color=INK)
    ax.text(820, 330, "shape (6, 6)", fontsize=12, color=BLUE, family="monospace", fontweight="bold")
    ax.text(820, 360, "dtype uint8", fontsize=12, color=BLUE, family="monospace", fontweight="bold")
    ax.text(40, 470, "A phone photo is the same thing, bigger: 3000 rows by 4000 columns, and three numbers per pixel for",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "colour. Every vision model in this book starts from this table.", fontsize=12.3, color=INK)
    scribble(ax, 640, 550, "row first, then column", size=15, rotation=-2)
    formula(fig, ax, 615, [("image[row, column] = ", INK), ("brightness", BLUE), (", from 0 to 255", INK)], size=15)
    save(fig, "pixel_card.png")


def rgb_card():
    H = 640
    fig, ax = card(H, "A colour pixel is three numbers: red, green and blue light",
                   "Screens mix three coloured lights; each channel is its own greyscale grid")
    mixes = [((255, 0, 0), "red"), ((0, 255, 0), "green"), ((0, 0, 255), "blue"), ((255, 255, 0), "yellow"),
             ((255, 0, 255), "magenta"), ((0, 0, 0), "black"), ((255, 255, 255), "white"), ((128, 128, 128), "grey"),
             ((255, 165, 0), "orange")]
    for i, (rgb, name) in enumerate(mixes):
        r, c = divmod(i, 3)
        x, y = 40 + c * 185, 110 + r * 100
        ax.add_patch(plt.Rectangle((x, y), 60, 60, facecolor=np.array(rgb) / 255, edgecolor=INK, lw=1))
        ax.text(x + 70, y + 22, name, fontsize=12, color=INK, fontweight="bold")
        ax.text(x + 70, y + 46, str(rgb).replace(" ", ""), fontsize=9.5, color=QUIET, family="monospace")
    for k, (name, col) in enumerate([("B", BLUE), ("G", GREEN), ("R", PEN)]):
        x0, y0 = 680 - k * 30, 170 - k * 30
        ax.add_patch(plt.Rectangle((x0, y0), 200, 200, facecolor="white", edgecolor=col, lw=2.5, zorder=2 + k))
        ax.text(x0 + 205, y0 + 200, name, fontsize=15, color=col, fontweight="bold", zorder=5)
    ax.text(620, 430, "shape (height, width, 3)", fontsize=12, color=INK, family="monospace", fontweight="bold")
    ax.text(40, 470, "Equal amounts of all three give a grey. To turn colour into one grey number, weigh green most:",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "our eyes are most sensitive to it, and least to blue.", fontsize=12.3, color=INK)
    scribble(ax, 640, 550, "red + green = yellow (light, not paint!)", size=15, rotation=-2)
    formula(fig, ax, 615, [("grey = ", INK), ("0.299 R", PEN), (" + ", INK), ("0.587 G", GREEN), (" + ", INK),
                           ("0.114 B", BLUE)], size=15)
    save(fig, "rgb_card.png")


def image_timeline():
    H = 720
    fig, ax = card(H, "From a scanned baby photo to OpenCV", "How pictures became numbers")
    events = [
        (1957, "Russell\nKirsch", "NBS (NIST)", "First digital\nimage: 176 x 176,\none bit a pixel", BLUE, BLUE_F),
        (1969, "Boyle and\nSmith", "Bell Labs", "The CCD: a chip\nthat turns light\ninto charge", GREEN, GREEN_F),
        (1975, "Steven\nSasson", "Kodak", "First digital\ncamera: 100 x 100,\n23 s per photo", ORANGE, ORANGE_F),
        (1979, "Nobuyuki\nOtsu", "Japan", "Automatic\nthreshold from\nthe histogram", PEN, "#fde8ec"),
        (1992, "JPEG\ncommittee", "ISO and ITU", "A standard that\nshrinks photos\n10 times or more", PURPLE,
         PURPLE_F),
        (2000, "Gary Bradski\net al.", "Intel", "OpenCV: free\ncomputer vision\nfor everyone", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Every step made pictures easier to capture, store and compute with. Chapter IV.2 asks the first",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "question of vision: where in this grid of numbers are the edges?", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "light -> charge -> numbers", size=15, rotation=-2)
    save(fig, "image_timeline.png")


def edge_card():
    H = 620
    fig, ax = card(H, "An edge is where brightness changes fast",
                   "One row of a photo, and the difference between each pixel and the next")
    row = [10, 10, 12, 11, 80, 82, 81, 80]
    diff = [row[i + 1] - row[i] for i in range(7)]
    s = 70
    for j, v in enumerate(row):
        ax.add_patch(plt.Rectangle((60 + j * s, 120), s, s, facecolor=str(v / 100), edgecolor=RULE))
        ax.text(60 + j * s + s / 2, 120 + s / 2, str(v), ha="center", va="center", fontsize=14,
                color="white" if v < 50 else INK, fontweight="bold")
    ax.text(40, 108, "pixels", fontsize=12, color=QUIET, fontweight="bold")
    for j, v in enumerate(diff):
        x = 60 + j * s + s / 2
        ax.add_patch(plt.Rectangle((x, 250), s, s, facecolor=ORANGE_F if abs(v) > 20 else "white", edgecolor=RULE))
        ax.text(x + s / 2, 250 + s / 2, f"{v:+d}", ha="center", va="center", fontsize=14,
                color=ORANGE if abs(v) > 20 else QUIET, fontweight="bold")
    ax.text(40, 238, "next minus this one", fontsize=12, color=QUIET, fontweight="bold")
    ax.annotate("", xy=(60 + 3.5 * s + s / 2, 330), xytext=(60 + 3.5 * s + s / 2, 390),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2, mutation_scale=16))
    ax.text(330, 410, "the edge: one big jump among small wiggles", fontsize=12.5, color=ORANGE, fontweight="bold")
    ax.text(700, 150, "a slope = change / step", fontsize=12, color=INK)
    ax.text(700, 180, "(the derivative of I.4,", fontsize=12, color=INK)
    ax.text(700, 210, " with a step of 1 pixel)", fontsize=12, color=INK)
    ax.text(40, 470, "Flat regions give differences near 0; an edge gives a large difference. In two dimensions, take the",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "difference across (left to right) and down (top to bottom): together they point across the edge.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 540, "edges live in the jumps", size=15, rotation=-2)
    formula(fig, ax, 600, [("dI/dx ~ ", INK), ("I[x + 1]", BLUE), (" - ", INK), ("I[x]", ORANGE)], size=15)
    save(fig, "edge_card.png")


def kernels_card():
    H = 640
    fig, ax = card(H, "A kernel is a small grid of weights: slide it, multiply, add",
                   "The same sliding sum blurs, sharpens or finds edges, depending only on the nine numbers")
    kernels = [("blur (box)", [[1, 1, 1], [1, 1, 1], [1, 1, 1]], "x 1/9: average of\nthe neighbourhood", BLUE, BLUE_F),
               ("sharpen", [[0, -1, 0], [-1, 5, -1], [0, -1, 0]], "centre minus\nneighbours, boosted", GREEN, GREEN_F),
               ("Sobel x", [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], "right minus left:\nvertical edges", ORANGE,
                ORANGE_F),
               ("Sobel y", [[-1, -2, -1], [0, 0, 0], [1, 2, 1]], "bottom minus top:\nhorizontal edges", PURPLE,
                PURPLE_F)]
    s = 48
    for k, (name, kk, what, col, fill) in enumerate(kernels):
        x0 = 40 + k * 262
        ax.text(x0 + 72, 112, name, ha="center", fontsize=14, color=col, fontweight="bold")
        for i in range(3):
            for j in range(3):
                v = kk[i][j]
                ax.add_patch(plt.Rectangle((x0 + j * s, 130 + i * s), s, s, facecolor=fill if v else "white",
                                           edgecolor=col))
                ax.text(x0 + j * s + s / 2, 130 + i * s + s / 2, str(v), ha="center", va="center", fontsize=13,
                        color=INK, fontweight="bold")
        ax.text(x0 + 72, 320, what, ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.4)
    ax.text(40, 410, "Lay the kernel over a 3 x 3 patch, multiply matching numbers, add the nine products: that is the",
            fontsize=12.3, color=INK)
    ax.text(40, 436, "new value of the middle pixel. Slide one pixel and repeat. Every kernel whose weights add to 1",
            fontsize=12.3, color=INK)
    ax.text(40, 462, "keeps the overall brightness; every edge kernel's weights add to 0, so flat areas become 0.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 520, "nine numbers, four jobs", size=15, rotation=-2)
    formula(fig, ax, 610, [("out[i, j] = sum ", INK), ("K[a, b]", BLUE), (" x ", INK), ("I[i + a, j + b]", ORANGE)],
            size=15)
    save(fig, "kernels_card.png")


def edges_timeline():
    H = 720
    fig, ax = card(H, "Sixty years of finding edges", "From a 2 x 2 difference to networks that learn where edges are")
    events = [
        (1963, "Lawrence\nRoberts", "MIT", "Roberts cross:\n2 x 2 diagonal\ndifferences", BLUE, BLUE_F),
        (1968, "Sobel and\nFeldman", "Stanford AI Lab", "3 x 3 gradient\nwith smoothing,\nshown in a talk",
         GREEN, GREEN_F),
        (1970, "Judith\nPrewitt", "image analysis", "Prewitt kernels:\nsmoothing plus\ndifferences", ORANGE, ORANGE_F),
        (1980, "Marr and\nHildreth", "MIT", "Edges as zero\ncrossings of the\nblurred Laplacian", PEN, "#fde8ec"),
        (1986, "John\nCanny", "MIT", "Three goals,\none optimal\nedge detector", PURPLE, PURPLE_F),
        (2015, "Xie\nand Tu", "UC San Diego", "Deep networks\nlearn edges from\nhuman drawings", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Every detector on this line is a hand-designed kernel, until the last. Chapter IV.4 shows that",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "a trained CNN's first layer rediscovers edge kernels on its own.", fontsize=12.5, color=INK)
    scribble(ax, 640, 670, "designed by hand, then learned", size=15, rotation=-2)
    save(fig, "edges_timeline.png")


def unicode_card():
    H = 640
    fig, ax = card(H, "Every character is a number, and UTF-8 stores the number in 1 to 4 bytes",
                   "Four characters from students' messages: an English letter, a French accent, Hindi, and the smiling-with-heart-eyes emoji")
    rows = [("character", "code point (its number)", "UTF-8 bytes", "bytes"),
            ("A", "U+0041 = 65", "41", "1"), ("é", "U+00E9 = 233", "C3 A9", "2"),
            ("अ", "U+0905 = 2,309", "E0 A4 85", "3"), ("emoji", "U+1F60D = 128,525", "F0 9F 98 8D", "4")]
    xs = [120, 380, 690, 920]
    cell(ax, 40, 100, 1020, 330, "", QUIET, "#fafafa")
    for i, r in enumerate(rows):
        for x, v in zip(xs, r):
            ax.text(x, 140 + i * 62, v, ha="center", va="center", fontsize=14 if i else 12,
                    fontweight="bold" if i == 0 else "normal",
                    family="monospace" if (i and x in (380, 690)) else None,
                    color=ORANGE if (i and x == 920) else INK)
    ax.text(40, 470, "ASCII (1963) gave 128 characters numbers 0 to 127, one byte each. Unicode gives every character in",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "every script a number; UTF-8 keeps ASCII as it was and uses more bytes for bigger numbers.",
            fontsize=12.3, color=INK)
    scribble(ax, 600, 550, "an emoji: 1 character, 4 bytes", size=15, rotation=-2)
    formula(fig, ax, 615, [("ord(\"é\") = ", INK), ("233", BLUE), ("    \"é\".encode(\"utf-8\") = ", INK),
                           ("b\"\\xc3\\xa9\"", ORANGE)], size=14)
    save(fig, "unicode_card.png")


def cleaning_card():
    H = 600
    fig, ax = card(H, "From messy text to clean tokens, one step at a time",
                   "One line of fest feedback, through the usual cleaning steps")
    steps = [("raw", "AMAZING fest!!! Loved the DJ <3 https://fest.in #fest2026", GREY_F, INK),
             ("lowercase", "amazing fest!!! loved the dj <3 https://fest.in #fest2026", BLUE_F, BLUE),
             ("regex: drop links,\nkeep words", "amazing fest loved the dj fest2026", GREEN_F, GREEN),
             ("tokens", "[amazing, fest, loved, the, dj, fest2026]", ORANGE_F, ORANGE),
             ("drop stop words", "[amazing, fest, loved, dj, fest2026]", PURPLE_F, PURPLE),
             ("lemmas", "[amazing, fest, love, dj, fest2026]", "#fde8ec", PEN)]
    for i, (name, text, fill, col) in enumerate(steps):
        y = 100 + i * 68
        cell(ax, 40, y, 210, 54, name, col, fill, size=12)
        ax.text(275, y + 27, text, va="center", fontsize=12.5, color=INK, family="monospace")
    scribble(ax, 700, 540, "every step throws something away", size=15, rotation=-2)
    save(fig, "cleaning_card.png")


def text_timeline():
    H = 720
    fig, ax = card(H, "How computers learned to store and clean words", "From 128 characters to every script on Earth")
    events = [
        (1963, "ASA (now\nANSI)", "standards", "ASCII: 128\ncharacters in\n7 bits", BLUE, BLUE_F),
        (1980, "Martin\nPorter", "Cambridge", "The Porter\nstemmer chops\nsuffixes by rules", GREEN, GREEN_F),
        (1991, "Unicode\nConsortium", "California", "Unicode 1.0:\none number per\ncharacter, 23 scripts",
         ORANGE, ORANGE_F),
        (1992, "Ken Thompson\nand Rob Pike", "Bell Labs", "UTF-8, sketched\non a diner\nplacemat", PEN, "#fde8ec"),
        (2001, "Steven Bird and\nEdward Loper", "Pennsylvania", "NLTK: a toolkit\nfor teaching\nlanguage processing",
         PURPLE, PURPLE_F),
        (2015, "Matthew\nHonnibal", "Explosion", "spaCy: fast,\nindustrial\ntext processing", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 340, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "Unicode 17.0 (2025) holds 159,801 characters in 172 scripts. Cleaning them into tokens is the first",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "step of every NLP system; Chapter VI.2 turns the tokens into numbers a model can use.", fontsize=12.5,
            color=INK)
    scribble(ax, 640, 670, "bytes -> characters -> tokens", size=15, rotation=-2)
    save(fig, "text_timeline.png")


def assistant_card():
    H = 640
    fig, ax = card(H, "A pretrained model continues text; an assistant answers",
                   "The same question, sent to two versions of one 135-million-parameter model")
    cell(ax, 40, 110, 1020, 60, "Question: When is the next parent-teacher meeting?", BLUE, BLUE_F, size=14)
    cell(ax, 40, 200, 490, 210, "", PEN, "#fde8ec")
    ax.text(60, 230, "base model (next-token predictor)", fontsize=13, color=PEN, fontweight="bold")
    for k, line in enumerate(["Answer: ...", "Question: When is the next", "sports day?", "Question: When is the next",
                              "annual function? ..."]):
        ax.text(60, 268 + k * 28, line, fontsize=12, color=INK, family="monospace")
    cell(ax, 570, 200, 490, 210, "", GREEN, GREEN_F)
    ax.text(590, 230, "assistant (after instruction tuning)", fontsize=13, color=GREEN, fontweight="bold")
    for k, line in enumerate(["Parent-teacher meetings are", "held on the second Saturday", "of every month, 9 am to",
                              "12 noon. <end of turn>"]):
        ax.text(590, 268 + k * 28, line, fontsize=12, color=INK, family="monospace")
    ax.text(40, 460, "The base model learned that a question on a web page is often followed by more questions, so it writes",
            fontsize=12.3, color=INK)
    ax.text(40, 486, "a list. Instruction tuning trains on conversations, so the most likely continuation becomes an answer",
            fontsize=12.3, color=INK)
    ax.text(40, 512, "that ends with a marker meaning \"my turn is over\".", fontsize=12.3, color=INK)
    scribble(ax, 640, 560, "same weights, new habits", size=15, rotation=-2)
    save(fig, "assistant_card.png")


def alignment_pipeline_card():
    H = 640
    fig, ax = card(H, "From predictor to assistant: the recipe behind chat models",
                   "InstructGPT (2022) used all three steps; many open models now replace steps 2 and 3 with DPO")
    steps = [("0. Pretrain", "predict the next token\non trillions of tokens\n(Chapter IX.1)", GREY_F, INK),
             ("1. SFT", "fine-tune on written\nconversations: prompt\nand ideal answer", BLUE_F, BLUE),
             ("2. Reward model", "people rank pairs of\nanswers; a model learns\nto score them", ORANGE_F, ORANGE),
             ("3. RL (PPO)", "raise the score, but\nstay close to the SFT\nmodel (a KL penalty)", GREEN_F, GREEN)]
    for i, (t, body, fill, col) in enumerate(steps):
        x = 40 + i * 262
        cell(ax, x, 110, 230, 210, "", col, fill)
        ax.text(x + 115, 145, t, ha="center", fontsize=15, fontweight="bold", color=col)
        ax.text(x + 115, 240, body, ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.4)
        if i < 3:
            ax.annotate("", xy=(x + 262, 215), xytext=(x + 232, 215),
                        arrowprops=dict(arrowstyle="-|>", color=QUIET, lw=1.8, mutation_scale=16))
    cell(ax, 564, 360, 492, 80, "DPO (2023): steps 2 and 3 in one loss,\ntrained directly on the ranked pairs", PURPLE,
         PURPLE_F, size=12.5)
    ax.annotate("", xy=(700, 345), xytext=(700, 360), arrowprops=dict(arrowstyle="-", color=PURPLE, lw=2))
    ax.text(40, 490, "Pretraining gives knowledge and language; SFT gives the shape of a helpful answer; preferences teach",
            fontsize=12.3, color=INK)
    ax.text(40, 516, "which of two possible answers people like better, things that are easier to judge than to write.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 570, "write, then rank, then optimise", size=15, rotation=-2)
    save(fig, "alignment_pipeline_card.png")


def alignment_timeline():
    H = 720
    fig, ax = card(H, "How next-token predictors became assistants", "Learning from what people prefer")
    events = [
        (2017, "Christiano\net al.", "OpenAI and\nDeepMind", "RL from human\npreferences, for\nrobots and games",
         BLUE, BLUE_F),
        (2020, "Stiennon\net al.", "OpenAI", "Human feedback\ntrains better\nsummaries", GREEN, GREEN_F),
        (2022, "Ouyang\net al.", "OpenAI", "InstructGPT:\nSFT, reward model\nand PPO", ORANGE, ORANGE_F),
        (2022, "ChatGPT", "OpenAI", "Released 30 Nov;\na million users\nin five days", PEN, "#fde8ec"),
        (2023, "Rafailov\net al.", "Stanford", "DPO: preferences\nwithout a reward\nmodel or RL", PURPLE,
         PURPLE_F),
        (2024, "Shao et al.;\nDeepSeek", "DeepSeek", "GRPO: RL with\nchecked answers\nfor reasoning", INK, GREY_F),
    ]
    ax.plot([60, 1040], [190, 190], color=RULE, lw=4)
    for i, (year, who, field, what, col, fill) in enumerate(events):
        x = 40 + i * 172
        cx = x + 80
        ax.scatter([cx], [190], s=160, color=col, zorder=3)
        ax.text(cx, 158, str(year), ha="center", fontsize=17, fontweight="bold", color=col)
        cell(ax, x, 222, 160, 320, "", col, fill)
        ax.text(cx, 272, who, ha="center", va="center", fontsize=11, fontweight="bold", color=INK, linespacing=1.15)
        ax.text(cx, 345, field, ha="center", va="center", fontsize=10.5, color=col, fontweight="bold", style="italic")
        ax.text(cx, 450, what, ha="center", va="center", fontsize=10.3, color=INK, linespacing=1.4)
    ax.text(40, 590, "The base models barely changed; what changed was the last, small stage of training. Chapter XII.1",
            fontsize=12.5, color=INK)
    ax.text(40, 616, "starts using such assistants through prompts, and Part XIII turns them into agents.", fontsize=12.5,
            color=INK)
    scribble(ax, 640, 670, "a little training, a new product", size=15, rotation=-2)
    save(fig, "alignment_timeline.png")


def prompt_anatomy_card():
    H = 700
    fig, ax = card(H, "The parts of a prompt", "What Shotty sent, and what Ms. Promptika sent, to the same model")
    cell(ax, 40, 105, 330, 110, "", PEN, "#fde8ec")
    ax.text(60, 135, "Shotty's prompt", fontsize=13, color=PEN, fontweight="bold")
    ax.text(60, 170, "What is this message?", fontsize=12, color=INK, family="monospace")
    ax.text(60, 196, "Two masala chai to table 4", fontsize=12, color=INK, family="monospace")
    parts = [("system", "role: who the model is and what job it does", "You sort messages sent to Byte Bites canteen.", BLUE, BLUE_F),
             ("labels", "the allowed answers, each defined", "order: asks for food or drink ... (4 lines)", ORANGE, ORANGE_F),
             ("examples", "a few solved cases (optional: few-shot)", "user: Lovely samosas! / assistant: praise", PURPLE, PURPLE_F),
             ("format", "exactly what to send back", "Reply with the label only.", GREEN, GREEN_F),
             ("user", "the input, kept apart from the instructions", "Two masala chai to table 4", QUIET, GREY_F)]
    for i, (name, what, ex, col, fill) in enumerate(parts):
        y = 105 + i * 78
        cell(ax, 420, y, 640, 66, "", col, fill)
        ax.text(440, y + 26, name, fontsize=13, color=col, fontweight="bold")
        ax.text(560, y + 26, what, fontsize=11.5, color=INK)
        ax.text(560, y + 50, ex, fontsize=11, color=QUIET, family="monospace")
    ax.text(40, 540, "Shotty's model wrote a friendly paragraph each time, which a program cannot read. Ms. Promptika's",
            fontsize=12.3, color=INK)
    ax.text(40, 566, "prompt says who is talking, what the choices mean, what a good answer looks like and what shape it",
            fontsize=12.3, color=INK)
    ax.text(40, 592, "must have. Same model, same message: the answer becomes one word from a fixed list.", fontsize=12.3, color=INK)
    scribble(ax, 640, 645, "the model only knows what the prompt tells it", size=15, rotation=-2)
    save(fig, "prompt_anatomy_card.png")


def chain_of_thought_card():
    H = 700
    fig, ax = card(H, "Chain of thought: room to work before answering",
                   "One bill, asked two ways. Each new token is computed from all the tokens before it")
    cell(ax, 40, 105, 1020, 60, "4 friends: 4 samosas, 6 veg puffs, 5 cold coffee; 20% off food; 10% service; split, round up",
         BLUE, BLUE_F, size=12.5)
    cell(ax, 40, 195, 490, 230, "", PEN, "#fde8ec")
    ax.text(60, 225, "\"Reply with the number only.\"", fontsize=13, color=PEN, fontweight="bold")
    ax.text(60, 275, "Answer: <a guess>", fontsize=18, color=INK, family="monospace")
    ax.text(60, 320, "the whole calculation must happen", fontsize=12, color=INK)
    ax.text(60, 346, "inside the few steps that produce", fontsize=12, color=INK)
    ax.text(60, 372, "the first digit", fontsize=12, color=INK)
    cell(ax, 570, 195, 490, 230, "", GREEN, GREEN_F)
    ax.text(590, 225, "\"Let's think step by step.\"", fontsize=13, color=GREEN, fontweight="bold")
    for k, line in enumerate(["food = 4x18 + 6x25 = 222", "after 20% off = 177.6", "drinks = 5x45 = 225",
                              "x 1.10 = 442.86; / 4 = 110.7", "Answer: 111"]):
        ax.text(590, 262 + k * 30, line, fontsize=12, color=INK, family="monospace")
    ax.text(40, 475, "Written steps act as scratch paper: every intermediate number becomes text the model can read back",
            fontsize=12.3, color=INK)
    ax.text(40, 501, "when it writes the next one. More tokens means more computation spent on the problem.",
            fontsize=12.3, color=INK)
    ax.text(40, 527, "Self-consistency asks several times, with some randomness, and keeps the answer most runs agree on.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 600, "show your working, then the answer", size=15, rotation=-2)
    save(fig, "chain_of_thought_card.png")


def temperature_card():
    H = 660
    fig, ax = card(H, "Temperature: how adventurous the next word is",
                   "The same five scores, turned into probabilities at three temperatures")
    words = ["samosa", "biscuit", "pakora", "rusk", "toast"]
    z = np.array([3.0, 2.0, 1.5, 0.8, 0.5])
    for j, (T, col) in enumerate([(0.3, BLUE), (1.0, GREEN), (2.0, ORANGE)]):
        p = np.exp(z / T) / np.exp(z / T).sum()
        x0 = 50 + j * 345
        ax.text(x0 + 150, 130, f"T = {T}", ha="center", fontsize=15, fontweight="bold", color=col)
        for i, (w, pi) in enumerate(zip(words, p)):
            y = 160 + i * 52
            ax.add_patch(plt.Rectangle((x0 + 80, y), 220 * pi, 34, color=col, alpha=0.75))
            ax.text(x0 + 72, y + 22, w, ha="right", fontsize=11.5, color=INK)
            ax.text(x0 + 86 + 220 * pi, y + 22, f"{pi:.2f}", fontsize=11, color=INK)
    ax.text(40, 470, "The model gives each possible next token a score. Dividing the scores by T before the softmax",
            fontsize=12.3, color=INK)
    ax.text(40, 496, "sharpens the distribution (T below 1) or flattens it (T above 1). At T = 0 the top token always wins.",
            fontsize=12.3, color=INK)
    ax.text(40, 522, "Low T for labels and sums; higher T for brainstorming and for self-consistency's varied tries.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 590, "same scores, different dice", size=15, rotation=-2)
    save(fig, "temperature_card.png")


def prompting_timeline():
    H = 720
    fig, ax = card(H, "How asking became a skill", "From few-shot prompts to models that think before answering")
    events = [
        ("2020", "Brown\net al.", "OpenAI", "GPT-3: tasks\nfrom a few\nexamples", BLUE, BLUE_F),
        ("Jan 2022", "Wei\net al.", "Google", "Chain of thought:\nworked examples\nwith reasoning", GREEN, GREEN_F),
        ("Mar 2022", "Wang\net al.", "Google", "Self-consistency:\nsample many chains,\ntake the majority", GREEN, GREEN_F),
        ("May 2022", "Kojima\net al.", "Tokyo, Google", "\"Let's think step\nby step\": no\nexamples needed", ORANGE, ORANGE_F),
        ("Feb 2023", "Bing\nChat", "Microsoft", "Prompt injection\nreveals the hidden\nsystem prompt", PEN, "#fde8ec"),
        ("Oct 2023", "Khattab\net al.", "Stanford", "DSPy: prompts\nwritten and tuned\nby a program", PURPLE, PURPLE_F),
        ("Sep 2024", "o1", "OpenAI", "Trained to write\nits own chain of\nthought first", BLUE, BLUE_F)]
    ax.plot([60, 1040], [300, 300], color=QUIET, lw=2)
    for i, (yr, who, org, what, col, fill) in enumerate(events):
        x = 80 + i * 157
        ax.plot([x], [300], "o", color=col, ms=11)
        ax.text(x, 270, yr, ha="center", fontsize=12.5, fontweight="bold", color=col)
        ax.text(x, 190, who, ha="center", va="center", fontsize=11.5, color=INK, fontweight="bold")
        ax.text(x, 240, org, ha="center", va="center", fontsize=10, color=QUIET)
        cell(ax, x - 74, 330, 148, 120, "", col, fill)
        ax.text(x, 390, what, ha="center", va="center", fontsize=10.2, color=INK, linespacing=1.35)
    ax.text(40, 510, "Each step answered a failure of the one before: few-shot prompts could not do arithmetic, single",
            fontsize=12.3, color=INK)
    ax.text(40, 536, "chains of thought made slips, hand-written prompts were fragile, and text in the prompt could be",
            fontsize=12.3, color=INK)
    ax.text(40, 562, "turned against its writer. Newer models build some of these tricks into training.", fontsize=12.3, color=INK)
    scribble(ax, 640, 630, "the prompt is the program", size=15, rotation=-2)
    save(fig, "prompting_timeline.png")


def names_card():
    H = 620
    fig, ax = card(H, "Names are labels, not boxes", "Two names can point at one list, and a change through one shows through both")
    ax.text(40, 128, "b = a", fontsize=14, color=INK, family="monospace", fontweight="bold")
    cell(ax, 60, 160, 90, 50, "a", BLUE, BLUE_F, size=15)
    cell(ax, 60, 250, 90, 50, "b", BLUE, BLUE_F, size=15)
    cell(ax, 300, 195, 200, 70, "[80, 90, 70]", GREEN, GREEN_F, size=15)
    for y in (185, 275):
        ax.annotate("", xy=(300, 230), xytext=(150, y), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8))
    ax.text(300, 300, "one list object", fontsize=11.5, color=QUIET)
    ax.text(590, 128, "c = a.copy()", fontsize=14, color=INK, family="monospace", fontweight="bold")
    cell(ax, 610, 160, 90, 50, "a", BLUE, BLUE_F, size=15)
    cell(ax, 610, 250, 90, 50, "c", PURPLE, PURPLE_F, size=15)
    cell(ax, 850, 150, 200, 60, "[80, 90, 70]", GREEN, GREEN_F, size=15)
    cell(ax, 850, 245, 200, 60, "[80, 90]", PURPLE, PURPLE_F, size=15)
    ax.annotate("", xy=(850, 180), xytext=(700, 185), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8))
    ax.annotate("", xy=(850, 275), xytext=(700, 275), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8))
    ax.text(850, 330, "two separate objects", fontsize=11.5, color=QUIET)
    ax.text(40, 410, "Assignment never copies. b = a gives the same list a second name, so b.append(70) changes what a",
            fontsize=12.3, color=INK)
    ax.text(40, 436, "shows too. A copy is a new object: after c = a.copy(), appending to a leaves c alone. Numbers and",
            fontsize=12.3, color=INK)
    ax.text(40, 462, "strings cannot be changed in place, so the surprise comes from mutable objects: lists, dicts, sets.",
            fontsize=12.3, color=INK)
    scribble(ax, 600, 545, "same id() means same object", size=15, rotation=-2)
    save(fig, "names_card.png")


def float_card():
    H = 640
    fig, ax = card(H, "Why 0.1 + 0.2 is not 0.3", "A float stores the nearest binary fraction, not the decimal you typed")
    rows = [("0.1", "0.1000000000000000055511151231257827...", BLUE, BLUE_F),
            ("0.2", "0.2000000000000000111022302462515654...", BLUE, BLUE_F),
            ("0.1 + 0.2", "0.3000000000000000444089209850062616...", PEN, "#fde8ec"),
            ("0.3", "0.2999999999999999888977697537484345...", GREEN, GREEN_F)]
    ax.text(40, 128, "you type", fontsize=12.5, color=QUIET)
    ax.text(300, 128, "the float actually stored (exact value)", fontsize=12.5, color=QUIET)
    for i, (typed, stored, col, fill) in enumerate(rows):
        y = 150 + i * 62
        cell(ax, 40, y, 220, 48, typed, col, fill, size=14)
        ax.text(300, y + 26, stored, fontsize=13.5, color=INK, family="monospace", va="center")
    ax.text(40, 440, "1/10 has no finite binary expansion (0.000110011001100...), just as 1/3 has none in decimal. Each",
            fontsize=12.3, color=INK)
    ax.text(40, 466, "float keeps 53 significant binary digits, so 0.1 and 0.2 are both a hair too big and their sum lands",
            fontsize=12.3, color=INK)
    ax.text(40, 492, "one step above the float for 0.3. Compare floats with math.isclose, never with ==.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 565, "close enough is the right test", size=15, rotation=-2)
    save(fig, "float_card.png")


def join_card():
    H = 700
    fig, ax = card(H, "How a JOIN matches rows", "Each loan looks up its student by student_id; LEFT JOIN keeps students with no match")
    students = [("1", "Meera"), ("2", "Arjun"), ("5", "Kiran")]
    loans = [("1", "Godaan", "4"), ("2", "Sapiens", "12"), ("1", "Sapiens", "0")]
    ax.text(40, 120, "students", fontsize=13, color=BLUE, fontweight="bold")
    ax.text(40, 145, "student_id  name", fontsize=11.5, color=QUIET, family="monospace")
    for i, (sid, name) in enumerate(students):
        cell(ax, 40, 160 + i * 56, 230, 44, f"{sid}   {name}", BLUE, BLUE_F, size=13)
    ax.text(420, 120, "loans", fontsize=13, color=GREEN, fontweight="bold")
    ax.text(420, 145, "student_id  title     days", fontsize=11.5, color=QUIET, family="monospace")
    for i, (sid, title, days) in enumerate(loans):
        cell(ax, 420, 160 + i * 56, 290, 44, f"{sid}   {title}   {days}", GREEN, GREEN_F, size=13)
    links = [(0, 0), (1, 1), (0, 2)]
    for s_i, l_i in links:
        ax.annotate("", xy=(420, 182 + l_i * 56), xytext=(270, 182 + s_i * 56),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5))
    ax.text(800, 120, "LEFT JOIN result", fontsize=13, color=PURPLE, fontweight="bold")
    rows = ["Meera  Godaan   4", "Meera  Sapiens  0", "Arjun  Sapiens  12", "Kiran  NULL     NULL"]
    for i, r in enumerate(rows):
        col, fill = (PEN, "#fde8ec") if "NULL" in r else (PURPLE, PURPLE_F)
        cell(ax, 800, 160 + i * 56, 260, 44, r, col, fill, size=12)
    ax.text(40, 440, "A JOIN pairs every row of one table with the rows of the other whose key matches. Meera has two",
            fontsize=12.3, color=INK)
    ax.text(40, 466, "loans, so she appears twice. Kiran has none: an INNER JOIN drops her, a LEFT JOIN keeps her and",
            fontsize=12.3, color=INK)
    ax.text(40, 492, "fills the loan columns with NULL. Counting with COUNT(*) would then count her as one loan.",
            fontsize=12.3, color=INK)
    scribble(ax, 560, 600, "COUNT(column) skips the NULLs", size=15, rotation=-2)
    save(fig, "join_card.png")


def structured_output_card():
    H = 700
    fig, ax = card(H, "From a message to a ticket", "The same order, asked for three ways")
    cell(ax, 40, 105, 1020, 50, "\"Do chai aur ek samosa, table 10\"", BLUE, BLUE_F, size=13)
    cols = [("\"Reply in JSON\"", "```json\n{\"order\": [\n  {\"name\": \"chai\",\n   \"quantity\": 2}, ...\n```",
             "fences, own key names,\n\"chai\" not on the menu", PEN, "#fde8ec"),
            ("JSON mode", "{\"items\": [\n  {\"item\": \"chai\",\n   \"count\": 2}, ...],\n \"table\": \"10\"}",
             "valid JSON,\nbut any shape", ORANGE, ORANGE_F),
            ("strict schema", "{\"items\": [\n  {\"item\": \"masala chai\",\n   \"qty\": 2}, ...],\n \"table\": 10,\n \"takeaway\": false}",
             "always the shape\nthe program expects", GREEN, GREEN_F)]
    for i, (head, body, verdict, col, fill) in enumerate(cols):
        x = 40 + i * 345
        cell(ax, x, 185, 330, 275, "", col, fill)
        ax.text(x + 18, 215, head, fontsize=13.5, color=col, fontweight="bold")
        ax.text(x + 18, 245, body, fontsize=11, color=INK, family="monospace", va="top", linespacing=1.4)
        ax.text(x + 18, 400, verdict, fontsize=11.5, color=INK, va="top", linespacing=1.3)
    ax.text(40, 495, "A program cannot read a paragraph, and it cannot guess that \"quantity\" means \"qty\". A schema writes",
            fontsize=12.3, color=INK)
    ax.text(40, 521, "down the exact keys, types and allowed values; strict mode makes every reply match it. The shape is",
            fontsize=12.3, color=INK)
    ax.text(40, 547, "then guaranteed. Whether the numbers inside are right still has to be measured.", fontsize=12.3,
            color=INK)
    scribble(ax, 640, 625, "same shape, every single time", size=15, rotation=-2)
    save(fig, "structured_output_card.png")


def constrained_decoding_card():
    H = 680
    fig, ax = card(H, "Constrained decoding: only allowed tokens survive",
                   "Before each pick, tokens that would break the format get probability zero")
    toks = [("Sorry", 0.31, False), ("I", 0.22, False), ("order", 0.18, True), ("The", 0.12, False),
            ("comp", 0.09, True), ("question", 0.05, True), ("pr", 0.03, True)]
    ax.text(150, 125, "model's next-token probabilities", ha="center", fontsize=12.5, color=INK, fontweight="bold")
    ax.text(820, 125, "after the mask, renormalised", ha="center", fontsize=12.5, color=INK, fontweight="bold")
    allowed_total = sum(p for _, p, a in toks if a)
    for i, (w, p, ok) in enumerate(toks):
        y = 150 + i * 46
        ax.text(110, y + 22, w, ha="right", fontsize=12, color=INK, family="monospace")
        ax.add_patch(plt.Rectangle((120, y + 4), 600 * p, 28, color=GREEN if ok else PEN, alpha=0.75))
        ax.text(126 + 600 * p, y + 23, f"{p:.2f}", fontsize=10.5, color=INK)
        if ok:
            q = p / allowed_total
            ax.text(690, y + 22, w, ha="right", fontsize=12, color=INK, family="monospace")
            ax.add_patch(plt.Rectangle((700, y + 4), 300 * q, 28, color=GREEN, alpha=0.75))
            ax.text(706 + 300 * q, y + 23, f"{q:.2f}", fontsize=10.5, color=INK)
        else:
            ax.text(690, y + 22, w, ha="right", fontsize=12, color=QUIET, family="monospace")
            ax.text(700, y + 22, "0  (masked)", fontsize=10.5, color=QUIET)
    ax.text(40, 500, "Allowed means: this token can still begin or continue one of the valid replies (here, one of the",
            fontsize=12.3, color=INK)
    ax.text(40, 526, "four labels). Dividing by the allowed total keeps their order and makes them sum to 1. Nothing",
            fontsize=12.3, color=INK)
    ax.text(40, 552, "outside the format can ever be written, but the model can still pick the wrong valid answer.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 615, "the format is enforced, not requested", size=15, rotation=-2)
    save(fig, "constrained_decoding_card.png")


def function_calling_card():
    H = 700
    fig, ax = card(H, "The function calling loop", "The model asks; the program decides and runs")
    boxes = [(40, 120, "student", "\"Is there any poha left?\"", BLUE, BLUE_F),
             (380, 120, "model", "tool_calls:\ncheck_stock({\"item\": \"poha\"})", PURPLE, PURPLE_F),
             (720, 120, "program", "checks the arguments,\nruns check_stock: left = 0", GREEN, GREEN_F),
             (720, 330, "tool message", "{\"item\": \"poha\", \"left\": 0}", ORANGE, ORANGE_F),
             (380, 330, "model", "\"Sorry, poha is finished\nfor today.\"", PURPLE, PURPLE_F),
             (40, 330, "student", "reads the answer", BLUE, BLUE_F)]
    for x, y, head, body, col, fill in boxes:
        cell(ax, x, y, 300, 130, "", col, fill)
        ax.text(x + 16, y + 30, head, fontsize=13, color=col, fontweight="bold")
        ax.text(x + 16, y + 62, body, fontsize=11.3, color=INK, family="monospace", va="top", linespacing=1.35)
    arrows = [((340, 185), (380, 185)), ((680, 185), (720, 185)), ((870, 250), (870, 330)),
              ((720, 395), (680, 395)), ((380, 395), (340, 395))]
    for (x1, y1), (x2, y2) in arrows:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8))
    ax.text(40, 515, "The model never touches the stock list. It writes a request in a fixed JSON shape; the program",
            fontsize=12.3, color=INK)
    ax.text(40, 541, "validates it, runs the real function and sends the result back. The loop repeats until the model",
            fontsize=12.3, color=INK)
    ax.text(40, 567, "answers in text, or the program stops it.", fontsize=12.3, color=INK)
    scribble(ax, 640, 635, "the program holds the keys", size=15, rotation=-2)
    save(fig, "function_calling_card.png")


def structured_timeline():
    H = 720
    fig, ax = card(H, "From prose to programs", "How models learned to fill forms and ask for functions")
    events = [
        ("Feb 2023", "Schick\net al.", "Meta", "Toolformer: a model\nlabels its own text\nwith tool calls", BLUE, BLUE_F),
        ("May 2023", "Patil\net al.", "Berkeley", "Gorilla: correct\ncalls to thousands\nof APIs", BLUE, BLUE_F),
        ("Jun 2023", "Function\ncalling", "OpenAI", "Models return a\nfunction name and\nJSON arguments", GREEN, GREEN_F),
        ("Jul 2023", "Willard,\nLouf", "Outlines", "Grammar-constrained\ndecoding at\nalmost no cost", PURPLE, PURPLE_F),
        ("Nov 2023", "JSON\nmode", "OpenAI", "Always valid\nJSON, any\nshape", ORANGE, ORANGE_F),
        ("Aug 2024", "Structured\nOutputs", "OpenAI", "Replies match the\ngiven schema:\n100% on their test", GREEN, GREEN_F),
        ("Aug 2024", "Tam\net al.", "Appier, NTU", "Strict formats\ncan cost\nreasoning", PEN, "#fde8ec")]
    ax.plot([60, 1040], [300, 300], color=QUIET, lw=2)
    for i, (yr, who, org, what, col, fill) in enumerate(events):
        x = 78 + i * 152
        ax.plot([x], [300], "o", color=col, ms=11)
        ax.text(x, 270, yr, ha="center", fontsize=12.5, fontweight="bold", color=col)
        ax.text(x, 190, who, ha="center", va="center", fontsize=11.5, color=INK, fontweight="bold")
        ax.text(x, 240, org, ha="center", va="center", fontsize=10, color=QUIET)
        cell(ax, x - 74, 330, 148, 120, "", col, fill)
        ax.text(x, 390, what, ha="center", va="center", fontsize=10.2, color=INK, linespacing=1.35)
    ax.text(40, 510, "Research taught models to call tools; providers turned it into an API; constrained decoding turned",
            fontsize=12.3, color=INK)
    ax.text(40, 536, "\"usually the right shape\" into \"always the right shape\". The open question moved from the shape",
            fontsize=12.3, color=INK)
    ax.text(40, 562, "of an answer to whether its content is right, and whether the call should run at all.",
            fontsize=12.3, color=INK)
    scribble(ax, 640, 630, "first the form, then the function", size=15, rotation=-2)
    save(fig, "structured_timeline.png")


if __name__ == "__main__":
    vector_two_views()
    norms_grid()
    unit_vector()
    dot_product_bill()
    cosine_angles()
    word_count_vectors()
    matmul_rows_meet_columns()
    transpose_flip()
    matrix_transforms()
    inverse_bills()
    determinant_area()
    rank_redundant()
    low_rank_table()
    lora_params()
    which_file()
    red_pen_review()
    eigen_directions()
    data_spread()
    svd_steps()
    rank1_layers()
    slope_tangent()
    gradient_map()
    chain_gears()
    backprop_graph()
    backprop_timeline()
    prob_counting()
    conditional_table()
    bayes_tree()
    bayes_timeline()
    surprise_bits()
    entropy_bars()
    cross_entropy_curve()
    kl_two_dists()
    info_timeline()
    lr_three()
    momentum_valley()
    adam_recipe()
    optim_timeline()
    dataframe_anatomy()
    groupby_split_apply()
    sklearn_api()
    pydata_timeline()
    knn_vote()
    feature_scaling()
    split_three()
    overfit_poly()
    kfold_card()
    least_squares_card()
    regression_timeline()
    sigmoid_squash()
    log_loss_card()
    logistic_timeline()
    mean_median_card()
    anscombe_card()
    stats_timeline()
    ci_card()
    testing_timeline()
    bayes_update_card()
    distribution_zoo()
    bayes_history_timeline()
    penalty_shapes()
    bias_variance_card()
    regularisation_timeline()
    confusion_card()
    threshold_card()
    metrics_timeline()
    tree_rule_card()
    impurity_card()
    trees_timeline()
    forest_vote_card()
    boosting_card()
    ensembles_timeline()
    xgboost_card()
    svm_margin_card()
    kernel_card()
    svm_timeline()
    kmeans_card()
    linkage_card()
    dbscan_card()
    pca_card()
    unsupervised_timeline()
    missing_types_card()
    imputers_card()
    missing_timeline()
    encodings_card()
    dummy_trap_card()
    encoding_timeline()
    scalers_card()
    skew_card()
    cyclic_card()
    transform_timeline()
    next_token_card()
    bigram_card()
    lm_timeline()
    neuron_card()
    xor_card()
    neuron_timeline()
    conv_card()
    shift_card()
    vision_timeline()
    bow_card()
    tfidf_card()
    nlp_timeline()
    generative_card()
    em_card()
    genai_timeline()
    patch_card()
    attention_card()
    vit_timeline()
    pixel_card()
    rgb_card()
    image_timeline()
    edge_card()
    kernels_card()
    edges_timeline()
    unicode_card()
    cleaning_card()
    text_timeline()
    assistant_card()
    alignment_pipeline_card()
    alignment_timeline()
    prompt_anatomy_card()
    chain_of_thought_card()
    temperature_card()
    prompting_timeline()
    structured_output_card()
    constrained_decoding_card()
    function_calling_card()
    structured_timeline()
    names_card()
    float_card()
    join_card()
