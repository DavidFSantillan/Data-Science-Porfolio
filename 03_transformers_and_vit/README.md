# 🤖 Module 3 — Transformers & Vision Transformers (ViT)

> From the original "Attention Is All You Need" insight to state-of-the-art Vision Transformers — this module builds transformer architectures from the ground up in both Keras and PyTorch.

---

## 📓 Notebooks

| Notebook | Framework | Focus |
|----------|-----------|-------|
| `m03_n01_lab_m3l1_vision_transformers_in_keras.ipynb` | PyTorch | Multi-head self-attention, positional encoding, encoder blocks |
| `m03_n02_lab_m3l2_vision_transformers_in_pytorch.ipynb` | Keras/TF | ViT patch embedding, MLP head, fine-tuning on image datasets |
| `m03_n03_review_lab_building_advanced_transformers.ipynb` | PyTorch | ViT from scratch — `nn.MultiheadAttention`, class tokens, positional embeddings |

---

## 🧠 Skills Covered

### Transformer Core
- **Self-attention mechanism** — Q, K, V matrices, scaled dot-product attention
- **Multi-head attention** — parallel attention heads, concatenation and projection
- **Positional encoding** — sinusoidal and learned positional embeddings
- **Feed-forward sublayers** — LayerNorm, residual connections, GELU activations
- **Full encoder stack** — stacking N transformer blocks

### Vision Transformer (ViT)
- **Patch embedding** — splitting images into fixed-size patches, linear projection to embedding dim
- **Class token** — prepended `[CLS]` token for classification
- **Learnable positional embedding** — 1D positional encoding for patch sequences
- **MLP classification head** — final layer norm + linear projection
- **Fine-tuning strategy** — pre-trained vs. training from scratch

### Framework Comparison
- Keras: `layers.MultiHeadAttention`, functional API for transformers
- PyTorch: `nn.MultiheadAttention`, custom module composition

---

## 💡 Key Insight

> ViTs reframe image understanding as a sequence modelling problem. Understanding this architectural shift is essential for working with modern foundation models (CLIP, DINOv2, SAM).

---

## 🔗 Related Modules

- [CNN & NN](../02_deep_learning_cnn_nn/) — what ViTs improve upon
- [Computer Vision & Multimodal](../06_computer_vision_multimodal/) — CNN-ViT hybrid architectures
- [NLP, RAG & Embeddings](../05_nlp_rag_embeddings/) — transformer backbone for language models
