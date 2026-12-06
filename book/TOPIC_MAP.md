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

## From the courses and research (collected from past work)

Sources: AI Engineer Launchpad (50 days, units 1 to 6), CSE476 Agentic AI and Intelligent Automation
(rbi-international/cse476-agentic-ai, units 1 to 6), the RL zero-to-hero curriculum, the Launchpad quizzes, and the
research projects. Each topic is listed under the part that will hold it.

| Part | Topics |
| --- | --- |
| I and II | Statistics (I.8, I.9); uncertainty: calibration, conformal prediction (plant-disease project) |
| III and IV | Backpropagation in depth, initialisation, normalisation, CNNs, GANs (INT422 deck), diffusion (DDPM), JEPA |
| V Reinforcement learning | Bellman equations, DQN family, REINFORCE to PPO (clipped objective derived), SAC and TD3, multi-agent RL, reward hacking |
| VI Classic NLP | Tokenisation, tokenizer bias, n-grams, TF-IDF, word2vec, BLEU and ROUGE with significance tests |
| VII and VIII | Attention, Q/K/V, multi-head and GQA, positional encoding and RoPE, residuals, encoder versus decoder, why decoder-only won, O(n squared) cost, FlashAttention, KV cache, attention sink, in-context learning |
| IX Large language models | Pre-training versus instruction tuning, SFT, dataset preparation, LoRA, QLoRA (6 GB GPU), quantization (GGUF, AWQ, GPTQ), RLHF, reward models, DPO, IPO, KTO, ORPO, SimPO, RLOO, GRPO, verifiable and process rewards, Constitutional AI, temperature, top-k, top-p, logit bias, structured output, speculative decoding, Medusa, mixture of experts, long context (RoPE scaling, ring attention), activation and emotion steering, differential privacy |
| X Generative AI beyond text | Image and video generation, multimodal models |
| XI Embeddings and RAG | Embeddings and semantic search, cosine similarity trap, vector databases (ChromaDB, FAISS), chunking, hallucination and why RAG, hybrid search (BM25 plus vectors), cross-encoder re-ranking, query rewriting, RAG evaluation (faithfulness, context precision and recall, RAGAS), chat with your PDF |
| XII LLM application engineering | Zero-shot, few-shot, chain of thought, system prompts, structured output, function calling, prompt templates, LangChain, guardrails: input filters, spotlighting, output guards, secret isolation (Hack ShopMate results), prompt injection, RAG poisoning, confused deputy |
| XIII Agents and multi-agent systems | Agent architectures (reactive, goal-based, perception and action), planning, workflow versus agency, tool calling, workflow chaining, event-driven agents, ReAct, Reflexion, agent memory and state, LangGraph, CrewAI, AutoGen and the Microsoft Agent Framework merger, Google ADK, MCP, A2A, orchestration patterns (fan-out and fan-in, routing, manager, blackboard, debate), the telephone-game problem, human in the loop |
| XIV Skills and context engineering | Context windows, memory and context engineering (book chapter work), skills |
| XV Production | Testing agents (fake model seam, replay), validation and hallucination detection, observability (traces, telemetry, LangSmith), FastAPI serving and streaming, vLLM, Ollama, prefix caching, Docker, CI/CD, cloud deployment (Azure Foundry, Cloud Run), cost control, A/B tests, responsible AI, authentication, governance, DPDP Act |
| XVI Interview track and capstones | RAHAT flood control room, PR Review Crew, Hack ShopMate as capstone case studies |
