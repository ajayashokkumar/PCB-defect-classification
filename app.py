import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

st.title("PCB Defect Classification")

st.write(
    "Upload a cropped PCB defect image to identify the defect type."
)

class_names = [
    "Missing_hole",
    "Mouse_bite",
    "Open_circuit",
    "Short",
    "Spur",
    "Spurious_copper"
]

MODEL_PATH = r"C:\Users\USER\OneDrive\Desktop\pcb\pcb_defect_mobilenetv2.keras"

model = tf.keras.models.load_model(MODEL_PATH)

uploaded_file = st.file_uploader(
    "Upload a cropped PCB defect image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded PCB Defect",
        width=400
    )

    image_resized = image.resize(
        (224, 224),
        resample=Image.Resampling.BILINEAR
    )

    image_array = np.array(image_resized)

    image_array = np.expand_dims(
        image_array,
        axis=0
    )

    image_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        image_array
    )

    prediction = model.predict(
        image_array,
        verbose=0
    )

    predicted_class = np.argmax(prediction[0])

    confidence = prediction[0][predicted_class] * 100

    st.subheader("Prediction")

    st.success(
        f"Defect: {class_names[predicted_class]}"
    )

    st.write(
        f"Confidence: {confidence:.2f}%"
    )

    st.subheader("Class Probabilities")

    for i in range(6):
        st.write(
            f"{class_names[i]}: {prediction[0][i] * 100:.2f}%"
        )