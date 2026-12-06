# Part I. The Language of Learning: maths for AI

**Driving problem:** every model in this book, from a perceptron to a transformer, is written in vectors,
matrices, derivatives and probabilities. Without them, every later formula is unreadable.

Each chapter teaches only the maths that later chapters use. Every concept is picture-first: a concept card with
real numbers, then plain words, a worked example by hand, the formula, and the same example in NumPy.

| # | Notebook | What broke | What fixes it | Used later in |
| --- | --- | --- | --- | --- |
| I.1 | [Vectors, norms, dot product, cosine similarity](01_vectors_norms_dot_product_cosine.ipynb) | Exact matching cannot say *how* similar two things are | Vectors, distances, cosine similarity, matrices as data | k-NN, neural layers, embeddings, vector databases, attention |
| I.2 | [Matrix operations, inverse, determinant and rank](02_matrix_operations_inverse_rank.ipynb) | We can combine matrices but not undo or compress them | Inverse, determinant, rank, low-rank factorization | Linear regression, LoRA and QLoRA |
| I.3 | [Eigenvectors, eigenvalues and the SVD](03_eigenvectors_svd_compression.ipynb) | Low rank can be stored cheaply, but we cannot find the best low-rank copy of a real matrix | Eigenvectors, covariance and PCA, SVD, truncated SVD | PCA, compression, LSA and embeddings, recommenders, LoRA rank choice |
| I.4 | [Derivatives, gradients and the chain rule](04_derivatives_gradients_chain_rule.ipynb) | Weights must be found, not handed over, and trying values one by one is hopeless | Derivatives, gradients, gradient descent, chain rule, backpropagation | Training every neural network, PyTorch autograd, vanishing gradients |
| I.5 | [Probability and Bayes' theorem](05_probability_bayes.ipynb) | A score between 0 and 1 is not a probability, and confident models can be confidently wrong | Counting rules, conditional probability, Bayes, Naive Bayes, softmax and temperature | Naive Bayes, calibration, LLM sampling |
| I.6 | [Entropy, cross-entropy and KL divergence](06_entropy_cross_entropy_kl.ipynb) | Squared error is the wrong loss for probabilities and learns slowly when confidently wrong | Surprise, entropy, cross-entropy, KL divergence, perplexity | Every classifier and LLM loss, distillation, RLHF, scaling laws |
| I.7 | [Optimisation: gradient descent to Adam](07_optimisation_sgd_momentum_adam.ipynb) | Full-batch descent is too slow, zigzags in narrow valleys and uses one step size for every weight | Learning rate, mini-batch SGD, momentum, Adam and AdamW, schedules, clipping | Training every model in the book |
| I.8 | [Describing data: averages, spread, shape and the bell curve](08_describing_data_statistics.ipynb) | One average hides the crowd: a brochure mean of 13.1 lakh when most students get about 4.5 | Mean versus median (derived), variance, percentiles and outliers, correlation (derived as a cosine), binomial, Poisson and normal (derived), law of large numbers, central limit theorem, standard error | Every metric, error bar and benchmark comparison; I.9; conformal prediction; quantization outliers |
| I.9 | [From a sample to a decision: intervals, tests and A/B experiments](09_sample_to_decision_inference.ipynb) | Is 75.2% really better than 72.6%? A number from a sample hides its doubt | Confidence intervals (derived), bootstrap, p-values, t and chi-square tests, McNemar's paired test, A/B tests and sample size (derived), multiple comparisons, Simpson's paradox, maximum likelihood | Every model comparison, A/B tests, eval error bars, conformal prediction |
| I.10 | [Bayesian statistics, distributions and simulation](10_bayesian_statistics_simulation.ipynb) | 7 of 10 students is too little data for an interval, and some sums cannot be done by hand | Beta-binomial updating (derived), credible intervals, MAP equals regularisation (derived), exponential and log-normal (derived), permutation and rank tests, Cohen's d, Monte Carlo, Thompson sampling | Regularisation (II.5), Naive Bayes, bandits and RL, MC dropout, diffusion models |

Requirements: the Part 0 environment (`numpy`, `matplotlib`, and `scipy` from Chapter I.8). Run notebooks from this folder with the
`what-broke-next` kernel.
