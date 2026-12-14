# Part XII. LLM Application Engineering

**Driving problem:** a model that follows instructions answers only as well as it is asked, and a program needs its
answers in a fixed, checkable shape, safe from text that tries to take over.

Every technique is **measured** on labelled data, and differences are tested with statistics. The model is
gpt-4o-mini through the OpenAI API, but you do not need a key: every answer is saved in [cache/](cache/) and the
notebooks replay them offline (see [bookkit/llm.py](../bookkit/llm.py)). With a key in a `.env` file at the top of the
repository, new prompts go to the API. Data notes: [data/README.md](data/README.md).

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| XII.1 | [Prompting](01_prompting.ipynb) | A vague prompt gives answers no program can use; arithmetic fails; one word of formatting moves the score | Parts of a prompt, zero-shot versus label definitions versus few-shot on 80 messages with McNemar's test (derived), prompt sensitivity, chain of thought (0 to 28 of 30 bills), self-consistency and the majority vote (derived), temperature (derived), prompt injection and a fence | `openai` (through `bookkit.llm`) |
| XII.2 | Structured output and function calling | Free text breaks parsers | Coming next: JSON schemas, Pydantic, tool calls | `pydantic` |
| XII.3 | LangChain and LCEL | Glue code grows | Planned | |
| XII.4 | Guardrails and security | Prompts are not locks | Planned: spotlighting, output guards, secret isolation | |
| XII.5 | Text to SQL | Data lives in databases | Planned | |
