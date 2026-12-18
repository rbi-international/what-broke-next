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
| 0.1 | [Installing Anaconda and creating Python environments](../part00-workbench/01_anaconda_and_environments.ipynb) | conda, environments, why "works on my laptop" breaks | ✅ |
| 0.2 | [pip, virtual environments and project files](../part00-workbench/02_pip_venv_and_project_files.ipynb) | pip, venv, requirements, pyproject.toml | ✅ |
| 0.3 | [Writing Python the standard way](../part00-workbench/03_python_style_pep8_and_ruff.ipynb) | PEP 8, PEP 257, PEP 484, Ruff | ✅ |
| 0.4 | [Git from zero](../part00-workbench/04_git_basics.ipynb) | init, add, commit, log, diff, undo | ✅ |
| 0.5 | [Branches, merging, conflicts and rebase](../part00-workbench/05_git_branches_merge_rebase.ipynb) | branching, merging, conflicts, rebase | ✅ |
| 0.6 | [GitHub and teamwork](../part00-workbench/06_github_teamwork_push_pull_pr.ipynb) | clone, push, pull, pull requests, review | ✅ |
| 0.7 | [Setting up VS Code for Python, notebooks and Git](../part00-workbench/07_vscode_setup.ipynb) | editor, debugger, notebooks, Git in the editor | ✅ |
| 0.8 | [Python essentials for AI](../part00-workbench/08_python_essentials_for_ai.ipynb) | types, functions, classes, comprehensions, files, errors, typing | ✅ |
| 0.9 | [The command line and Linux](../part00-workbench/09_command_line_and_linux.ipynb) | shell, files, pipes, processes, SSH, environment variables, permissions, cron | ✅ |
| 0.10 | [Jupyter, Colab and GPUs](../part00-workbench/10_jupyter_colab_and_gpus.ipynb) | notebooks and hidden state, Colab, Kaggle, checking CUDA, GPU memory, cloud GPU basics | ✅ |
| 0.11 | [SQL I: asking questions of a table](../part00-workbench/11_sql_one_asking_questions.ipynb) | SQLite, keys, SELECT, WHERE, ORDER BY, GROUP BY, HAVING, JOINs, parameters | ✅ |
| 0.12 | [SQL II: thinking in sets](../part00-workbench/12_sql_two_thinking_in_sets.ipynb) | subqueries, CTEs, window functions, NULLs, indexes, query plans, SQL from pandas | ✅ |
| 0.13 | [PostgreSQL and MySQL](../part00-workbench/13_postgresql_and_mysql.ipynb) | servers and clients, schemas, keys, normalisation, transactions (ACID), lost updates, roles, PostgreSQL versus MySQL, psycopg, SQLAlchemy | ✅ |
| 0.14 | [NoSQL: MongoDB and Redis](../part00-workbench/14_nosql_mongodb_and_redis.ipynb) | documents versus tables, MongoDB queries and aggregation, Redis keys, caching, expiry, queues, leaderboards; CAP and when to pick which | ✅ |
| 0.15 | [Portfolio project: a reproducible, reviewed Python project](../part00-workbench/15_portfolio_project.ipynb) | environment file, tests, CI, README with results, pull-request history, a ten-point checker; uses every tool of Part 0 | ✅ |

### Part I. The Language of Learning: maths and statistics for AI

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| I.1 | [Vectors and matrices as data](../part01-maths/01_vectors_norms_dot_product_cosine.ipynb) | dot product, norms, cosine similarity | ✅ |
| I.2 | [Matrix operations, inverse, determinant and rank](../part01-maths/02_matrix_operations_inverse_rank.ipynb) | and the idea behind LoRA | ✅ |
| I.3 | [Eigenvectors, eigenvalues and the SVD](../part01-maths/03_eigenvectors_svd_compression.ipynb) | and how a photo shrinks | ✅ |
| I.4 | [Derivatives, gradients and the chain rule](../part01-maths/04_derivatives_gradients_chain_rule.ipynb) | how a model knows which way to learn | ✅ |
| I.5 | [Probability and Bayes' theorem](../part01-maths/05_probability_bayes.ipynb) | how a model should change its mind | ✅ |
| I.6 | [Entropy, cross-entropy and KL divergence](../part01-maths/06_entropy_cross_entropy_kl.ipynb) | how wrong is a probability? | ✅ |
| I.7 | [Optimisation, from gradient descent to Adam](../part01-maths/07_optimisation_sgd_momentum_adam.ipynb) | how to walk downhill fast | ✅ |
| I.8 | [Describing data](../part01-maths/08_describing_data_statistics.ipynb) | averages, spread, shape, the bell curve | ✅ |
| I.9 | [From a sample to a decision](../part01-maths/09_sample_to_decision_inference.ipynb) | confidence intervals, tests, A/B experiments | ✅ |
| I.10 | [Bayesian statistics, distributions and simulation](../part01-maths/10_bayesian_statistics_simulation.ipynb) | Bayesian statistics, distributions, simulation | ✅ |

### Part II. Pattern Classification and Classical Machine Learning

| # | Chapter | Covers | Status |
| --- | --- | --- | --- |
| II.0 | [The data toolkit](../part02-classical-ml/00_data_toolkit_pandas_sklearn.ipynb) | pandas, Matplotlib, the scikit-learn pattern | ✅ |
| II.1 | [The pattern problem and k-nearest neighbours](../part02-classical-ml/01_pattern_problem_knn.ipynb) | k-nearest neighbours, distances, scaling | ✅ |
| II.2 | [Training, testing and overfitting](../part02-classical-ml/02_training_testing_overfitting.ipynb) | splits, cross-validation, grid search, leakage | ✅ |
| II.3 | [Linear regression](../part02-classical-ml/03_linear_regression.ipynb) | least squares, gradient, R², residuals | ✅ |
| II.4 | [Logistic regression](../part02-classical-ml/04_logistic_regression.ipynb) | sigmoid, log loss, odds, calibration | ✅ |
| II.5 | [Regularisation](../part02-classical-ml/05_regularisation_ridge_lasso.ipynb) | ridge, lasso, bias and variance | ✅ |
| II.6 | [Evaluation metrics](../part02-classical-ml/06_evaluation_metrics.ipynb) | precision, recall, F1, ROC, thresholds | ✅ |
| II.7 | [Decision trees](../part02-classical-ml/07_decision_trees.ipynb) | Gini, information gain, pruning | ✅ |
| II.8 | [Ensembles](../part02-classical-ml/08_ensembles_forests_boosting.ipynb) | random forest, AdaBoost, gradient boosting, XGBoost, LightGBM, CatBoost | ✅ |
| II.9 | [Support vector machines](../part02-classical-ml/09_svm_kernels.ipynb) | margins, hinge loss, kernels, SMO | ✅ |
| II.10 | [Unsupervised learning](../part02-classical-ml/10_unsupervised_clustering_pca.ipynb) | k-means, hierarchical, DBSCAN, PCA | ✅ |
| II.11 | [Real data I, missing values](../part02-classical-ml/11_missing_values.ipynb) | MCAR, MAR, MNAR, imputation | ✅ |
| II.12 | [Real data II, categorical features](../part02-classical-ml/12_categorical_features.ipynb) | one-hot, ordinal, target encoding, hashing | ✅ |
| II.13 | [Real data III, scaling and transformations](../part02-classical-ml/13_scaling_transformations.ipynb) | standardisation, robust scaling, Box-Cox, cyclic features | ✅ |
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
| IX.4 | [From predictor to assistant](../part09-llms/04_from_predictor_to_assistant.ipynb) | chat templates, instruction tuning (SFT), reward models, RLHF, DPO, ChatGPT | ✅ |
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
| XII.1 | [Prompting](../part12-llm-apps/01_prompting.ipynb) | zero-shot, few-shot, label definitions, prompt sensitivity, chain of thought, self-consistency, temperature, prompt injection | ✅ |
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
