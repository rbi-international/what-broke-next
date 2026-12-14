"""Check that no term is used before the chapter that teaches it.

Rule (book/STYLE.md, "First use of a term or tool"):
  * Before its home chapter, a term needs a pointer earlier in the same
    chapter ("Chapter II.2", or "Part II" for a later part).
  * After its home chapter, a chapter that uses a technique or tool (not
    basic vocabulary) must name the home chapter at least once.
Run: python tools/check_first_use.py   (exit code 1 if anything is flagged)
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TERMS = json.loads((ROOT / "book" / "glossary_terms.json").read_text(encoding="utf-8"))


NUMERALS = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI".split()
ROMAN = {r: i + 1 for i, r in enumerate(NUMERALS)}
PARTS = [
    ("part01-maths", "I"),
    ("part02-classical-ml", "II"),
    ("part03-neural-networks", "III"),
    ("part04-deep-vision", "IV"),
    ("part06-classic-nlp", "VI"),
    ("part08-transformers", "VIII"),
    ("part09-llms", "IX"),
    ("part10-generative-ai", "X"),
    ("part12-llm-apps", "XII"),
]


def chapters():
    out = []
    for part, roman in PARTS:
        for f in sorted((ROOT / part).glob("*.ipynb")):
            out.append((f"{roman}.{int(f.name[:2])}", f))
    return out


def key(ch):
    roman, n = ch.split(".")
    return (ROMAN[roman], int(n))


def strip_attachments(src):
    return re.sub(r"!\[[^\]]*\]\(attachment:[^)]*\)", "", src)


def main():
    problems = []
    chs = chapters()
    for name, pattern, home, _, needs_backref in TERMS:
        rx = re.compile(pattern, re.I)
        listed = r"(?:[\w.]+(?:,|\s+and|\s+to)\s+)*"
        home_ref = re.compile(rf"Chapters?\s+{listed}{re.escape(home)}\b")
        part_ref = re.compile(rf"\bPart {home.split('.')[0]}\b")
        for ch, f in chs:
            if ch == home:
                continue
            cells = json.loads(f.read_text(encoding="utf-8"))["cells"]
            texts = [strip_attachments("".join(c["source"])) for c in cells]
            uses = [i for i, t in enumerate(texts)
                    if rx.search(t) and not t.startswith("## Contents")]
            if not uses:
                continue
            if key(ch) < key(home):
                for i in uses:
                    # a pointer anywhere earlier in the chapter counts
                    window = " ".join(texts[: i + 1])
                    # "Part II" counts only as a pointer from another part
                    other_part = ch.split(".")[0] != home.split(".")[0]
                    by_part = other_part and part_ref.search(window)
                    pointed = home_ref.search(window) or by_part
                    if not pointed:
                        problems.append(
                            f"{ch}: '{name}' in cell {i} before {home}, no pointer"
                        )
            elif needs_backref:
                # from another part, naming the part is enough ("Part VIII builds it")
                other_part = ch.split(".")[0] != home.split(".")[0]
                hits = [home_ref.search(t) or (other_part and part_ref.search(t))
                        for t in texts]
                if not any(hits):
                    problems.append(
                        f"{ch}: uses '{name}' (cell {uses[0]}), no pointer to {home}"
                    )
    for p in sorted(set(problems)):
        print(p)
    print(f"\n{len(set(problems))} issue(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
