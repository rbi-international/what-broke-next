# Topic map

Where every advanced topic lives, and where its groundwork is laid first. Each topic gets a **seed** (the maths or
idea, introduced early, usually with a derivation) and a **home** (the full chapter, with its own "what broke").
A topic is never taught before its seed.

Status: planning list. New topics from the courses (Agentic AI, AI Engineer Launchpad and others) are added here
first, then written into chapters.

## Statistics (new, end of Part I)

| Chapter | Contents | Used later by |
| --- | --- | --- |
| I.8 Describing data | Mean, median, spread, percentiles, outliers, correlation versus causation, normal, binomial and Poisson distributions, law of large numbers, central limit theorem | Every evaluation chapter |
| I.9 From a sample to a decision | Standard error, confidence intervals, bootstrap, hypothesis tests, p-values and their misuse, t and chi-square tests, multiple comparisons, **A/B testing**, Simpson's paradox, maximum likelihood, paired tests for comparing models | II.2 to II.4 "Statistics check" boxes, conformal prediction, BLEU significance, leaderboards, XV online experiments |

## Inference and serving

| Topic | Seed | Home | What broke |
| --- | --- | --- | --- |
| Temperature sampling | I.5 softmax with temperature (derived) | IX decoding: greedy, top-k, top-p, temperature | Greedy text repeats itself |
| Logit bias | I.5 softmax, II.4 logits | IX decoding, XII API controls | The model will not stop saying a banned word |
| KV cache | VIII attention as matrix products | IX inference | Each new token recomputes the whole past |
| Prefix caching | KV cache | IX serving (paged attention), XV production | Every request repeats the same long system prompt |
| Speculative decoding | I.5 probability, rejection sampling | IX fast inference | One token per forward pass is slow |
| Medusa heads | Speculative decoding | IX fast inference, right after it | A separate draft model is costly to run and keep in sync |
| Mixture of experts | II.4 softmax gating | IX architectures | Bigger dense models cost more for every token |

## Long context

| Topic | Seed | Home | What broke |
| --- | --- | --- | --- |
| RoPE and RoPE scaling | I.1 rotation by a matrix | VIII positions, IX context extension | Models fail beyond the length they were trained on |
| Attention sink | VIII softmax attention | IX long context, streaming | Dropping the oldest tokens makes output collapse |
| Ring attention | VIII attention, XV hardware | IX long-context training | One GPU cannot hold the attention of a million tokens |

## Training and fine-tuning

| Topic | Seed | Home | What broke |
| --- | --- | --- | --- |
| LoRA | I.2 rank and parameter count (derived), I.3 SVD | IX fine-tuning (LoRA, QLoRA) | Full fine-tuning needs a copy of every weight |
| Differential privacy in fine-tuning | I.5 probability, I.7 SGD, I.9 statistics | IX fine-tuning, XV privacy | Fine-tuned models can repeat private training text |
| Tokenizer bias | VI tokenisation | IX tokenizers (BPE) | The same sentence costs more tokens in some languages |

## Retrieval and reliability

| Topic | Seed | Home | What broke |
| --- | --- | --- | --- |
| Cosine similarity trap | I.1 cosine (derived) | XI embeddings | High similarity does not mean the answer is relevant |
| Cross-encoder re-ranking | II.4 classifiers, VIII transformers | XI RAG | The top results from vector search are close but wrong |
| Conformal prediction | I.9 quantiles and coverage, II.4 calibration | II uncertainty chapter, XII LLM answers with guarantees | A probability is not a guarantee |
