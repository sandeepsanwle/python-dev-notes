# 🧠 Deep Learning

> Neural networks that learn complex patterns from large data.

## 🎯 Overview

Deep Learning uses multi-layered neural networks to model complex patterns in images, text, audio, and more. TensorFlow and PyTorch are the leading frameworks.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[ML + Linear Algebra] --> B[Neural Networks]
    B --> C[TensorFlow / PyTorch]
    C --> D[CNNs - Vision]
    D --> E[RNN / LSTM - Sequences]
    E --> F[Transformers]
    F --> G[Transfer Learning]
    G --> H[Deployment]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | Perceptron, activation, forward/backprop, frameworks |
| Intermediate | CNNs, RNNs/LSTMs, regularization, optimization |
| Advanced | Transformers, transfer learning, fine-tuning, deployment |

## 🧠 Required Skills

- Strong ML foundations
- Linear algebra, calculus (gradients)
- PyTorch or TensorFlow
- GPU/training workflow basics

## 📚 Topic Notes

### Neural Networks
Layers of interconnected neurons with weights, biases, and activation functions. Trained via backpropagation + gradient descent to minimize a loss function.

### TensorFlow
Google's framework with Keras high-level API. Great for production, deployment (TF Serving, TFLite), and large-scale training.

### PyTorch
Meta's framework, dynamic computation graphs, Pythonic and research-favored. `torch.nn`, autograd, and a huge ecosystem.

```python
import torch.nn as nn
model = nn.Sequential(nn.Linear(10, 32), nn.ReLU(), nn.Linear(32, 1))
```

### CNN (Convolutional Neural Networks)
Specialized for images — convolution + pooling layers detect spatial features. Used in classification, detection, segmentation.

### RNN (Recurrent Neural Networks)
Process sequences (text, time series) by maintaining a hidden state. Struggle with long dependencies (vanishing gradients).

### LSTM
A gated RNN variant that captures long-range dependencies, mitigating vanishing gradients via cell state and gates.

### Transformers
Attention-based architecture that processes sequences in parallel — the foundation of modern NLP and LLMs (BERT, GPT).

### Transfer Learning
Reuse a pretrained model and fine-tune on your data — saves compute and data, boosts performance (e.g., ResNet, BERT).

## 🛠️ Recommended Projects

- Handwritten digit classifier (MNIST, CNN)
- Image classifier with transfer learning
- Sentiment analysis (RNN/Transformer)
- Fine-tune a pretrained model

## 🎤 Interview Topics

- Backpropagation & gradient descent
- Activation functions; vanishing/exploding gradients
- CNN vs RNN vs Transformer use cases
- Regularization (dropout, batch norm), overfitting
- Transfer learning & fine-tuning strategies

## 📦 Best Libraries

`torch`, `tensorflow`, `keras`, `torchvision`, `transformers`, `numpy`, `wandb`, `onnx`.

## ✅ Best Practices

- Normalize inputs; monitor training/validation curves.
- Use transfer learning when data is limited.
- Regularize (dropout, weight decay, early stopping).
- Use GPUs; track experiments.
- Start with proven architectures before custom designs.

---

[⬅️ Back to main README](../README.md)
