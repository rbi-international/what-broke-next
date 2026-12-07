# Part III. The Artificial Neuron and Neural Networks

**Driving problem:** every model in Part II needs a person to choose its features, and a single straight line cannot
even learn "exactly one of two". Neural networks stack simple units and learn the features themselves.

Every network is built **from scratch in NumPy first**, then with scikit-learn or PyTorch, and the two must agree.
PyTorch makes its first short appearance in III.1 and is introduced properly in III.2. Notebooks run on a CPU; with
an NVIDIA GPU (or Apple silicon) the later chapters use it automatically.

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| III.1 | [The artificial neuron](01_artificial_neuron_perceptron.ipynb) | Models need hand-made features; one unit is a line | The neuron as a dot product and a step, its line (derived), Rosenblatt's rule by hand and from scratch matching scikit-learn (step derived as SGD), Novikoff's convergence bound (derived and checked), non-separable data and the averaged perceptron, a bootstrap and cross-validated check, XOR impossible (derived) and solved with two layers, perceptron, hinge and logistic losses | `Perceptron`, first look at `torch.nn.Linear` |
| III.2 | The multilayer network and backpropagation | Hidden weights cannot be learned by the perceptron rule | Coming next: smooth activations, backpropagation from scratch, PyTorch autograd, training an MLP | PyTorch |
