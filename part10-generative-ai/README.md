# Part X. Generative AI beyond Text

**Driving problem:** a classifier can say that a picture is a coat, but it cannot draw one. Generative models learn
where the data lives, well enough to make new examples, and must be checked for copying.

Every model is built **from scratch in NumPy first**, then with scikit-learn or PyTorch, and the two must agree. Data
notes: [data/README.md](data/README.md).

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| X.1 | [Learning to generate](01_learning_to_generate.ipynb) | Classifiers cannot create; copiers score perfectly on training data | Discriminative versus generative, Gaussian maximum likelihood (derived), EM for Gaussian mixtures from scratch matching scikit-learn (derived), held-out likelihood and BIC, a memoriser exposed, new Fashion-MNIST garments, a Mann-Whitney copying test, classifying with generative models | `GaussianMixture`, `KernelDensity`, `NearestNeighbors` |
| X.2 | Variational autoencoders | PCA plus bell curves make blurry garments | Coming next: encoder, decoder, ELBO, reparameterisation | PyTorch |
| X.3 | GANs | Likelihood training blurs | Planned: generator against discriminator, DCGAN, mode collapse | |
| X.5 | Diffusion models | GANs are unstable | Planned: forward noising, DDPM from scratch | |
