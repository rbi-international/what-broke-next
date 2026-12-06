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
| I.5 | Probability and Bayes' theorem | Coming next | | Naive Bayes, language models |
| I.6 | Entropy, cross-entropy and KL divergence | Planned | | Loss functions, RLHF, distillation |
| I.7 | Optimization: gradient descent to Adam | Planned | | Training every model |

Requirements: the Part 0 environment (`numpy`, `matplotlib`). Run notebooks from this folder with the
`what-broke-next` kernel.
