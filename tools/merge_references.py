"""Add every chapter's References section to book/backmatter/references.md.

A chapter's references are the numbered lines under a "## References" heading in
its notebook. An entry is added to the back matter only if its link (or arXiv
number) is not there yet, so running this twice changes nothing.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACK = ROOT / "book" / "backmatter" / "references.md"


def chapter_references(path):
    for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
        text = "".join(cell["source"])
        if cell["cell_type"] == "markdown" and "## References" in text:
            block = text.split("## References", 1)[1]
            found = re.finditer(r"^\d+\.\s+(.+)$", block, re.M)
            return [m.group(1).strip() for m in found]
    return []


def key(entry):
    m = re.search(r"arXiv[:.](\d{4}\.\d{4,5})", entry)
    m = m or re.search(r"abs/(\d{4}\.\d{4,5})", entry)
    if m:
        return "arxiv:" + m.group(1)
    m = re.search(r"https?://\S+", entry)
    return m.group(0).rstrip("/.").lower() if m else entry.lower()


def main():
    back = BACK.read_text(encoding="utf-8").rstrip("\n")
    known = {key(line) for line in back.splitlines()}
    n = max(int(x) for x in re.findall(r"^(\d+)\.", back, re.M))
    added = 0
    for nb in sorted(ROOT.glob("part*/*.ipynb")):
        for entry in chapter_references(nb):
            if key(entry) not in known:
                n += 1
                back += f"\n{n}. {entry}"
                known.add(key(entry))
                added += 1
    BACK.write_text(back + "\n", encoding="utf-8")
    print(f"added {added} references; the back matter now lists {n}")


if __name__ == "__main__":
    main()
