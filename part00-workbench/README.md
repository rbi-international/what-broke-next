# Part 0. Before We Begin: Python, environments, Git, GitHub and VS Code

**Driving problem:** code that runs on one laptop and breaks on every other, and project folders full of
`final_v2_really_final.py`.

Work through the notebooks in order. Each one ends with the problem that the next one solves.

| # | Notebook | What broke | What fixes it |
| --- | --- | --- | --- |
| 0.1 | [Anaconda and environments](01_anaconda_and_environments.ipynb) | One global Python for every project | Isolated conda environments |
| 0.2 | [pip, venv and project files](02_pip_venv_and_project_files.ipynb) | "Which version did you use?" | Dependency files and lock files |
| 0.3 | [PEP 8 and Ruff](03_python_style_pep8_and_ruff.ipynb) | Ten people, ten coding styles | A shared standard, enforced by a tool |
| 0.4 | [Git basics](04_git_basics.ipynb) | Copies of files instead of history | Commits in a Git repository |
| 0.5 | [Branches, merge and rebase](05_git_branches_merge_rebase.ipynb) | Experiments on the working version | Branches, merges and conflict resolution |
| 0.6 | [GitHub teamwork](06_github_teamwork_push_pull_pr.ipynb) | Emailing zip files, lost work | Remotes, pull requests and reviews |
| 0.7 | [VS Code setup](07_vscode_setup.ipynb) | Five windows, none talking to each other | One editor with matching environments, Ruff and Git built in |
| 0.8 | [Python essentials for AI](08_python_essentials_for_ai.ipynb) | Scripts that run but give wrong answers | Floats, names, collections, files and errors understood from the inside |
| 0.9 | [The command line and Linux](09_command_line_and_linux.ipynb) | A server with no screen, a job every Friday | Paths, pipes, grep, processes, environment, permissions, SSH and cron |
| 0.10 | [Jupyter, Colab and GPUs](10_jupyter_colab_and_gpus.ipynb) | Notebooks that lie, laptops that are too slow | Hidden state caught, free GPUs used well, memory counted before renting |
| 0.11 | [SQL I: asking questions of a table](11_sql_one_asking_questions.ipynb) | One CSV file per desk | Shared tables, keys, filters, groups, joins and safe parameters |
| 0.12 | [SQL II: thinking in sets](12_sql_two_thinking_in_sets.ipynb) | Questions that need several steps, and queries that crawl | CTEs, window functions, NULL logic, indexes and query plans, pandas |
| 0.13 | [PostgreSQL and MySQL](13_postgresql_and_mysql.ipynb) | One file, many writers | A real server, strict types, normalisation, transactions, lost updates fixed, least privilege |
| 0.14 | [NoSQL: MongoDB and Redis](14_nosql_mongodb_and_redis.ipynb) | Tables that change every month, reads that cost too much | Documents and pipelines, caches with expiry, atomic counters, queues, CAP |
| 0.15 | [Portfolio project](15_portfolio_project.ipynb) | Notebooks are not a portfolio | A tested, CI-checked, reviewed and released repository, scored by a ten-point checker |

## Before you run them

1. Install Git: [git-scm.com/downloads](https://git-scm.com/downloads).
2. Create the environment from the repository root (see the main [README](../README.md#setup)).
3. Open the notebooks **from this folder**, so relative paths to the project files work.
4. Choose the kernel **Python (what-broke-next)** and use **Run All**.

The Git notebooks create temporary practice repositories and delete them at the end. They set a practice name
and email only inside those repositories, so your own Git settings are never changed.
