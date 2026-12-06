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
    save(fig, "matmul_rows_meet_columns.png")


if __name__ == "__main__":
    vector_two_views()
    norms_grid()
    unit_vector()
    dot_product_bill()
    cosine_angles()
    word_count_vectors()
    matmul_rows_meet_columns()
