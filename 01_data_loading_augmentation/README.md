# 📦 Module 1 — Data Loading & Augmentation

> Efficient data pipelines are the foundation of every reliable ML system. This module covers both Keras and PyTorch data-loading patterns, transform pipelines, and memory vs. generator performance trade-offs.

---

## 📓 Notebooks

| Notebook | Framework | Key Concepts |
|----------|-----------|--------------|
| `m01_n01_1_3_2_datasets_and_transforms.ipynb` | PyTorch | `Dataset`, `DataLoader`, custom transforms, tensor preprocessing |
| `m01_n02_compare_memory_based_versus_generator_based_data_loading.ipynb` | PyTorch | Benchmarking memory-based vs. generator-based strategies, RAM profiling |
| `m01_n03_lab_m1l2_data_loading_and_augmentation_using_keras.ipynb` | Keras/TF | `ImageDataGenerator`, flow_from_directory, augmentation policies |
| `m01_n04_lab_m1l3_data_loading_and_augmentation_using_pytorch.ipynb` | PyTorch | `torchvision.transforms`, `Compose`, multi-worker loading |

---

## 🧠 Skills Covered

- **Custom Dataset classes** (`torch.utils.data.Dataset`) — implementing `__len__` and `__getitem__`
- **DataLoader tuning** — batch size, `num_workers`, `pin_memory`, shuffle strategies
- **Image augmentation** — flips, rotations, crops, color jitter, normalization
- **Keras pipelines** — `ImageDataGenerator` with real-time augmentation
- **Performance benchmarking** — measuring throughput of generator-based vs. in-memory loading

## 💡 Key Takeaway

> Generator-based loading is essential when the dataset exceeds available RAM. Understanding *why* and *when* to switch is a critical MLOps skill.

---

## 🔗 Related Modules

- [Deep Learning — CNN & NN](../02_deep_learning_cnn_nn/) — applies these data pipelines in training loops
- [Computer Vision & Multimodal](../06_computer_vision_multimodal/) — advanced augmentation for satellite imagery
