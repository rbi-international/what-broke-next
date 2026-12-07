# Part VIII. Transformers

**Driving problem:** recurrent networks read one word at a time and forget the start of long inputs; convolutions see
only a small window. Attention lets every token look at every other token in one step.

Chapters VIII.1 to VIII.5 build the transformer for text (self-attention, the block, encoders and decoders, a GPT from
scratch, fast attention); VIII.6 and VIII.7 carry it to images and graphs. Every model is built **from scratch in NumPy
first**, then with PyTorch, and the two must agree. Data notes: [data/README.md](data/README.md).

| # | Notebook | What broke | What fixes it | Libraries introduced |
| --- | --- | --- | --- | --- |
| VIII.1 to VIII.5 | Self-attention to a GPT from scratch | | Planned | PyTorch |
| VIII.6 | [Vision transformers](06_vision_transformers.ipynb) | A CNN's view grows a few pixels per layer; locality is assumed, not learned | Receptive field (derived), patches as tokens, attention by hand and from NumPy matching PyTorch, the square-root scaling (derived), multi-head cost (derived), a transformer block checked against NumPy, a tiny ViT against a small CNN at three data sizes with McNemar, attention maps, position embeddings | `F.scaled_dot_product_attention`, `nn.LayerNorm`, `nn.GELU`, AdamW |
| VIII.7 | Graph neural networks | Grids and sequences are not the only shapes data takes | Planned: message passing, GCN, GraphSAGE, GAT | PyTorch Geometric |
