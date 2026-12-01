# 🚀 AeroVision — Bird vs Drone Classification & Object Detection

**Designed & Developed by Harshita Mishra**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Launch%20AeroVision-10B981?style=for-the-badge)](https://aerial-intelligence.streamlit.app/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/Harshita0412/AeroVision-Bird-Drone-Detection)

🌐 **Live Application:** https://aerial-intelligence.streamlit.app/

---

## 📌 Project Overview

AeroVision is a deep-learning-based computer vision application developed to distinguish between birds and drones in aerial images.

The project combines image classification and object detection techniques to identify aerial objects, classify them into their respective categories, and locate detected objects through bounding boxes.

AeroVision integrates a custom Convolutional Neural Network (CNN), MobileNetV2 transfer learning, and YOLOv8 object detection into an interactive Streamlit dashboard.

## ✨ Key Features

- **Image Classification:** Classifies uploaded images as Bird or Drone using MobileNetV2.
- **Object Detection:** Detects birds and drones using YOLOv8.
- **Bounding Box Visualization:** Displays detected objects with class labels and confidence scores.
- **Custom CNN:** Implements a CNN architecture for image classification.
- **Transfer Learning:** Uses ImageNet-pretrained MobileNetV2.
- **Model Comparison:** Compares the classification performance of Custom CNN and MobileNetV2.
- **Performance Analytics:** Presents model evaluation metrics and visualizations.
- **Interactive Dashboard:** Provides a user-friendly Streamlit interface.

## 🧠 Models Implemented

### 1. Custom Convolutional Neural Network (CNN)

A custom CNN architecture was developed using TensorFlow and Keras.

Architecture components:
- Convolutional layers
- ReLU activation
- Max pooling
- Fully connected dense layers
- Dropout regularization
- Sigmoid output layer

**Test Accuracy: 86.51%**

### 2. MobileNetV2 — Transfer Learning

MobileNetV2 was implemented using ImageNet-pretrained weights as the feature extraction backbone.

The base model was frozen, and custom classification layers were added for binary classification.

**Test Accuracy: 94.88%**

### 3. YOLOv8n — Object Detection

YOLOv8n was trained using an annotated bird and drone object-detection dataset.

It identifies objects and predicts their locations using bounding boxes.

**Independent Test Results:**

| Evaluation Metric | Result |
|---|---:|
| Precision | 89.60% |
| Recall | 82.80% |
| mAP@50 | 88.12% |
| mAP@50–95 | 70.75% |

*Classification accuracy and object-detection metrics represent different evaluation tasks.*

## 📊 Model Performance Summary

| Model | Evaluation Metric | Result |
|---|---|---:|
| Custom CNN | Test Accuracy | 86.51% |
| MobileNetV2 | Test Accuracy | 94.88% |
| YOLOv8n | Test mAP@50 | 88.12% |

MobileNetV2 achieved the highest classification accuracy among the two classification models.

## 📂 Dataset Information

### Classification Dataset

The classification dataset contains 3,319 images across two categories:

- Bird
- Drone

| Dataset Split | Images |
|---|---:|
| Training | 2,662 |
| Validation | 442 |
| Testing | 215 |
| **Total** | **3,319** |

### Object Detection Dataset

The annotated YOLOv8 dataset contains 3,226 images.

| Dataset Split | Images |
|---|---:|
| Training | 2,576 |
| Validation | 420 |
| Testing | 230 |
| **Total** | **3,226** |

The dataset was annotated using Roboflow with AI-assisted labeling and exported in YOLOv8 format.

**Object Classes:**
- Bird
- Drone

## 🛠️ Technologies & Tools

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow, Keras |
| Image Classification | Custom CNN, MobileNetV2 |
| Object Detection | YOLOv8 |
| Computer Vision | OpenCV |
| Dashboard | Streamlit |
| Data Visualization | Plotly, Matplotlib, Seaborn |
| Machine Learning Utilities | Scikit-learn |
| Dataset Annotation | Roboflow |
| Development Environment | Google Colab |

## 📁 Project Structure

```text
AeroVision-Bird-Drone-Detection/
│
├── app.py
├── mobilenetv2_best.keras
├── best.pt
├── README.md
├── requirements.txt
├── packages.txt
└── .gitignore
```

### Model Files

- `mobilenetv2_best.keras` — trained MobileNetV2 classification model.
- `best.pt` — trained YOLOv8 object detection model.
- `app.py` — Streamlit application.
- `requirements.txt` — Python dependencies.
- `packages.txt` — Linux system dependencies required by the deployment environment.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Harshita0412/AeroVision-Bird-Drone-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd AeroVision-Bird-Drone-Detection
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Install the required Linux system libraries when deploying on a compatible Linux environment:

```bash
sudo apt-get install libgl1 libglib2.0-0
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 🚀 Live Demo

Experience the AeroVision application:

### [🌐 Launch AeroVision — Live Application](https://aerial-intelligence.streamlit.app/)

Explore bird and drone classification, object detection, model comparisons, and performance analytics through the interactive dashboard.

## 👩‍💻 Developer

**Harshita Mishra**

Designed & Developed by Harshita Mishra.

GitHub: [Harshita0412](https://github.com/Harshita0412)

Project Repository: [AeroVision-Bird-Drone-Detection](https://github.com/Harshita0412/AeroVision-Bird-Drone-Detection)

---

© 2026 Harshita Mishra. All rights reserved.
