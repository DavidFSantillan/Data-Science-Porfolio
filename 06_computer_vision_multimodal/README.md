# 👁️ Module 6 — Computer Vision & Multimodal AI

> Advanced computer vision at the intersection of CNNs, Vision Transformers, and multimodal understanding — including satellite imagery classification and image captioning.

---

## 📓 Notebooks

| Notebook | Architecture | Task |
|----------|-------------|------|
| `m06_n01_final_project_classification_and_captioning.ipynb` | CNN + ViT hybrid | Satellite / aerial image land-use classification |
| `m06_n02_final_project_classification_and_captioning_1.ipynb` | CNN encoder + Transformer decoder | Joint image classification and natural language captioning |
| `m06_n03_lab_m4l1_land_classification_cnn_vit_integration_evaluation.ipynb` | CNN encoder + Transformer decoder | Extended variant — ablation study, beam search decoding |

---

## 🧠 Skills Covered

### CNN-ViT Hybrid Architecture
- **Feature extraction** — CNN backbone (ResNet-style) producing spatial feature maps
- **Patch tokenisation from CNN features** — bridging convolutional and attention representations
- **ViT encoder on top of CNN** — leveraging global attention for scene-level understanding
- **Integration strategies** — early fusion, late fusion, feature pyramid approaches
- **Evaluation** — accuracy, mIoU, confusion matrix for multi-class land-cover scenes

### Image Captioning (Encoder-Decoder)
- **CNN encoder** — extract visual features into a fixed embedding
- **Transformer decoder** — autoregressive caption generation, cross-attention over image features
- **Beam search** — decoding strategy for higher-quality captions vs. greedy decoding
- **BLEU / ROUGE metrics** — evaluating caption quality

### Remote Sensing & Geospatial CV
- **Land-use classification** — urban, forest, water, agricultural scene types
- **Small dataset strategies** — transfer learning, data augmentation for satellite imagery
- **Class distribution** — handling class imbalance in geospatial datasets

---

## 📐 Architecture Diagram

```
CNN-ViT Hybrid (Classification):
Image → [CNN Backbone] → Feature Maps
                              ↓
                   [Patch Projection]
                              ↓
                   [ViT Transformer Encoder]
                              ↓
                   [CLS token → MLP Head] → Class Label

Image Captioning (Encoder-Decoder):
Image → [CNN Encoder] → Visual Embedding
                              ↓
                   [Transformer Decoder] ← [Token Embeddings]
                              ↓
                   [Linear + Softmax] → Caption Tokens
```

---

## 💡 Key Insight

> Hybrid CNN-ViT models consistently outperform pure CNNs on complex scene understanding tasks because CNNs capture local textures efficiently while ViTs model global context through self-attention.

---

## 🔗 Related Modules

- [CNN & NN](../02_deep_learning_cnn_nn/) — CNN backbone fundamentals
- [Transformers & ViT](../03_transformers_and_vit/) — ViT component understanding
- [Data Loading & Augmentation](../01_data_loading_augmentation/) — augmentation strategies used here
