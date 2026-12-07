# Part IX. Large Language Models

**Driving problem:** a model built for one language job (translate, classify, answer) needs its own labelled data and
cannot do the next job. Large language models answer one question, "what comes next?", well enough that one model does
them all.

Part IX starts the LLM story now; the transformer itself is built in Part VIII, and until then it is used as a black
box with pointers. Every model is built from scratch in NumPy first where that is possible, then with the libraries,
and the two must agree. Data notes: [data/README.md](data/README.md).

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| IX.1 | [Next-token prediction](01_next_token_prediction.ipynb) | Counting words cannot continue a sentence | The chain rule (derived), bigram and character n-grams by counting (MLE derived), sampling, greedy loops and temperature (derived), add-k smoothing (derived), perplexity and the overfitting U-curve, a bootstrap check, a softmax table trained by gradient descent that recovers the counts (derived), from n-grams to nanoGPT | NumPy, Matplotlib |
| IX.2 | Pretrain once, use everywhere | One model per task, each with its own labels | Coming next: GPT-1 and BERT (2018), encoder-only, decoder-only and encoder-decoder, which architecture for which job | |
| IX.3 | Scale changes behaviour | Fine-tuning still needs labelled data for every task | Planned: GPT-2 and GPT-3, in-context learning, scaling laws (Kaplan, Chinchilla), emergent abilities | |
| IX.4 | From predictor to assistant | A raw model continues text instead of answering | Planned: instruction tuning, RLHF, DPO, ChatGPT | |
| IX.5 onward | Inside a working LLM | | Planned: tokenisers, decoding, KV cache, LoRA and QLoRA, quantisation and GGUF, mixture of experts, long context, serving | |
