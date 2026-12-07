# Part VI. Classic NLP

**Driving problem:** a model can only multiply numbers, and a sentence is not a number.

Every method is built **from scratch in NumPy first**, then with scikit-learn (and later PyTorch, spaCy and NLTK), and
the two must agree. Data notes: [data/README.md](data/README.md).

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| VI.1 | [Text to numbers](01_text_to_numbers.ipynb) | Keyword rules block real messages and miss 40% of spam | Duplicates and leakage, tokenising, bag of words matching scikit-learn, sparsity (derived), TF-IDF by hand and from scratch (idf derived as surprise), cosine search, naive Bayes from scratch matching scikit-learn (derived), tuned logistic regression, a bootstrap check, bigrams and what a bag loses | `CountVectorizer`, `TfidfVectorizer`, `MultinomialNB` |
| VI.2 | Word embeddings | "prize" and "reward" are unrelated columns | Coming next: word2vec, GloVe, fastText | |
