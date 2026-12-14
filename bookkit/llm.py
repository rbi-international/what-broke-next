"""One door to a large language model, with a replay cache.

Every call is keyed by its full request (model, messages, settings). The answer is
saved in a JSON file next to the notebook, so every reader gets the same output:

- replay: answers come from the saved file; no key and no network needed
  (the default without a key, and in CI).
- record: saved answers are reused; new requests go to the API and are saved
  (the default with a key).
- live: every request goes to the API, and the file is updated.

Set LLM_MODE to choose. The key is read from the environment variable
OPENAI_API_KEY, or from a .env file in the repository root. It is never written
to the cache or printed.
"""

import hashlib
import json
import os
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = "gpt-4o-mini"


def _load_key():
    if os.environ.get("OPENAI_API_KEY"):
        return
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("OPENAI_API_KEY="):
                os.environ["OPENAI_API_KEY"] = line.split("=", 1)[1].strip()


_load_key()


def _mode():
    if os.environ.get("LLM_MODE"):
        return os.environ["LLM_MODE"]
    if os.environ.get("GITHUB_ACTIONS") or not os.environ.get("OPENAI_API_KEY"):
        return "replay"
    return "record"


class Cache:
    def __init__(self, path):
        self.path = Path(path)
        text = self.path.read_text(encoding="utf-8") if self.path.exists() else "{}"
        self.data = json.loads(text)

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        text = json.dumps(self.data, indent=1, ensure_ascii=False, sort_keys=True)
        self.path.write_text(text + "\n", encoding="utf-8")


_caches = {}
_lock = threading.Lock()


def mode():
    """The mode the next call will use: replay, record or live."""
    return _mode()


def _cache(path):
    if path not in _caches:
        _caches[path] = Cache(path)
    return _caches[path]


def chat(messages, model=DEFAULT_MODEL, cache="llm_cache.json", **settings):
    """Send a chat request; return {"choices": [...], "usage": {...}}.

    Each choice is {"message": {...}, "finish_reason": ..., "logprobs": ...}.

    settings go to the API unchanged (temperature, max_tokens, n, tools,
    response_format, seed, ...).
    """
    request = {"model": model, "messages": messages, **settings}
    blob = json.dumps(request, sort_keys=True, ensure_ascii=False).encode()
    key = hashlib.sha256(blob).hexdigest()[:16]
    with _lock:
        if os.environ.get("LLM_LOG_KEYS"):  # for pruning unused answers from a cache
            with open(os.environ["LLM_LOG_KEYS"], "a", encoding="utf-8") as log:
                log.write(f"{cache}\t{key}\n")
        store, how = _cache(cache), _mode()
        if how != "live" and key in store.data:
            return store.data[key]["response"]
    if how == "replay":
        raise RuntimeError(
            "This request is not in the saved answers. Set OPENAI_API_KEY (and "
            "LLM_MODE=record) to call the API, or run the notebook unchanged."
        )
    from openai import OpenAI

    raw = OpenAI().chat.completions.create(**request)
    response = {
        "choices": [c.model_dump(exclude_none=True) for c in raw.choices],
        "usage": raw.usage.model_dump(exclude_none=True) if raw.usage else {},
    }
    with _lock:
        store.data[key] = {"request": request, "response": response}
        store.save()
    return response


def ask(prompt, system=None, **settings):
    """The text of one answer to one user message (and an optional system one)."""
    messages = [{"role": "system", "content": system}] if system else []
    messages = messages + [{"role": "user", "content": prompt}]
    return chat(messages, **settings)["choices"][0]["message"].get("content", "")
