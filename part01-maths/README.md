# Part I. The Language of Learning: maths for AI

**Driving problem:** every model in this book, from a perceptron to a transformer, is written in vectors,
matrices, derivatives and probabilities. Without them, every later formula is unreadable.

Each chapter teaches only the maths that later chapters use, with one example worked by hand and the same example
in NumPy.

| # | Notebook | What broke | What fixes it | Used later in |
| --- | --- | --- | --- | --- |
| I.1 | [Vectors, norms, dot product, cosine similarity](01_vectors_norms_dot_product_cosine.ipynb) | Exact matching cannot say *how* similar two things are | Vectors, distances, cosine similarity, matrices as data | k-NN, neural layers, embeddings, vector databases, attention |
| I.2 | Matrix operations, inverse and rank | Coming next | | Linear regression, LoRA |
| I.3 | Eigenvectors and SVD | Planned | | PCA, compression |
| I.4 | Derivatives, gradients and the chain rule | Planned | | Backpropagation |
| I.5 | Probability and Bayes' theorem | Planned | | Naive Bayes, language models |
| I.6 | Entropy, cross-entropy and KL divergence | Planned | | Loss functions, RLHF, distillation |
| I.7 | Optimization: gradient descent to Adam | Planned | | Training every model |

Requirements: the Part 0 environment (`numpy`, `matplotlib`). Run notebooks from this folder with the
`what-broke-next` kernel.
