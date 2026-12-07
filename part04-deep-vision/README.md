# Part IV. Deep Learning: Vision, Depth and Representation

**Driving problem:** a model that reads pixels one by one fails as soon as the picture moves by one pixel, and
nobody can hand-design the features that tell a cat from a dog.

Every idea is built **from scratch in NumPy first**, then with SciPy or PyTorch, and the results must agree. The
chapters run on a CPU; with an NVIDIA GPU (or Apple silicon) PyTorch uses it automatically. Data: scikit-learn's
handwritten digits (UCI optical digits, CC BY 4.0) to start, bigger image sets in later chapters.

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| IV.1 | [Images and convolution](01_images_and_convolution.ipynb) | A pixel model drops from 97% to 40% when digits move one pixel | Images as arrays, convolution by hand and from scratch matching SciPy and PyTorch, equivariance (derived), padding, stride and output size (derived), weight sharing (derived), max pooling and its limits (derived), a hand-made filter bank, augmentation, a McNemar check | `scipy.signal.correlate2d`, `torch.nn.functional.conv2d`, `max_pool2d` |
| IV.2 | The convolutional network: LeNet to AlexNet | Hand-made filters are the bottleneck | Coming next: learned filters, stacked layers, training a CNN in PyTorch | `torch.nn.Conv2d` |
| IV.7 | Vision transformers | Convolutions build in locality; can a network learn to see without them? | Planned: images as sequences of patches, attention, a small ViT from scratch | |
