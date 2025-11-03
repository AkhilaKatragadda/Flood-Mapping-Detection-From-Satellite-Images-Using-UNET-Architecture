import streamlit as st
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
from PIL import Image

def show():
    st.title("Model Analytics")

    iou_scores = np.random.normal(0.85, 0.05, 500)
    fig = px.histogram(iou_scores, nbins=30, title="IoU Score Distribution", labels={'value': 'IoU Score'})
    st.plotly_chart(fig)

    st.subheader("Sample Predictions")
    fig, ax = plt.subplots(1, 2, figsize=(10, 5))

    sample_image = Image.open("assets/test_img.jpg")
    sample_prediction = Image.open("assets/test_output.jpg")

    ax[0].imshow(sample_image)
    ax[0].set_title("Sample Image")
    ax[0].axis("off")

    ax[1].imshow(sample_prediction, cmap="gray")
    ax[1].set_title("Sample Prediction")
    ax[1].axis("off")

    st.pyplot(fig)

if __name__ == '__main__':
    show()
