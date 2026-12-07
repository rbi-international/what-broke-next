# Topic map

Where every advanced topic lives, and where its groundwork is laid first. Each topic gets a **seed** (the maths or
idea, introduced early, usually with a derivation) and a **home** (the full chapter, with its own "what broke").
A topic is never taught before its seed.

The chapter-by-chapter plan of the whole book is in [CONTENTS.md](CONTENTS.md); this file records where each
advanced topic is seeded and where it lives.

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

## Classical ML from the handwritten notes

The author's handwritten classroom notebook (61 pages) covers the classical-ML course end to end. Each topic below is
already written (with the chapter named) or has its home fixed. The notebook's own worked examples are reused where
they teach well; its slips are corrected in the book.

| Topic from the notes | Home | Status |
| --- | --- | --- |
| Data flow (raw data, data engineering, analysis versus product), supervised versus unsupervised, classification versus regression | 0 and II.0 | Covered |
| OLS slope as r·s_y/s_x, the hours-versus-production table, half-MSE cost and its gradient, MAE, MSE, RMSE | II.3 | Added |
| OLS assumptions, adjusted R², VIF, Anscombe's quartet | II.3 (adjusted R² and VIF added; assumptions checked through residual plots), I.8 (Anscombe) | Added |
| Polynomial features and interactions, bias-variance, over and underfitting | II.2, II.5 | Covered |
| L1, L2, elastic net, penalty geometry (diamond is a cross-polytope, not a hypercube), scikit-learn `alpha` and `l1_ratio` naming | II.5 | Added naming |
| Standardisation versus min-max, fit on train only, scaling the label | II.1, II.2 leakage | Added |
| Train, validation and test, k-fold, LOOCV, hold-out set, GridSearchCV | II.2 | Covered |
| Linear to logistic as one change, odds and log-odds both ways, likelihood product example, log loss, sign of coefficients, Berkson 1944 | II.4 | Added |
| One-versus-rest and one-versus-one | II.4 Going deeper 1 | Added |
| Confusion matrix, the 100-person virus example, accuracy paradox, precision, recall, F1, ROC from WW2 radar, AUC | II.6 | Added |
| k-NN: Minkowski, Manhattan, Euclidean, Chebyshev, ties, grid search for k, pipelines | II.1, II.2 | Added |
| Decision trees: entropy, Gini, information gain (hostel example), pruning | II.7 | Written |
| Bagging, random forests, boosting (AdaBoost, gradient boosting, XGBoost) | II.8 | Written |
| SVM: hyperplanes, maximal margin, soft margin with slack and C, kernels as feature maps, dot-product form $f(x) = \beta_0 + \sum_{i \in S}\alpha_i\langle x, x_i\rangle$, Cortes and Vapnik 1995 | II.9 | Written |
| k-means (inertia, elbow, k-means++ by Arthur and Vassilvitskii 2007, mini-batch by Sculley 2010), hierarchical clustering and dendrograms, DBSCAN (Ester et al. 1996), cluster validation (Rand, Jaccard, purity, entropy, silhouette) | II.10 | Written |
| PCA: standardise, covariance, eigenvectors, explained variance ratio from eigenvalues, scree plot | II.10 (seeded by I.3) | Written |
| Feature engineering: dates, combining features, integer versus one-hot, dummy trap, outliers by IQR or standard deviation, missing data | II.11 to II.15 | II.11 to II.13 written |
| Naive Bayes (golf example with Laplace smoothing for zero counts), Gaussian NB, TF-IDF table | VI (seeded by I.5 Bayes) | Planned |
| ML project lifecycle: HLD, LLD, dev/UAT/prod, KPIs, data sharing agreement, IoT pipeline (MQTT, Kafka), file validation, cluster-then-model, retraining, hypercare; DVC, Docker, CI/CD | XV | Planned |

## Feature engineering block (II.11 to II.15)

Style model: Krish Naik's feature engineering live sessions, as Rohit learned them. Every technique gets its own short
section: what it does, NumPy or pandas code from scratch, the scikit-learn version, and a plain list of advantages and
disadvantages, all on the placement data (with deliberately injected gaps, categories, skew and outliers). Written
fresh for the book; Krish Naik and Sudhanshu Kumar are to be thanked in the acknowledgements.

| Chapter | Techniques |
| --- | --- |
| II.11 Missing values | Why data goes missing (MCAR, MAR, MNAR), mean, median and mode, random sample imputation, end-of-distribution, arbitrary value, missing indicator, frequent category and "Missing" category, KNN imputer, iterative imputer (MICE), stochastic regression and hot-deck (brief) |
| II.12 Categories | One-hot, one-hot of the top-k categories, ordinal, count or frequency, target-guided ordinal, mean (target) encoding with cross-fitting, probability-ratio encoding, dummy trap, leakage |
| II.13 Scaling and transforms | Standardisation, min-max, robust scaler, log, reciprocal, square root, exponential, Box-Cox and Yeo-Johnson, Q-Q plots, why distance and gradient methods need them, dates and cyclic features |
| II.14 Outliers and imbalance | Causes and types, z-score, IQR (Tukey fences), MAD, DBSCAN, isolation forest, LOF, elliptic envelope, one-class SVM, ECOD, which models are sensitive; imbalance, class weights, SMOTE; deep feature synthesis (brief) |
| II.15 Selection and tuning | Univariate filters (chi-square, mutual information), correlation pruning, tree and permutation importance, grid versus randomised search, Bayesian optimisation (hyperopt), Optuna, genetic search (TPOT, brief), one leak-free pipeline end to end |
| Time series (home to be fixed) | Forecasting with Prophet (now the `prophet` package), time-series cross-validation |

## Placement of the second notebook (ML A-Z and Lazy Programmer courses)

The author's second handwritten notebook follows Kirill Eremenko and Hadelin de Ponteves's *Machine Learning A-Z* and
Lazy Programmer's NumPy and *Advanced Computer Vision* courses. It sets the **style target** for the whole book:
intuition first, a small worked example by hand, the algorithm as numbered steps, a picture, then a few lines of code.
Topics go where they first become necessary.

| Topic from the notebook | Home |
| --- | --- |
| NumPy as linear algebra, vectors 1-D in NumPy, dot product, matrix multiplication shapes, element-wise product, where they are used | I.1, I.2 (already covered; add the "13 places matrices appear" list) |
| Preprocessing steps, standardisation versus normalisation | II.1, II.13 |
| Simple, multiple, polynomial regression, OLS assumptions, R squared and adjusted R squared | II.3 (done) |
| All-in, backward, forward, bidirectional, all-possible-models selection (2^N - 1) | II.15, taught as history with its p-value trap |
| SVR, epsilon tube, kernel SVM, RBF, sigmoid and polynomial kernels | II.9 (done) |
| Decision tree and random forest regression | II.7 (done), II.8 (done) |
| Bayes wrench example, Naive Bayes walkers and drivers | I.5 (Bayes), VI (Naive Bayes) |
| Confusion matrix, accuracy paradox, CAP curve and its grading | II.6 (CAP to add) |
| k-means, random initialisation trap, k-means++, WCSS and elbow, hierarchical clustering, linkages, dendrograms | II.10 |
| Apriori (support, confidence, lift), Eclat | II.10 Going deeper (market baskets) |
| Multi-armed bandit, regret, UCB, Thompson sampling | I.10 (Thompson, done), V (UCB) |
| Bag of words, classical versus deep NLP | VI |
| PCA, LDA, kernel PCA (QDA moves to classifiers) | II.10 |
| k-fold, grid search, XGBoost, CatBoost | II.2 (done), II.8 (done) |
| CNN: convolution by hand, ReLU, max pooling, flattening, full connection, softmax and cross-entropy table | IV |
| VGG, transfer learning ("chop off the head"), fine-tuning, feature-extraction pipeline, greedy layer-wise pre-training | IV |
| ResNet identity and conv blocks, Inception, 1x1 convolution cost (315M to 88M multiplies), global pooling, numerically stable softmax | IV |
| Object localisation, sliding windows, R-CNN, SSD, default boxes, RetinaNet, IoU and Jaccard, non-max suppression, Pascal VOC and COCO formats | IV (detection chapter) |
| Neural style transfer: content loss, Gram matrix style loss, L-BFGS on the input image | IV, X |
| Class activation maps | IV, and XV explainability |
| Boltzmann machines (pages still to come) | III history box, X generative models |

## Large language models: exhaustive, with architecture choice

Status: IX.1 (next-token prediction, n-grams, perplexity) written; IX.2 next.

Part IX must be exhaustive, in the spirit of the author's CSE476 Agentic AI slides and the AI Engineer Launchpad
course. Beyond training and inference, one chapter section answers **which architecture for which job**, with a
decision table and a small demo of each:

| Family | How it reads text | Use it for | Examples |
| --- | --- | --- | --- |
| Encoder-only | Every token sees every other (bidirectional) | Understanding: classification, tagging, embeddings for search and RAG, re-ranking | BERT, RoBERTa, DeBERTa, sentence-transformers, cross-encoders |
| Decoder-only | Each token sees only the past (causal mask) | Generation: chat, code, agents, tool calling, and most tasks by prompting | GPT family, Llama, Mistral, Qwen, Claude |
| Encoder-decoder | Read all of the input, then write | Input-to-output transformation where input and output differ: translation, summarisation, speech to text | T5, BART, Whisper |

Seeds: masking and attention in VIII; homes: IX (choice and why decoder-only won at scale), XI (encoders for
embeddings and cross-encoder re-ranking), XII and XIII (decoders as agents). If the slides are shared, their exact
framing is followed.

## Learning sources, credits and data

The author learned from these courses, and the book thanks them in the acknowledgements. Nothing is copied: every
notebook in the book is written fresh, on the book's own stories and data, and kept **simple** (short cells, one idea
per cell, plain variable names), in the spirit these teachers taught.

| Source | What it shaped |
| --- | --- |
| Krish Naik and Sudhanshu Kumar (YouTube, iNeuron) | Feature engineering block II.11 to II.15, outliers, hyperparameter search |
| Jose Portilla, Pierian Data: *2021 Python for Machine Learning and Data Science Masterclass* | Part II order and the author's handwritten notes (regression to k-means) |
| Jose Portilla, Pierian Data: *TensorFlow 2 with Keras* | Parts III and IV (ANNs, CNNs, RNNs), autoencoders, GANs, deployment |
| Lazy Programmer: TensorFlow 2 notebooks | Part III and IV first networks (Fashion-MNIST, CIFAR-10), text CNN for spam |
| *Modern Natural Language Processing* (Udemy) | Part VI, a CNN for sentiment on Sentiment140 |
| Kirill Eremenko and Hadelin de Ponteves, SuperDataScience: *Machine Learning A-Z* | Part II order, model-building methods, CAP curve, association rules, bandits |
| Lazy Programmer: *Advanced Computer Vision* and NumPy courses | Part IV architectures, detection, style transfer, CAM |
| CampusX (Nitish Singh) | Throughout (already credited) |

**Data policy.** Each part keeps a `data/` folder with a README naming every file's origin and licence. Small open
datasets are shipped in the repo: UCI datasets under CC BY 4.0 (wine quality, banknote authentication, sonar,
mushrooms, bank marketing, adult census income), Palmer penguins (CC0), Iris, and the Ames housing data (Dean De Cock,
released for teaching). Large or restricted ones are downloaded by a small script instead of being copied:
Sentiment140 (1.6 million tweets, 228 MB), CIFAR-10, Fashion-MNIST and MNIST (through `keras.datasets`), and Kaggle
datasets whose terms forbid redistribution (for example Telco churn and FIFA players). The placement data stays the
book's own, invented, and freely licensed.

## Industry checklist (AI engineer, 2026)

Every item below must appear in the book. Most are already placed above; new ones are given a home here.

| Area | Topics | Home |
| --- | --- | --- |
| LLM concepts | Tokenization, transformer, self-attention, context windows, KV cache, temperature and top-p, system prompts, few-shot, chain of thought, reasoning models, structured outputs, prompt caching, token pricing, hallucinations, multimodal inputs, LoRA, QLoRA, quantization, distillation, open versus closed models | VI to IX, XII (distillation seeded by I.6 KL) |
| RAG | Embeddings, cosine similarity, chunking strategies, vector databases, pgvector, HNSW indexes, metadata filtering, BM25, hybrid search, re-ranking, query rewriting, HyDE, contextual retrieval, parent-child chunking, document parsing, citations, GraphRAG, agentic RAG, Recall@k, MRR and nDCG | XI (ranking metrics seeded by I.9 and II.6) |
| AI system design | Model routing, fallbacks, semantic caching, prefix caching, token budgets, streaming, time to first token, throughput versus latency, vLLM, continuous batching, PagedAttention, speculative decoding, GPU versus API cost, batch inference, async job pipelines, provider rate limits, multi-tenant design, RAG versus fine-tuning, context window management, cost optimisation | IX (inference), XV (new chapter: AI system design) |
| Agents | Tool calling, the agent loop, ReAct, planning, reflection, short-term and long-term memory, MCP servers and clients, agent skills, multi-agent handoffs, orchestrator-worker, LangGraph, OpenAI Agents SDK, state and checkpoints, human in the loop, context engineering, context compaction, stop conditions, A2A | XIII, XIV |
| Backend for AI | REST APIs, HTTP and status codes, async and await, streaming with SSE, WebSockets, JWT, OAuth 2.0, SQL versus NoSQL, indexing, transactions and ACID, Redis caching, message queues, background jobs, rate limiting, idempotency keys, retries with backoff, file uploads to S3, pagination, Pydantic validation, logging and monitoring | XV (new chapter: backend foundations, before serving) |
| AI security | Prompt injection (direct and indirect), jailbreaks, OWASP Top 10 for LLMs, input guardrails, output validation, PII redaction, data leakage, least-privilege tools, tool sandboxing, secrets management, API key rotation, authorization for agents, human approval for actions, content moderation, data poisoning, access control in RAG, MCP server trust, audit logging, red teaming | XII guardrails, XIII agent security, XV (Hack ShopMate results as the case study) |
| Deployment | Docker, Docker Compose, Kubernetes basics, CI/CD, GitHub Actions, eval gates in CI, environment configs, infrastructure as code, serverless, GPU instances, Ollama, autoscaling, load balancing, canary releases, feature flags, prompt versioning, model versioning, health checks, alerts and dashboards, rollbacks | 0 (Git, GitHub Actions basics), XV |
