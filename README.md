# AeroVision — Bird vs Drone Classification & Detection

**Designed & Developed by Harshita Mishra**

AeroVision is a deep-learning-based computer vision application
designed to classify aerial images as birds or drones and detect
their locations using object detection.

## Features

- Bird vs Drone image classification using MobileNetV2.
- Object detection using YOLOv8.
- Bounding boxes, class labels and confidence scores.
- Custom CNN and MobileNetV2 model comparison.
- Model performance analytics and visualizations.
- Interactive Streamlit dashboard.

## Technologies Used

- Python
- TensorFlow / Keras
- MobileNetV2
- YOLOv8 (Ultralytics)
- Streamlit
- Plotly
- Scikit-learn
- OpenCV

## Model Performance

### Image Classification — MobileNetV2

| Metric | Result |
|---|---:|
| Test Accuracy | 94.88% |
| Test Loss | 0.1623 |
| Validation Accuracy | 93.21% |

### Image Classification — Custom CNN

| Metric | Result |
|---|---:|
| Test Accuracy | 86.51% |
| Test Loss | 0.3395 |

### Object Detection — YOLOv8n

| Metric | Test Result |
|---|---:|
| Precision | 89.60% |
| Recall | 82.80% |
| mAP@50 | 88.12% |
| mAP@50–95 | 70.75% |

*Classification accuracy and object-detection mAP are different
evaluation metrics and should not be compared directly.*

## Dataset

The classification dataset contained 3,319 images:

- Training: 2,662 images
- Validation: 442 images
- Testing: 215 images

The YOLOv8 dataset contained 3,226 annotated images:

- Training: 2,576 images
- Validation: 420 images
- Testing: 230 images

Classes: `bird`, `drone`.

## Project Structure

```text
AeroVision-Bird-Drone-Detection/
│
├── app.py
├── mobilenetv2_best.keras
├── best.pt
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Harshita0412/AeroVision-Bird-Drone-Detection.git
cd AeroVision-Bird-Drone-Detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Model Files

- `mobilenetv2_best.keras` — trained MobileNetV2 classification model.
- `best.pt` — trained YOLOv8 object detection weights.

The application expects these model files in the project directory.

## Developer

**Harshita Mishra**

Designed & Developed by Harshita Mishra.

---

© 2026 Harshita Mishra. All rights reserved.
