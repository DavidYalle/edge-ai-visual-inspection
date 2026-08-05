# Artificial Intelligence Module

| Item | Information |
|------|-------------|
| Module | Artificial Intelligence |
| Version | v0.1 |
| Status | 🟡 In Development |
| Owner | AI Team |
| Platform | STM32MP257F-DK |

---

# 📖 Description

This module is responsible for automatically determining whether an electrolytic capacitor is **Good** or **Defective** using Edge Artificial Intelligence.

The AI model receives a preprocessed image from the Computer Vision module and performs binary classification directly on the STM32MP257F-DK without relying on cloud computing.

---

# 🎯 Objective

Develop, train, optimize and deploy an Edge AI model capable of classifying electrolytic capacitors in real time with high accuracy.

---

# 📂 Directory Structure

```text
ai/
│
├── dataset/         # Training images
├── training/        # Model training scripts
├── inference/       # AI inference
├── models/          # Trained models
└── evaluation/      # Performance evaluation
```

---

# 🏗️ Architecture

The AI pipeline consists of five stages:

1. Dataset Preparation
2. Model Training
3. Model Optimization
4. Edge Deployment
5. Real-Time Inference

---

# ⚙️ Main Responsibilities

## Dataset

Create and organize the dataset containing:

- Good capacitors
- Defective capacitors

---

## Training

Train the classification model using the prepared dataset.

Possible models:

- MobileNet
- EfficientNet Lite
- Custom CNN

The final architecture will be selected after evaluating accuracy, inference time and memory usage.

---

## Optimization

Convert the trained model into a format suitable for embedded execution.

Possible optimizations include:

- Quantization
- Model compression
- TensorFlow Lite conversion

---

## Inference

Execute the optimized model on the STM32MP257F-DK.

Output classes:

- Good
- Defective

---

## Evaluation

Evaluate model performance using metrics such as:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Inference Time

---

# 🔄 Workflow

1. Receive image from Computer Vision.
2. Load AI model.
3. Execute inference.
4. Predict capacitor condition.
5. Return prediction.
6. Store result in database.
7. Display result on Dashboard.

---

# 📡 Communication

Receives:

- Preprocessed image from Computer Vision.

Sends:

- Classification result to Backend.
- Confidence score.
- Processing time.

---

# 📋 Planned Features

| Feature | Status |
|----------|--------|
| Dataset Definition | ✅ Defined |
| Binary Classification | ✅ Defined |
| Model Training | 🟡 Pending |
| TensorFlow Lite Conversion | 🟡 Pending |
| Edge Deployment | 🟡 Pending |
| Performance Evaluation | 🟡 Pending |

---

# 👨‍💻 Responsible

Artificial Intelligence Team

---

# 🔗 Related Modules

- Computer Vision
- Backend
- Firmware

---

# 📈 Development Progress

- [x] AI architecture defined
- [x] Classification strategy defined
- [ ] Dataset acquisition
- [ ] Model training
- [ ] Model optimization
- [ ] Edge deployment
- [ ] Validation with real capacitors

---

# 📝 Notes

The first project version focuses on binary classification:

- Good capacitor
- Defective capacitor

Future versions may include multiclass classification capable of identifying specific defect types such as damaged sleeve, incorrect polarity, missing component, or physical deformation.