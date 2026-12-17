<div align="center">

<a href="https://rbi-international.github.io/what-broke-next/"><img src="assets/readme/banner.png" alt="What Broke Next: From Patterns to Agents" width="100%"></a>

**A free, runnable path from zero to an AI engineering job: Machine Learning, NLP, Generative AI and Agentic AI,
problem-first and picture-first, with a portfolio project at the end of every Part.**

<a href="https://rbi-international.github.io/what-broke-next/"><img src="https://img.shields.io/badge/📖%20Read%20the%20book%20online-4338ca?style=for-the-badge" alt="Read the book online"></a>

[![Check notebooks](https://github.com/rbi-international/what-broke-next/actions/workflows/notebooks.yml/badge.svg)](https://github.com/rbi-international/what-broke-next/actions/workflows/notebooks.yml)
[![Publish the online book](https://github.com/rbi-international/what-broke-next/actions/workflows/pages.yml/badge.svg)](https://github.com/rbi-international/what-broke-next/actions/workflows/pages.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Code licence](https://img.shields.io/badge/code-MIT-green)
![Content licence](https://img.shields.io/badge/content-CC%20BY--NC--SA%204.0-lightgrey)

</div>

---

## What makes it different

- **Every number is measured, not quoted.** Each chapter is a notebook you can run; the numbers in the text are the
  numbers the code prints, and model comparisons come with a statistics check.
- **Every claim has a source.** Anything the notebook does not measure carries a numbered reference with a link.
- **You know when it was tested.** Each chapter ends with the date it was last run, the exact package and model
  versions, and what to change when those move on.
- **You finish with work to show.** Every Part ends with a portfolio project: what to build, what counts as done,
  and how to present it on a CV and in an interview.
- **It is honest about its stage.** The book is released in versions; a Part is marked reviewed only after outside
  readers have checked it. Corrections are welcome as GitHub issues.

## A look inside

**Read it on the web, chapter by chapter.** A left index on every page, Previous and Next buttons, and it works on a phone.

<table>
<tr>
<td width="72%"><a href="https://rbi-international.github.io/what-broke-next/"><img src="assets/readme/site_desktop.png" alt="A chapter page of the online book"></a></td>
<td width="28%"><a href="https://rbi-international.github.io/what-broke-next/"><img src="assets/readme/site_mobile.png" alt="The online book on a phone"></a></td>
</tr>
</table>

**Designed like a printed book.** Every chapter opens with a calm story, then a chat between the characters, then the idea
picture-first. It ends with a revision sheet, a "think about it" box and an interview corner where every answer
says where in the chapter to find it.

<a href="https://rbi-international.github.io/what-broke-next/"><img src="assets/readme/pdf_front.png" alt="Front pages: cover, dedication and contents"></a>

<a href="https://rbi-international.github.io/what-broke-next/"><img src="assets/readme/pdf_inside.png" alt="Inside a chapter: opening story, chat, revision sheet and interview corner"></a>

**Every idea gets a picture card with real numbers before any symbol**, with a teacher's red-pen notes.

<table>
<tr>
<td><img src="assets/cards/dot_product_bill.png" alt="Dot product as a shopping bill"></td>
<td><img src="assets/cards/cosine_angles.png" alt="Cosine similarity as an angle"></td>
</tr>
<tr>
<td><img src="assets/cards/lora_params.png" alt="LoRA trains two thin strips"></td>
<td><img src="assets/cards/rank1_layers.png" alt="A photo rebuilt from SVD layers"></td>
</tr>
<tr>
<td><img src="assets/cards/svd_steps.png" alt="SVD as rotate, stretch, rotate"></td>
<td><img src="assets/cards/red_pen_review.png" alt="A PEP 8 code review in red pen"></td>
</tr>
</table>

## Why this book exists

Most AI material teaches *what* a method is. Students then meet RAG, LoRA, LangGraph or Docker in an interview and
cannot say *why* it exists, what it replaced, or what it still gets wrong.

This book teaches every idea the way it actually arrived: **as the fix for something that broke.**

![The storyline of the book](assets/journey.png)

Every chapter answers four questions:

1. **What broke?** The exact limitation of the previous method, shown with a failing example.
2. **What fixed it?** First in plain words, then in correct technical terms, then in the maths you actually need.
3. **Can I run it?** A notebook in this repository that runs from top to bottom, with outputs saved.
4. **What broke next?** The limitation that opens the following chapter.

## Who it is for

- Students starting from school-level maths and basic Python.
- Graduates preparing for ML, NLP, GenAI or AI agent engineering interviews.
- Teachers who want free, tested material they can use in class (credit the source, see [Licence](#licence)).

## How each chapter is built

| Block | What you get |
| --- | --- |
| Story | A short scene where the problem appears in real work |
| What broke | The limitation of the previous method, with an example |
| Layman, then technical | An everyday analogy, and where the analogy stops being true |
| See it | A picture-first concept card with real numbers before any symbol, formula colour-matched to the picture |
| Maths you need | Only the formulas you will use, every symbol explained, one example by hand |
| Code lab | Runnable cells with expected outputs saved in the notebook |
| Real-world case and paper corner | One company or open-source case, and the original paper with a link |
| Myth buster | The most common wrong belief about the topic |
| Think and interview | Open questions, and the questions interviewers actually ask, with model answers |
| What broke next | The bridge to the next chapter |

## Read the book

| | Where | Notes |
| --- | --- | --- |
| 🌐 | **[Online, one page per chapter](https://rbi-international.github.io/what-broke-next/)** | Left index, works on phones, rebuilt after every push |
| 💻 | **The notebooks in this repository** | Run every example yourself: start with [Part 0](part00-workbench/) |

The website is generated from the executed notebooks, so it always matches the code, and it rebuilds itself after
every push. The book is free to read online; a downloadable edition will come when Volume 1 is finished.

## Book map

The book has 17 parts in 4 volumes. Notebooks are released part by part; the status column shows what is
available now. The full chapter-by-chapter plan (about 140 chapters) is in [book/CONTENTS.md](book/CONTENTS.md), and on the website
as the page "What this book will cover", with each part's plan also shown on the contents page.

| Volume | Part | Title | Status |
| --- | --- | --- | --- |
| 1. Foundations | 0 | [Before We Begin: Python, Git, the command line, SQL, PostgreSQL, MySQL, MongoDB and Redis](part00-workbench/) | **Available**: 0.1 to 0.7; 0.8 to 0.14 planned |
| 1. Foundations | I | [The Language of Learning: maths and statistics for AI](part01-maths/) | **Available** |
| 1. Foundations | II | [Classical Machine Learning: from k-NN to boosting, time series, recommenders and interpretability](part02-classical-ml/) | **In progress**: II.0 to II.13 available |
| 2. Neurons | III | [The Artificial Neuron and Neural Networks: backpropagation, PyTorch, TensorFlow and JAX](part03-neural-networks/) | **Started**: III.1 available |
| 2. Neurons | IV | [Deep Learning for Vision: pixels, filters, CNNs, VGG, ResNet, YOLO, U-Net and autoencoders](part04-deep-vision/) | **Started**: IV.1 to IV.3 available |
| 2. Neurons | V | Reinforcement Learning: from bandits to deep RL (DQN, PPO, AlphaZero) and RLHF | Planned |
| 3. Language | VI | [Classic NLP](part06-classic-nlp/) | **Started**: VI.1 and VI.2 available |
| 3. Language | VII | Sequences, Bottlenecks and Attention | Planned |
| 3. Language | VIII | [Transformers: text, images (vision transformers) and graphs (GNNs)](part08-transformers/) | **Started**: VIII.6 available |
| 3. Language | IX | [Large Language Models: training, fine-tuning (LoRA, QLoRA), quantization, GGUF](part09-llms/) | **Started**: IX.1 and IX.4 available |
| 3. Language | X | [Generative AI beyond Text: VAEs, GANs, diffusion, multimodal models](part10-generative-ai/) | **Started**: X.1 available |
| 4. Building | XI | Embeddings, Vector Databases (FAISS, pgvector, Redis, MongoDB) and RAG | Planned |
| 4. Building | XII | [LLM Application Engineering (prompting, structured output, LangChain, LCEL, guardrails)](part12-llm-apps/) | **Started**: XII.1 available |
| 4. Building | XIII | Agents and Multi-Agent Systems (LangGraph, MCP, A2A) | Planned |
| 4. Building | XIV | Skills and Context Engineering | Planned |
| 4. Building | XV | Production: MLOps, LLMOps, databases, Docker, CI/CD, AWS, Google Cloud and Azure | Planned |
| 4. Building | XVI | Interview Track and Capstones | Planned |

## Start here: Part 0, the workbench

Before any AI, every student needs a working setup and the habits that every team expects on day one.

| # | Notebook | You will learn |
| --- | --- | --- |
| 0.1 | [Anaconda and environments](part00-workbench/01_anaconda_and_environments.ipynb) | Anaconda vs Miniconda vs Miniforge, installing, creating and sharing environments, Jupyter kernels |
| 0.2 | [pip, venv and project files](part00-workbench/02_pip_venv_and_project_files.ipynb) | `python -m pip`, `venv`, `requirements.txt`, `pyproject.toml`, `environment.yml`, lock files, version specifiers |
| 0.3 | [PEP 8 and Ruff](part00-workbench/03_python_style_pep8_and_ruff.ipynb) | PEP 8, PEP 257 docstrings, PEP 484 type hints, linting and formatting with Ruff |
| 0.4 | [Git basics](part00-workbench/04_git_basics.ipynb) | init, add, commit, log, diff, undo safely, `.gitignore`, keeping secrets out |
| 0.5 | [Branches, merge and rebase](part00-workbench/05_git_branches_merge_rebase.ipynb) | Branches, fast-forward and three-way merges, resolving conflicts, rebase and when not to |
| 0.6 | [GitHub teamwork](part00-workbench/06_github_teamwork_push_pull_pr.ipynb) | clone, push, pull, fetch, rejected pushes, pull requests, reviews, forks, SSH keys |
| 0.7 | [VS Code setup](part00-workbench/07_vscode_setup.ipynb) | Extensions, matching interpreter, kernel and terminal, Ruff format on save, Git panel, debugging |

Every Git command in notebooks 0.4 to 0.6 runs for real, inside temporary practice folders, so you can experiment
without touching your own projects. The team notebook simulates GitHub with a local repository, so it works offline.

## Setup

You need **Git** and **Python 3.10 or newer** (3.12 recommended). Pick one of the two ways below.

### Option A: conda (recommended for beginners)

Install [Miniforge](https://github.com/conda-forge/miniforge), [Miniconda or Anaconda](https://www.anaconda.com/download)
first. Notebook 0.1 explains the difference and the licence terms. Then, in Anaconda Prompt (Windows) or a terminal:

```bash
git clone https://github.com/rbi-international/what-broke-next.git
cd what-broke-next
conda env create -f environment.yml
conda activate what-broke-next
python -m ipykernel install --user --name what-broke-next --display-name "Python (what-broke-next)"
jupyter lab
```

### Option B: plain Python with venv

```bash
git clone https://github.com/rbi-international/what-broke-next.git
cd what-broke-next
python -m venv .venv
# Windows PowerShell:  .venv\Scripts\Activate.ps1
# macOS and Linux:     source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

### Check that everything works

Open [`part00-workbench/01_anaconda_and_environments.ipynb`](part00-workbench/01_anaconda_and_environments.ipynb),
choose the kernel **Python (what-broke-next)**, and run all cells. Section 6 of that notebook prints which Python
you are using and whether every package for Part 0 is installed.

### Using VS Code

Open the `what-broke-next` folder in VS Code (`code .`) and click **Install** when it offers the recommended
extensions. The repository's `.vscode/settings.json` turns on Ruff formatting on save. Then open any notebook and
pick the `what-broke-next` kernel at the top right. Chapter
[0.7](part00-workbench/07_vscode_setup.ipynb) covers the full setup, Git in VS Code and debugging.

## Repository structure

```text
what-broke-next/
├── README.md                 you are here
├── environment.yml           conda environment (conda-forge channel)
├── requirements.txt          pip requirements for the released parts
├── pyproject.toml            project metadata and Ruff settings (PEP 8, line length 88)
├── assets/                   diagrams used in the README and notebooks
├── tools/
│   ├── make_diagrams.py      regenerates every diagram in assets/
│   └── make_concept_cards.py picture-first concept cards in assets/cards/
├── part00-workbench/         Part 0 notebooks (0.1 to 0.7)
├── part01-maths/             Part I notebooks (maths for AI)
├── part02-classical-ml/      Part II notebooks and the placement dataset
├── .vscode/                  shared VS Code settings and recommended extensions
├── .github/workflows/        CI: lint with Ruff, then run every notebook on Ubuntu and Windows
├── CONTRIBUTING.md           branch, commit and pull request rules for contributors
├── LICENSE                   MIT, for all code
└── LICENSE-CONTENT.md        CC BY-NC-SA 4.0, for the text and diagrams
```

Diagrams are embedded inside the notebooks as attachments, so they display in Jupyter, VS Code, Colab and on
GitHub without any extra files.

## How the notebooks are kept working

- Each notebook is executed from top to bottom before it is committed, and the outputs are saved, so you can read
  the results on GitHub before running anything.
- On every push and pull request, GitHub Actions lints the code with Ruff and runs every notebook on **Ubuntu and
  Windows**. A red badge at the top of this page means something needs fixing.
- Library versions are listed in `requirements.txt` and reviewed at each release, since AI libraries change every
  few months.

Found a broken cell, an unclear explanation or a wrong fact? Please
[open an issue](https://github.com/rbi-international/what-broke-next/issues) with the notebook name, the cell, your
operating system and the error message.

## Quick Git reference

| Task | Command |
| --- | --- |
| Get the latest version of this book | `git pull` |
| See what you changed | `git status`, `git diff` |
| Save a snapshot | `git add <file>` then `git commit -m "Describe the change"` |
| Start a task on its own branch | `git switch -c feature/my-task` |
| Send your branch to GitHub | `git push -u origin feature/my-task` |
| Bring your branch up to date with main | `git switch main`, `git pull`, `git switch feature/my-task`, `git merge main` |
| Undo a pushed commit safely | `git revert <commit-id>` |

Notebooks 0.4 to 0.6 explain every command above, with diagrams and live examples.

## Coding standards used in this repository

- [PEP 8](https://peps.python.org/pep-0008/) style, enforced by [Ruff](https://docs.astral.sh/ruff/) (`python -m ruff check .`).
- [PEP 257](https://peps.python.org/pep-0257/) docstrings on every function that is reused.
- [PEP 484](https://peps.python.org/pep-0484/) type hints on function signatures.
- No secrets in the repository, ever. Keys go in a local `.env` file, which `.gitignore` already excludes.

## Contributing

Corrections and improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the branch naming, commit
message and pull request rules (they are the same rules taught in notebooks 0.5 and 0.6).

## Acknowledgements

- **Nitish Singh and [CampusX](https://www.youtube.com/@campusx-official)**, for free, intuition-first teaching of
  machine learning and deep learning in Hindi. The transformers part of this book recommends his
  [100 Days of Deep Learning](https://www.youtube.com/playlist?list=PLKnIA16_RmvYuZauWaPlRTC54KxSNLtNn) lectures as
  companion viewing, with the exact video linked in each chapter.
- **Krish Naik and Sudhanshu Kumar** ([iNeuron](https://ineuron.ai), and Krish Naik's
  [YouTube channel](https://www.youtube.com/@krishnaik06)), whose feature-engineering lessons shaped the order and
  the advantages-and-disadvantages style of Chapters II.11 to II.15, and from whom many of us first learned machine
  learning.
- **Jose Portilla** ([Pierian Data](https://pieriandata.com)), **Kirill Eremenko and Hadelin de Ponteves**
  ([SuperDataScience](https://www.superdatascience.com), Machine Learning A-Z), the **Lazy Programmer**, and the
  **Modern NLP** course on Udemy, whose courses informed how several chapters are sequenced.
- **Kristen Gorman and the Palmer Station LTER**, and **Allison Horst, Alison Hill and Kristen Gorman** for the
  palmerpenguins package, for the penguin data used in Chapter II.10 (CC0).
- The authors of every paper cited in the book. Each chapter credits the original work in its paper corner.
- The open-source maintainers of Python, Jupyter, Git, conda-forge, Ruff and every library used here.

## Licence

- **Code** (code cells, `.py` files, configuration): [MIT](LICENSE). Reuse it anywhere.
- **Content** (text, explanations, diagrams): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md). Free for learning and
  teaching with credit; adaptations must be shared under the same licence.

## Author

**Rohit Bharti**, Assistant Professor, School of Computer Science and Engineering, Lovely Professional University.
GitHub: [@rbi-international](https://github.com/rbi-international)

If this book helped you, star the repository so other students can find it.
