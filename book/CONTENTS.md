# Full contents (the plan)

The whole book, chapter by chapter, in reading order. **Available** chapters link to their notebooks; every other row
is planned and may be renamed or split while it is written. Each chapter opens with what broke and ends with what
broke next, so the order matters: every Part goes from the basics to the advanced, one step at a time, and a topic
never appears before the ideas it needs.

Status: ✅ available, ✍️ being written, ⬜ planned.

## Volume 1. Foundations

### Part 0. Before We Begin: tools, data and the command line

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| 0.1 | Anaconda and environments | conda, environments, why "works on my laptop" breaks | ✅ |
| 0.2 | pip, venv and project files | pip, venv, requirements, pyproject.toml | ✅ |
| 0.3 | Python style, PEP 8 and Ruff | style, linting, formatting | ✅ |
| 0.4 | Git basics | commits, history, undo | ✅ |
| 0.5 | Branches, merge and rebase | branching, conflicts | ✅ |
| 0.6 | GitHub teamwork | push, pull, pull requests, review | ✅ |
| 0.7 | VS Code setup | editor, debugger, notebooks, extensions | ✅ |
| 0.8 | Python essentials for AI | types, functions, classes, comprehensions, files, errors, typing | ⬜ |
| 0.9 | The command line and Linux | shell, files, pipes, processes, SSH, environment variables | ⬜ |
| 0.10 | Jupyter, Colab and GPUs | notebooks, Colab, Kaggle, checking CUDA, cloud GPU basics | ⬜ |
| 0.11 | SQL I: asking questions of a table | SQLite, SELECT, WHERE, ORDER BY, GROUP BY, HAVING, JOINs | ⬜ |
| 0.12 | SQL II: thinking in sets | subqueries, CTEs, window functions, NULLs, indexes, query plans, SQL from pandas | ⬜ |
| 0.13 | PostgreSQL and MySQL | servers and clients, schemas, keys, normalisation, transactions (ACID), PostgreSQL versus MySQL, psycopg, SQLAlchemy | ⬜ |
| 0.14 | NoSQL: MongoDB and Redis | documents versus tables, MongoDB queries and aggregation, Redis keys, caching, expiry, queues; CAP and when to pick which | ⬜ |

### Part I. The Language of Learning: maths and statistics for AI

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| I.1 to I.10 | Vectors to Bayesian statistics | vectors, matrices, eigenvectors and SVD, derivatives, probability, entropy, optimisation, statistics, inference, Bayesian simulation | ✅ |

### Part II. Pattern Classification and Classical Machine Learning

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| II.0 to II.13 | Data toolkit to scaling | pandas and scikit-learn, k-NN, overfitting, linear and logistic regression, regularisation, metrics, trees, ensembles and boosting, SVMs, clustering and PCA, missing values, categories, scaling | ✅ |
| II.14 | Real data IV: outliers and imbalance | z-score, IQR, MAD, isolation forest, LOF, one-class SVM, SMOTE, class weights | ⬜ |
| II.15 | Real data V: feature selection and tuning | filters, mutual information, wrappers, randomised and Bayesian search, Optuna, one leak-free pipeline | ⬜ |
| II.16 | Time series and forecasting | lags, seasonality, stationarity, ARIMA, exponential smoothing, time-aware validation, gradient boosting for forecasts | ⬜ |
| II.17 | Recommender systems | popularity, collaborative filtering, matrix factorisation, implicit feedback, ranking metrics | ⬜ |
| II.18 | Interpretable ML | partial dependence, SHAP, LIME, counterfactuals, fairness metrics | ⬜ |

## Volume 2. Neurons

### Part III. The Artificial Neuron and Neural Networks

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| III.1 | [The artificial neuron](../part03-neural-networks/01_artificial_neuron_perceptron.ipynb) | neuron, perceptron rule, convergence, XOR, two layers | ✅ |
| III.2 | The multilayer network and backpropagation | activations (sigmoid, tanh, ReLU), backprop from scratch, gradient checking | ⬜ |
| III.3 | PyTorch properly | tensors, autograd, `nn.Module`, Dataset and DataLoader, the training loop, GPU and Apple MPS | ⬜ |
| III.4 | Training deep networks | initialisation, vanishing gradients, dropout, batch and layer normalisation, learning-rate schedules, early stopping | ⬜ |
| III.5 | TensorFlow and Keras, and JAX | the same network in each framework, when teams pick which | ⬜ |
| III.6 | Energy-based networks | Hopfield networks, Boltzmann and restricted Boltzmann machines, deep belief nets (history) | ⬜ |

### Part IV. Deep Learning for Vision: from pixels to the CNN family

Step by step: what an image is, then filters, then convolution, then each generation of networks. Vision
transformers come only after the transformer itself (Chapter VIII.6).

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| IV.1 | [How a computer sees an image](../part04-deep-vision/01_how_a_computer_sees.ipynb) | pixels, greyscale and colour (RGB, HSV), resolution, bit depth, brightness, contrast, histograms, thresholding, OpenCV and Pillow | ✅ |
| IV.2 | [Edges and filters](../part04-deep-vision/02_edges_and_filters.ipynb) | image gradients, kernels by hand (blur, sharpen, Sobel, Prewitt, Laplacian), filtering as convolution, Canny edges | ✅ |
| IV.3 | [Convolution and pooling](../part04-deep-vision/03_convolution_and_pooling.ipynb) | why sliding one filter everywhere helps, equivariance, padding and stride, weight sharing, max pooling, augmentation | ✅ |
| IV.4 | The convolutional network: LeNet to AlexNet | learned filters, stacking, training a CNN in PyTorch, Fashion-MNIST and CIFAR-10 | ⬜ |
| IV.5 | Going deeper: VGG16 and Inception | depth with 3x3 filters, VGG16 and VGG19, 1x1 convolutions, GoogLeNet | ⬜ |
| IV.6 | Residual networks and efficient CNNs | ResNet, DenseNet, MobileNet, EfficientNet, ConvNeXt | ⬜ |
| IV.7 | Transfer learning | pretrained backbones, fine-tuning, feature extraction, torchvision and timm | ⬜ |
| IV.8 | Object detection I | localisation, IoU, non-maximum suppression, R-CNN, Fast and Faster R-CNN | ⬜ |
| IV.9 | Object detection II: YOLO and SSD | one-stage detectors, anchors, YOLO versions, SSD, RetinaNet, mAP | ⬜ |
| IV.10 | Segmentation | FCN, U-Net, Mask R-CNN, SAM preview | ⬜ |
| IV.11 | Seeing inside the network | saliency, CAM and Grad-CAM, feature visualisation, style transfer, adversarial examples | ⬜ |
| IV.12 | Autoencoders and self-supervised learning | autoencoders (undercomplete, denoising, sparse), latent spaces, anomaly detection, SimCLR, DINO | ⬜ |

### Part V. Reinforcement Learning

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| V.1 | Bandits | exploration versus exploitation, epsilon-greedy, UCB, Thompson sampling | ⬜ |
| V.2 | Markov decision processes | states, actions, rewards, returns, Bellman equations, value and policy iteration | ⬜ |
| V.3 | Learning from experience | Monte Carlo, temporal difference, SARSA, Q-learning, Gymnasium | ⬜ |
| V.4 | Deep reinforcement learning: DQN | function approximation, experience replay, target networks, Atari | ⬜ |
| V.5 | Policy gradients | REINFORCE, baselines, actor-critic, A2C | ⬜ |
| V.6 | PPO and SAC | trust regions, clipping, entropy, continuous control, Stable-Baselines3 | ⬜ |
| V.7 | Planning and games | model-based RL, Monte Carlo tree search, AlphaGo, AlphaZero, MuZero | ⬜ |
| V.8 | RL meets language models | reward models, RLHF, GRPO and verifiable rewards (bridge to IX.4) | ⬜ |

## Volume 3. Language

### Part VI. Classic NLP

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| VI.1 | [Text as data](../part06-classic-nlp/01_text_as_data.ipynb) | characters, ASCII and Unicode, encodings, cleaning, regular expressions, tokenising, lowercasing, stop words, stemming and lemmatisation, NLTK and spaCy | ✅ |
| VI.2 | [Bags of words and TF-IDF](../part06-classic-nlp/02_bag_of_words_tfidf.ipynb) | bag of words, TF-IDF, naive Bayes, spam filtering | ✅ |
| VI.3 | Word embeddings | distributional meaning, word2vec, GloVe, fastText, analogies, bias in embeddings | ⬜ |
| VI.4 | Neural text classification | embeddings plus pooling, CNNs for text, sentiment on Sentiment140 | ⬜ |
| VI.5 | Sequence labelling | part-of-speech tagging, named entities, HMMs and CRFs | ⬜ |
| VI.6 | Subword tokenisation | BPE, WordPiece, unigram, tokenizer bias across languages (seed for IX.5) | ⬜ |
| VI.7 | Evaluating text | BLEU, ROUGE, METEOR, BERTScore, significance tests | ⬜ |

### Part VII. Sequences, Bottlenecks and Attention

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| VII.1 | Recurrent networks | RNNs, backprop through time, vanishing gradients | ⬜ |
| VII.2 | LSTM and GRU | gates, long memory, character language models | ⬜ |
| VII.3 | Sequence to sequence | encoder-decoder, teacher forcing, beam search, the bottleneck | ⬜ |
| VII.4 | Attention | Bahdanau and Luong attention, alignment, the step to transformers | ⬜ |

### Part VIII. Transformers: text, images and graphs

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| VIII.1 | Self-attention | queries, keys, values, scaled dot-product, masking | ⬜ |
| VIII.2 | The transformer block | multi-head and grouped-query attention, residuals, layer norm, feed-forward, positional encoding and RoPE | ⬜ |
| VIII.3 | Encoder, decoder, both | BERT-style, GPT-style, T5-style, which for which job | ⬜ |
| VIII.4 | A GPT from scratch | a small decoder trained on Tiny Shakespeare in PyTorch | ⬜ |
| VIII.5 | Making attention fast | O(n²) cost, FlashAttention, sparse and linear attention, state-space models (Mamba) | ⬜ |
| VIII.6 | [Vision transformers](../part08-transformers/06_vision_transformers.ipynb) | patches as tokens, attention for images, a tiny ViT against a CNN, DeiT, CLIP preview | ✅ |
| VIII.7 | Graph neural networks | graphs as data, message passing, GCN, GraphSAGE, GAT, transformers as graph networks, PyTorch Geometric | ⬜ |

### Part IX. Large Language Models

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| IX.1 | [Next-token prediction](../part09-llms/01_next_token_prediction.ipynb) | n-grams, sampling, temperature, perplexity, softmax table | ✅ |
| IX.2 | Pretrain once, use everywhere | GPT-1, BERT, encoder versus decoder, fine-tuning | ⬜ |
| IX.3 | Scale changes behaviour | GPT-2 and GPT-3, in-context learning, scaling laws, Chinchilla, emergence | ⬜ |
| IX.4 | From predictor to assistant | instruction tuning, RLHF, DPO, ChatGPT | ⬜ |
| IX.5 | Tokenisers in practice | BPE at scale, tiktoken, SentencePiece, special tokens, chat templates | ⬜ |
| IX.6 | Decoding and serving one model | greedy, beam, top-k, top-p, KV cache, speculative decoding | ⬜ |
| IX.7 | Fine-tuning on a budget | LoRA, QLoRA, PEFT, Hugging Face Transformers and TRL | ⬜ |
| IX.8 | Compression | quantisation (int8, 4-bit, GPTQ, AWQ), GGUF, llama.cpp, Ollama, distillation, pruning | ⬜ |
| IX.9 | Bigger and longer | mixture of experts, long context, RoPE scaling, attention sinks | ⬜ |
| IX.10 | Reasoning models | chain of thought, test-time compute, RL with verifiable rewards | ⬜ |
| IX.11 | Evaluating LLMs | benchmarks, contamination, LLM-as-judge, human evaluation | ⬜ |

### Part X. Generative AI beyond Text

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| X.1 | [Learning to generate](../part10-generative-ai/01_learning_to_generate.ipynb) | density estimation, sampling, Gaussian mixtures, memorisation checks | ✅ |
| X.2 | Variational autoencoders | latent variables, ELBO, reparameterisation, beta-VAE | ⬜ |
| X.3 | GANs | generator and discriminator, minimax, DCGAN, conditional GANs, mode collapse, WGAN, StyleGAN | ⬜ |
| X.4 | Normalising flows | change of variables, RealNVP, flow matching | ⬜ |
| X.5 | Diffusion models | forward noising, DDPM from scratch, DDIM, classifier-free guidance | ⬜ |
| X.6 | Latent diffusion and text-to-image | Stable Diffusion, VAEs plus U-Nets plus text encoders, ControlNet, LoRA for images, diffusers | ⬜ |
| X.7 | Multimodal models | CLIP, image captioning, vision-language models (LLaVA), evaluation | ⬜ |
| X.8 | Audio and video | speech recognition (Whisper), text to speech, music, video generation | ⬜ |
| X.9 | World models and JEPA | predicting in representation space, I-JEPA, V-JEPA | ⬜ |

## Volume 4. Building

### Part XI. Embeddings, Vector Databases and RAG

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| XI.1 | Embeddings for search | sentence embeddings, cosine, the cosine trap, BM25 | ⬜ |
| XI.2 | Vector databases | FAISS, HNSW, ChromaDB, pgvector in PostgreSQL, Redis and MongoDB Atlas vector search | ⬜ |
| XI.3 | Retrieval-augmented generation | chunking, retrieval, grounding, chat with your PDF | ⬜ |
| XI.4 | Better retrieval | hybrid search, re-ranking with cross-encoders, query rewriting, GraphRAG | ⬜ |
| XI.5 | Evaluating RAG | faithfulness, context precision and recall, RAGAS | ⬜ |

### Part XII. LLM Application Engineering

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| XII.1 | Prompting | zero-shot, few-shot, chain of thought, system prompts | ⬜ |
| XII.2 | Structured output and function calling | JSON schemas, Pydantic, tool calls | ⬜ |
| XII.3 | LangChain and LCEL | chains, prompt templates, memory, LlamaIndex | ⬜ |
| XII.4 | Guardrails and security | prompt injection, spotlighting, output guards, secret isolation, RAG poisoning | ⬜ |
| XII.5 | Text to SQL | LLMs over PostgreSQL and MySQL, schema linking, safety | ⬜ |

### Part XIII. Agents and Multi-Agent Systems

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| XIII.1 | What an agent is | perception, planning, action, workflow versus agency | ⬜ |
| XIII.2 | ReAct and tool use | reasoning and acting loops, Reflexion | ⬜ |
| XIII.3 | LangGraph | state machines, memory, human in the loop | ⬜ |
| XIII.4 | Multi-agent patterns | CrewAI, AutoGen, Microsoft Agent Framework, Google ADK, orchestration patterns | ⬜ |
| XIII.5 | Protocols | MCP, A2A | ⬜ |

### Part XIV. Skills and Context Engineering

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| XIV.1 | Context windows and memory | what fits, summarising, long-term memory stores (Redis, PostgreSQL, vector) | ⬜ |
| XIV.2 | Context engineering | retrieval, compression, ordering, caching | ⬜ |
| XIV.3 | Skills | packaging reusable know-how for agents | ⬜ |

### Part XV. Production: software engineering, MLOps, LLMOps and the cloud

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| XV.1 | Code that lasts | packaging, tests with pytest, type checking, logging | ⬜ |
| XV.2 | Serving models | FastAPI, streaming, batching, vLLM, Ollama, prefix caching | ⬜ |
| XV.3 | Databases behind AI apps | PostgreSQL schemas and migrations, Redis caching and rate limiting, MongoDB for documents, semantic caching | ⬜ |
| XV.4 | Containers | Docker, Compose, images for GPUs, Kubernetes basics | ⬜ |
| XV.5 | CI/CD | GitHub Actions, testing agents, release pipelines | ⬜ |
| XV.6 | MLOps | MLflow, DVC, model registry, feature stores, retraining | ⬜ |
| XV.7 | Data pipelines | ETL, Airflow, Kafka, Spark, BigQuery | ⬜ |
| XV.8 | Monitoring | Prometheus, Grafana, tracing, LangSmith, drift | ⬜ |
| XV.9 | AWS | S3, EC2, Lambda, IAM, SageMaker, Bedrock | ⬜ |
| XV.10 | Google Cloud | Cloud Storage, Cloud Run, GKE, Vertex AI, BigQuery, Gemini API | ⬜ |
| XV.11 | Azure | Azure AI Foundry, Azure OpenAI, AKS, App Service | ⬜ |
| XV.12 | Cost, governance and responsible AI | cost control, A/B tests, privacy and the DPDP Act, model cards, audits | ⬜ |

### Part XVI. Interview Track and Capstones

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| XVI.1 | ML system design | requirements, data, models, serving, monitoring, trade-offs | ⬜ |
| XVI.2 | SQL and coding interviews | SQL patterns, Python and data-structure questions | ⬜ |
| XVI.3 | Capstones | RAHAT flood control room, PR Review Crew, Hack ShopMate | ⬜ |
| XVI.4 | Reading papers and what comes next | reading research, reproducing results, AI safety and alignment, open problems | ⬜ |
