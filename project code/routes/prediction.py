import streamlit as st
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

from model.load_model import load_model
from utils.preprocess import preprocess_image

model = load_model()

def show():
    st.title("Flood Mapping Prediction")
    st.write("Upload a satellite image...")

    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)
        st.write("Processing image...")

        processed_image = preprocess_image(image)
        prediction = model.predict(processed_image)
        prediction = np.squeeze(prediction)

        fig, ax = plt.subplots(1, 2, figsize=(10, 5))
        ax[0].imshow(image)
        ax[0].set_title("Original Image")
        ax[0].axis("off")

        ax[1].imshow(prediction, cmap="gray")
        ax[1].set_title("Flood Mapping Prediction")
        ax[1].axis("off")

        st.pyplot(fig)
