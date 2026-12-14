# Data for Part XII

| File | What it is | Source and licence |
|---|---|---|
| `canteen_messages.json` | 80 made-up messages sent to a college canteen, each labelled order, complaint, question or praise. 48 say what they want plainly; 32 say it indirectly (an order phrased as a question, sarcasm, a question used as praise). Also four labelled examples for few-shot prompts. | Written for this book; CC BY 4.0 |

The `cache/` folder holds the saved answers of the language model for each chapter, so that the notebooks run without
an API key and give the same output for every reader (see `bookkit/llm.py`).
