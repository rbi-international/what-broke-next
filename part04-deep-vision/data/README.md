# Data for Part IV

**`doodles.npz`**: 5,000 doodles from Google's **Quick, Draw!** dataset, 500 each of 10 classes (cat, pizza,
rainbow, bicycle, banana, ice cream, umbrella, snowman, guitar, octopus), drawn by players of the online game in about
20 seconds each and rendered at 28 by 28 pixels (white strokes on black). Chosen at random with seed 0 from the test
split of the `Xenova/quickdraw-small` copy on Hugging Face. Arrays: `images` (integers 0 to 255), `labels`, `names`.
Licence: CC BY 4.0, Google (github.com/googlecreativelab/quickdraw-dataset).

Chapter IV.1 uses scikit-learn's built-in handwritten digits, which need no file.
