# Part IV. Deep Learning for Vision

**Driving problem:** a model that reads pixels one by one fails as soon as the picture moves by one pixel, and
nobody can hand-design the features that tell a cat from a dog.

The Part climbs one step at a time: what an image is, then edges and filters, then convolution, then each generation
of convolutional networks. Every idea is built **from scratch in NumPy first**, then with OpenCV, SciPy or PyTorch, and
the results must agree. The chapters run on a CPU; with an NVIDIA GPU (or Apple silicon) PyTorch uses it
automatically. Vision transformers come after the transformer itself, in Chapter VIII.6.

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| IV.1 | [How a computer sees an image](01_how_a_computer_sees.ipynb) | A picture is not a number; adding 100 turns white into black | Pixels and bit depth (levels and bytes derived), RGB channels, greyscale weights (derived) matching OpenCV and Pillow, the BGR trap, HSV (derived), resolution and posterisation, uint8 wrap-around (derived), contrast stretching, histogram equalisation (derived) matching OpenCV, Otsu's threshold (derived) matching OpenCV, PNG versus JPEG | OpenCV (`cv2`), Pillow |
| IV.2 | [Edges and filters](02_edges_and_filters.ipynb) | A threshold glues the cat to the sofa and cannot separate coins on an uneven background | Edges as differences (central difference derived), kernels by hand and from scratch matching OpenCV, weight sums (derived), Gaussian blur and sharpening (derived), Sobel as blur times difference (derived), edge strength and direction, noise and Canny's four steps, coins by contours, a document scanner | `cv2.filter2D`, `cv2.Sobel`, `cv2.Canny`, `cv2.findContours`, scikit-image |
| IV.3 | [Convolution and pooling](03_convolution_and_pooling.ipynb) | A pixel model drops from 97% to 40% when digits move one pixel | Convolution by hand and from scratch matching SciPy and PyTorch, equivariance (derived), padding, stride and output size (derived), weight sharing (derived), max pooling and its limits (derived), a hand-made filter bank, augmentation, a McNemar check | `scipy.signal.correlate2d`, `torch.nn.functional.conv2d`, `max_pool2d` |
| IV.4 | The convolutional network: LeNet to AlexNet | Hand-made filters are the bottleneck | Coming next: learned filters, stacked layers, training a CNN in PyTorch | `torch.nn.Conv2d` |

The full plan for this Part (VGG16, ResNet, transfer learning, YOLO, U-Net, Grad-CAM, autoencoders) is in
[book/CONTENTS.md](../book/CONTENTS.md).
