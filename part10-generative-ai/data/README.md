# Data for Part X

**`fashion_mnist_small.npz`**: a random subset of **Fashion-MNIST** (Xiao, Rasul and Vollgraf, Zalando Research,
2017): 28 by 28 greyscale pictures of clothing in 10 classes (T-shirt, trouser, pullover, dress, coat, sandal, shirt,
sneaker, bag, ankle boot). The subset keeps 10,000 of the 60,000 training images and 2,000 of the 10,000 test images,
chosen with seed 0, to keep the repository small. Arrays: `train_images`, `train_labels`, `test_images`,
`test_labels` (images as integers 0 to 255). Licence: MIT. Source: github.com/zalandoresearch/fashion-mnist.

**`old_faithful.csv`**: 272 eruptions of the Old Faithful geyser in Yellowstone National Park: eruption length in
minutes and waiting time to the next eruption in minutes. This is the `faithful` data set distributed with R (from
Härdle, 1991), copied from the Rdatasets collection (github.com/vincentarelbundock/Rdatasets).
