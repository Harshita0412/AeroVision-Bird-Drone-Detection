from pathlib import Path

import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="AeroVision | Harshita Mishra",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #07130F;
    --panel: #10231B;
    --panel2: #163126;
    --emerald: #10B981;
    --mint: #6EE7B7;
    --text: #F0FDF4;
    --muted: #A7C4B5;
    --border: #28523F;
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 0%, #163B2B 0%, #0B1B14 42%, #07130F 82%) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D2118, #091710) !important;
    border-right: 1px solid var(--border) !important;
}

[data-testid="stSidebar"] * {
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #C5DFD0 !important;
}

.block-container {
    max-width: 1500px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #F0FDF4 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.7px;
}

p, label, .stMarkdown, [data-testid="stCaptionContainer"] {
    color: #D1E5D9;
}

.hero {
    padding: 38px;
    border-radius: 24px;
    border: 1px solid #32664D;
    background: linear-gradient(120deg, #163B2B, #102B21 55%, #123A32);
    margin-bottom: 26px;
    box-shadow: 0 15px 45px rgba(0,0,0,.18);
}

.eyebrow {
    color: #6EE7B7;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2.5px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(34px, 5vw, 58px);
    line-height: 1.08;
    font-weight: 700;
    color: #FFFFFF;
    margin: 15px 0;
}

.hero-subtitle {
    color: #C1DCCB;
    font-size: 15px;
    line-height: 1.8;
    max-width: 680px;
}

.metric-card, .feature-card {
    background: linear-gradient(145deg, #142C21, #0F2119) !important;
    border: 1px solid #28523F !important;
    border-radius: 19px;
    padding: 23px;
    box-shadow: 0 10px 30px rgba(0,0,0,.16);
}

.metric-card {
    min-height: 135px;
}

.feature-card {
    min-height: 160px;
}

.metric-label {
    color: #91BCA4;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 34px;
    font-weight: 700;
    margin-top: 12px;
    color: #6EE7B7;
}

.metric-note, .feature-description {
    color: #A7C4B5;
    font-size: 13px;
    margin-top: 8px;
    line-height: 1.7;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    font-weight: 700;
    color: #F0FDF4;
    margin: 28px 0 15px;
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

.feature-name {
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 700;
}

.stButton > button {
    background: linear-gradient(100deg, #059669, #10B981) !important;
    border: 1px solid #34D399 !important;
    color: #FFFFFF !important;
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #047857 !important;
    border-color: #6EE7B7 !important;
}

[data-testid="stFileUploader"] {
    background: #10251B !important;
    border: 1px dashed #3A8A62 !important;
    border-radius: 18px;
    padding: 12px;
}

[data-testid="stFileUploader"] * {
    color: #E5F5EB !important;
}

[data-testid="stMetric"] {
    background: #10251B;
    border: 1px solid #28523F;
    padding: 16px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #F0FDF4 !important;
}

[data-testid="stAlert"] {
    background: #142C21 !important;
    border: 1px solid #28523F !important;
    color: #E5F5EB !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #28523F;
    border-radius: 12px;
}

hr {
    border-color: #28523F !important;
}

.footer {
    text-align: center;
    color: #91BCA4;
    font-size: 12px;
    padding: 30px 0 5px;
    border-top: 1px solid #28523F;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.markdown("## 🛰️ AeroVision")
    st.caption("INTELLIGENT AERIAL ANALYSIS")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Image Analysis",
            "Object Detection",
            "Model Analytics",
            "About"
        ],
        label_visibility="visible"
    )

    st.divider()
    st.markdown("**AI ENGINES**")
    st.caption("● MobileNetV2")
    st.caption("● YOLOv8n")
    st.divider()
    st.caption("Designed & Developed by")
    st.markdown("**Harshita Mishra**")

# Main overview
if page == "Overview":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">AERIAL INTELLIGENCE PLATFORM</div>
        <div class="hero-title">See the sky.<br>Understand everything.</div>
        <div class="hero-subtitle">
            An intelligent visual analysis platform combining deep learning
            classification and real-time object detection to identify birds
            and drones in aerial imagery.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Performance at a glance</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        (c1, "CLASSIFICATION", "94.88%", "MobileNetV2 · Test accuracy"),
        (c2, "OBJECT DETECTION", "88.12%", "YOLOv8 · Test mAP@50"),
        (c3, "TRAINING IMAGES", "2,662", "Classification dataset"),
        (c4, "OBJECT CLASSES", "02", "Birds and drones")
    ]

    for col, label, value, note in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Explore the platform</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    cards = [
        (c1, "🧠", "Image Classification",
         "Identify whether an uploaded image contains a bird or drone."),
        (c2, "🎯", "Object Detection",
         "Locate aerial objects using YOLOv8 bounding boxes."),
        (c3, "📊", "Model Analytics",
         "Explore model performance, metrics and evaluation results.")
    ]

    for col, icon, name, description in cards:
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-name">{name}</div>
                <div class="feature-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Your intelligence workspace</div>',
                unsafe_allow_html=True)

    st.info("Select Image Analysis or Object Detection from the sidebar to begin.")

elif page == "Object Detection":
    st.title("Object Detection")
    st.caption("YOLOv8 aerial object localization")
    st.info("Detection model integration is our next development step.")

elif page == "Model Analytics":
    st.title("Model Analytics")
    st.caption("Performance and evaluation insights")
    st.info("Interactive performance charts are coming next.")

elif page == "About":
    st.title("About AeroVision")
    st.caption("Intelligent aerial image classification and object detection")

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">ABOUT THE PLATFORM</div>
        <div class="hero-title">Intelligence beyond the horizon.</div>
        <div class="hero-subtitle">
            AeroVision is an AI-powered aerial image analysis platform
            designed to distinguish birds and drones through deep learning
            classification and object detection.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Project overview</div>',
                unsafe_allow_html=True)

    st.markdown("""
    AeroVision combines two complementary computer vision approaches.
    MobileNetV2 classifies an uploaded image as a bird or drone, while
    YOLOv8 identifies and localizes objects using bounding boxes and
    confidence scores.
    """)

    st.markdown('<div class="section-title">Core capabilities</div>',
                unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🧠</div>
            <div class="feature-name">Image Classification</div>
            <div class="feature-description">
                MobileNetV2 transfer learning predicts whether an uploaded
                image contains a bird or a drone.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-name">Object Detection</div>
            <div class="feature-description">
                YOLOv8 detects and localizes birds and drones with
                bounding boxes and confidence scores.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Technology stack</div>',
                unsafe_allow_html=True)

    technologies = [
        ("Python", "Core programming language"),
        ("TensorFlow", "Deep learning framework"),
        ("MobileNetV2", "Image classification architecture"),
        ("YOLOv8", "Object detection architecture"),
        ("Streamlit", "Interactive dashboard"),
        ("Plotly", "Performance visualization")
    ]

    cols = st.columns(3)

    for i, (name, description) in enumerate(technologies):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-name">{name}</div>
                <div class="feature-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Model performance</div>',
                unsafe_allow_html=True)

    m1, m2 = st.columns(2)

    with m1:
        st.metric("MobileNetV2 test accuracy", "94.88%")
        st.caption("Bird and drone image classification")

    with m2:
        st.metric("YOLOv8 test mAP@50", "88.12%")
        st.caption("Bird and drone object detection")

    st.info(
        "Classification accuracy and object detection mAP are different "
        "evaluation metrics and should be interpreted separately."
    )

    st.markdown("---")
    st.markdown("**Designed & Developed by Harshita Mishra**")


st.markdown("""
<div class="footer">
    Designed & Developed by <b>Harshita Mishra</b>
    <br><br>
    © 2026 Harshita Mishra. All rights reserved.
</div>
""", unsafe_allow_html=True)

# ==============================
# AI MODEL INTEGRATION
# ==============================

import os
import tempfile
import numpy as np
from PIL import Image
import tensorflow as tf
from ultralytics import YOLO

@st.cache_resource
def load_ai_models():
    classifier = tf.keras.models.load_model(
        str(Path(__file__).resolve().parent / "mobilenetv2_best.keras")
    )
    detector = YOLO(str(Path(__file__).resolve().parent / "best.pt"))
    return classifier, detector

classifier, detector = load_ai_models()

if page == "Image Analysis":

    st.markdown('<div class="section-title">Upload your aerial image</div>',
                unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"],
        key="classification_upload"
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        col1, col2 = st.columns([1.1, 0.9])

        with col1:
            st.image(image, caption="Uploaded aerial image",
                     use_container_width=True)

        img = image.resize((128, 128))
        img_array = np.array(img, dtype=np.float32) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        with st.spinner("Analyzing image with MobileNetV2..."):
            prediction = float(classifier.predict(
                img_array, verbose=0
            )[0][0])

        predicted_class = "Drone" if prediction >= 0.5 else "Bird"

        confidence = (
            prediction * 100 if prediction >= 0.5
            else (1 - prediction) * 100
        )

        with col2:
            st.markdown(
                f"""
                <div class="metric-card" style="padding:28px; min-height:260px;">
                    <div class="metric-label">PREDICTED CLASS</div>
                    <div class="metric-value" style="font-size:38px; margin-top:16px;">
                        {predicted_class}
                    </div>
                    <div class="metric-note" style="margin-top:20px;">
                        CLASSIFICATION CONFIDENCE
                    </div>
                    <div class="metric-value" style="font-size:34px; margin-top:8px;">
                        {confidence:.2f}%
                    </div>
                    <div style="height:7px; background:#263247; border-radius:10px; margin-top:18px;">
                        <div style="height:7px; width:{confidence:.2f}%; background:linear-gradient(90deg,#8B5CF6,#2DD4BF); border-radius:10px;"></div>
                    </div>
                    <div style="color:#94A3B8; font-size:12px; margin-top:18px;">
                        MobileNetV2 · Test accuracy: 94.88%
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

if page == "Object Detection":

    st.markdown('<div class="section-title">Object detection workspace</div>',
                unsafe_allow_html=True)

    uploaded_detection = st.file_uploader(
        "Upload an image for object detection",
        type=["jpg", "jpeg", "png"],
        key="detection_upload"
    )

    if uploaded_detection is not None:

        image = Image.open(uploaded_detection).convert("RGB")

        with st.spinner("YOLOv8 is detecting aerial objects..."):

            with tempfile.NamedTemporaryFile(
                suffix=".jpg", delete=False
            ) as temp_file:
                image.save(temp_file.name)
                temp_path = temp_file.name

            try:
                results = detector.predict(
                    source=temp_path,
                    conf=0.25,
                    verbose=False
                )
                result = results[0]

                annotated_image = result.plot()
                annotated_image = Image.fromarray(
                    annotated_image[:, :, ::-1]
                )

            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)

        st.image(
            annotated_image,
            caption="YOLOv8 detection results",
            use_container_width=True
        )

        boxes = result.boxes

        if boxes is not None and len(boxes) > 0:

            detection_data = []

            for box in boxes:
                class_id = int(box.cls.item())
                score = float(box.conf.item())

                detection_data.append({
                    "Detected object": detector.names[class_id],
                    "Confidence": f"{score * 100:.2f}%"
                })

            st.markdown("### Detection details")
            st.dataframe(
                detection_data,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"{len(detection_data)} object(s) detected."
            )

        else:
            st.warning("No objects detected in this image.")

# ==============================
# MODEL PERFORMANCE ANALYTICS
# ==============================

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score
)
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import pandas as pd
import plotly.express as px

if page == "Model Analytics":

    st.title("Model Performance Analytics")
    st.caption("Evaluation results from independent test datasets")

    st.markdown("### Classification model comparison")

    cnn_accuracy = 86.51
    mobilenet_accuracy = 94.88

    comparison = pd.DataFrame({
        "Model": ["Custom CNN", "MobileNetV2"],
        "Test Accuracy": [cnn_accuracy, mobilenet_accuracy]
    })

    fig = px.bar(
        comparison,
        x="Model",
        y="Test Accuracy",
        text="Test Accuracy",
        color="Model",
        color_discrete_sequence=["#8B5CF6", "#2DD4BF"],
        range_y=[0, 100],
        title="Classification Test Accuracy"
    )

    fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E5E7EB",
        showlegend=False,
        yaxis_title="Accuracy (%)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Custom CNN: 86.51% | MobileNetV2: 94.88%. "
        "These are classification accuracy results, not detection metrics."
    )

    st.markdown("### MobileNetV2 detailed test evaluation")

    @st.cache_data
    def get_classification_metrics():

        test_generator = ImageDataGenerator(
            rescale=1./255
        ).flow_from_directory(
            "/content/dataset/test",
            target_size=(128, 128),
            batch_size=32,
            class_mode="binary",
            classes=["bird", "drone"],
            shuffle=False
        )

        predictions = classifier.predict(
            test_generator, verbose=0
        ).ravel()

        predicted_labels = (predictions >= 0.5).astype(int)
        actual_labels = test_generator.classes

        cm = confusion_matrix(
            actual_labels,
            predicted_labels
        )

        report = classification_report(
            actual_labels,
            predicted_labels,
            target_names=["Bird", "Drone"],
            output_dict=True,
            zero_division=0
        )

        accuracy = accuracy_score(
            actual_labels,
            predicted_labels
        )

        return cm.tolist(), report, accuracy

    cm, report, accuracy = get_classification_metrics()

    c1, c2, c3 = st.columns(3)

    c1.metric("Test Accuracy", f"{accuracy * 100:.2f}%")
    c2.metric("Macro F1-score", f"{report['macro avg']['f1-score'] * 100:.2f}%")
    c3.metric("Weighted F1-score", f"{report['weighted avg']['f1-score'] * 100:.2f}%")

    matrix_fig = px.imshow(
        cm,
        text_auto=True,
        x=["Bird", "Drone"],
        y=["Bird", "Drone"],
        color_continuous_scale="Purples",
        labels={
            "x": "Predicted Class",
            "y": "Actual Class",
            "color": "Images"
        },
        title="MobileNetV2 Confusion Matrix"
    )

    matrix_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#E5E7EB"
    )

    st.plotly_chart(matrix_fig, use_container_width=True)

    report_rows = []

    for label in ["Bird", "Drone", "macro avg", "weighted avg"]:
        report_rows.append({
            "Class": label,
            "Precision": report[label]["precision"],
            "Recall": report[label]["recall"],
            "F1-score": report[label]["f1-score"],
            "Support": int(report[label]["support"])
        })

    report_df = pd.DataFrame(report_rows)

    st.markdown("#### Classification report")
    st.dataframe(
        report_df.round(3),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### YOLOv8 object detection performance")

    detection_metrics = pd.DataFrame({
        "Metric": ["Precision", "Recall", "mAP@50", "mAP@50-95"],
        "Score (%)": [89.60, 82.80, 88.12, 70.75]
    })

    detection_fig = px.bar(
        detection_metrics,
        x="Metric",
        y="Score (%)",
        text="Score (%)",
        color="Metric",
        color_discrete_sequence=[
            "#8B5CF6", "#2DD4BF", "#A78BFA", "#60A5FA"
        ],
        range_y=[0, 100],
        title="YOLOv8 Independent Test Performance"
    )

    detection_fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    detection_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E5E7EB",
        showlegend=False
    )

    st.plotly_chart(
        detection_fig,
        use_container_width=True
    )

    st.caption(
        "YOLOv8 results: 230 independent test images and 299 annotated instances."
    )
