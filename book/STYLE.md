# House style for notebooks and the book

Every chapter is written once, in its notebook. The same Markdown must look good in Jupyter, VS Code
and GitHub, and is turned into designed panels in the printed book. These markers are the only way
to create boxes: start a blockquote with the emoji and the bold label shown.

| Marker (first line of a blockquote) | Purpose | Book design |
| --- | --- | --- |
| `> 📖 **Story**` | Opening scene. Dialogue lines are written `**Name:** words` | Comic-style speech bubbles with initials |
| `> 🎯 **You will learn**` | Chapter goals, as a numbered list | Checklist panel on the chapter opener |
| `> 💡 **Hint:**` | A helpful shortcut or memory aid | Yellow panel |
| `> 🧠 **Remember:**` | The one idea to keep | Purple key-idea panel |
| `> ⚠️ **Watch out:**` | A common mistake or trap | Orange warning panel |
| `> ✍️ **Try it:**` | A 1-minute exercise; the answer follows `*Answer:*` | Green panel, answer printed upside-down style at the end |
| `> ✏️ text` | A teacher's handwritten note | Red handwriting in the margin |
| `> 🔗 **Connects to:**` | Where this idea returns later in the book | Blue link panel |
| `> 🕰️ **Why it came:**` | Who built it, what they were stuck on, and the hurdles on the way. Every chapter has one, near "What broke" | Old-paper panel in a serif font |
| `> ✍️ **Derivation: title**` | Every formula is derived, step by step, before it is used. Numbered steps, each with one line of maths and a short reason in *italics* (shown as red pen) | Lined notebook paper in handwriting |
| `> 🎉 **Fun fact:**` | A true, checkable surprise about the topic. Every chapter has at least one | Pink confetti panel |
| `> 🔬 **Research frontier:**` | Where the idea is still moving: recent papers with links, open problems, how large companies do it at scale. Every chapter has one, before the Myth buster | Dark navy panel |
| `> ❌ **Myth:**` then `> ✅ **Fact:**` | Myth buster | Two-column myth and fact panel |
| `> 🤔 **Think**` | Open questions with no single answer, as a numbered list | Confused cartoon with a thought cloud |
| `> 🎤 **Interview**` | List items `**Q:** ...`, `**A:** ...`, `**Find it:** ...` on separate lines | One card per question: confused cartoon asks, lightbulb cartoon answers, a pointer to the section |
| `> ⚡ **Revision sheet**` | The whole chapter on one page | Full-page revision card |

Step headings inside a concept are always, in this order and with these emoji:
`### 👀 See it`, `### 🗣️ In plain words`, `### ✍️ By hand`, `### 🧮 The formula`, `### 💻 Code`.

Section headings: `## 1. 💥 What broke: ...` for the opening problem, `## ⏭️ What broke next` for the bridge.

Rules:

1. A picture with real numbers comes before any symbol.
2. Every formula is followed by a list of its symbols with their ranges.
3. At most one handwritten note per section, so it stays special.
4. No em dashes anywhere. Use commas, parentheses or a new sentence.
5. Every number in the text must match a code output in the same notebook.

Interview answers are written the way a well-prepared candidate would say them aloud: first person where natural,
short sentences, one concrete example or number, no lists inside an answer. Every answer ends with **Find it:**,
naming the section, card or Going deeper part that teaches it.

## Every chapter must have

A calm 🌅 Opening, a 📖 Story with a real problem and an emotional turn, 🎯 goals, 💥 What broke, a 🕰️ Why it came box
(who, what they were stuck on, the hurdles), at least one 🎉 Fun fact, picture cards before formulas, a ✍️ Derivation for every formula (derived, never just stated), a 🔬 Research
frontier box, a Myth buster, a ⚡ Revision sheet, 🤔 Think questions, a 🎤 Interview corner with Find it pointers, and
⏭️ What broke next. When an idea has a dramatic origin (as backpropagation does), give it a full "The story behind"
section with a timeline card and a small code demo of the problem that was stuck. Every fact must be checked against a
source before it goes in.


## Basics first, one step at a time

Every Part starts from what a beginner already knows and climbs one step per chapter; nothing advanced appears before
its groundwork. Vision starts with what an image is (pixels, greyscale and colour), then edges and filters, then
convolution, then each generation of CNNs (LeNet, AlexNet, VGG, ResNet, YOLO, U-Net), and only after the transformer
itself does it reach vision transformers. Text starts with characters and cleaning before bags of words. If a chapter
needs an idea that has not been taught, the fix is a new chapter before it, not a shortcut inside it. This is what
gives "What broke next" its meaning.

## Stories, names and examples: a new cast every chapter

Every chapter has its **own** setting and cast; no character carries over from one chapter to the next, so no two
stories feel the same. Characters get **pun names** tied to the chapter's idea (Percy Ptron the perceptron intern,
Inspector Kernel, Professor Perplexity, Greedy Gary who always takes the top choice). The setting changes too: a
hackathon committee, a post office, a school drama club, a college fest hotline. The pun should help the reader
remember the idea, never replace an explanation. The worked examples and the main dataset should differ from chapter
to chapter as well. The one exception is Part II, which follows the placement dataset on purpose; its chapters vary
the characters and situations and may add a second, lighter dataset for examples and exercises. Older chapters
written with the recurring cast (Kabir, Ananya, Mrs. Kaur) are being refreshed to this rule.

## Statistics check box

`> 📏 **Statistics check:**` follows any comparison of models or groups in Part II onward: give the 95% interval, use a paired test when the same examples are scored twice, and point to Chapter I.9.

## First use of a term or tool

No student should meet a word or a function that the book has not explained. `book/glossary_terms.json` lists every
technical term and tool with its home chapter, and `tools/check_first_use.py` (run in CI) enforces three rules:

1. **Used before its home:** give a forward pointer in the same chapter, for example "stratified splitting (Chapter
   II.2 explains it)". The notebook builder also adds a `> 🔖 **Looking ahead:**` box above the first code cell that
   borrows a later tool.
2. **Used after its home:** a technique or tool reused in code is named with its chapter, and the builder adds a
   `> 🧰 **Tools from earlier chapters:**` box above the first code cell.
3. **At its home:** intuition in plain words first, then a small example worked by hand, then the code. A term is never
   only named.

Add a new term to the glossary in the chapter that teaches it.


## Credits and thanks

Chapters and code never thank anyone. Teachers, courses and data providers are thanked only in the README's
Acknowledgements and the book's Acknowledgements page (`book/frontmatter/04_acknowledgements.md`). Inside chapters,
sources appear only as citations: papers in the paper corner and references, datasets with their licence.

## Depth and references (every chapter, from December 2026)

A chapter is a textbook chapter, not a set of notes around code. For every idea:

1. **Explain it properly.** Several paragraphs: the intuition, why it works, what it assumes, and where it fails.
   A reader who skips the code should still understand the idea.
2. **Work a small example by hand** before the code: small numbers, every step shown, so the code's output can be
   predicted.
3. **Read the output.** After each code cell that prints or plots something, a short paragraph says what the
   output shows, which numbers matter and why they came out that way.
4. **Common mistakes.** Each main idea ends with a short "⚠️ Common mistakes" box: where students usually go wrong.
5. **Justify claims with references.** Every statement about the world that this notebook does not itself measure
   (a date, who showed what, a number from a paper, a claim about how a product works, a court case) carries a
   numbered citation such as [3]. Each chapter ends with a **References** section listing those numbers with
   authors, title, venue, year and a link (arXiv, DOI, official page). Numbers measured in the notebook need no
   citation: say that they were measured here. Every reference is checked against its source before it is used,
   and every chapter's references are also merged into `book/backmatter/references.md`.

## Tested with, and how to update (every chapter)

Just before **References**, every chapter has a section **🧪 Tested with, and how to update**:

1. A code cell calling `bookkit.tested.tested_with(packages=[...], models=[...])`. Its output records the date the
   notebook was last run, the Python version, the operating system, and the version of every package and model the
   chapter depends on. Because it is output, not text, it is always true for the saved run.
2. A short **"When things change"** box naming what in this chapter is most likely to go out of date (a model name,
   an API parameter, a licence, an installer link, a library function) and how a reader can update it: which line to
   change, what to rerun, and which numbers in the prose will then need checking.

Chapters on fast-moving topics (LLM APIs, agents, cloud) also say at the top: "Last checked: <month year>".

## Portfolio project (every Part)

Each Part ends with a **portfolio project** chapter: one project that uses the whole Part, built the way a job
would expect (a repository with an environment file, tests, a README with results, and where it fits, a deployed
demo). It states what to build, the minimum that counts as done, stretch goals, how to present it on a CV and in an
interview, and how it will be judged. The aim of the book is a reader who can show work, not only one who has read.

## Releases and review

The book is released in versions (v0.1, v0.2, ...). A Part is marked *reviewed* only after at least one outside
reader (a teacher, an engineer, or a student who worked through it) has checked it and their fixes are in. Its
review status is shown in `book/CONTENTS.md`.
