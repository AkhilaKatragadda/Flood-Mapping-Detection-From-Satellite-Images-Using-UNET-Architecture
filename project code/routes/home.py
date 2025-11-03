import streamlit as st
from config import IOU_SCORE, ACCURACY

def show():
    st.title("🌊 Flood Mapping using Deep Learning")
    st.write(
        "Welcome to the Flood Mapping App – an interactive tool that uses deep learning and satellite imagery "
        "to identify flood-affected areas across India. This project integrates real-time geospatial data visualization, "
        "image-based prediction, and model analytics to assist in disaster response and planning."
    )

    st.subheader("🔍 Problem Statement")
    st.write("""
        Floods are among the most devastating natural disasters in India, causing widespread damage to life, property, and infrastructure. 
        Timely and accurate detection of flooded regions is crucial for:
        - Disaster preparedness and emergency response
        - Resource allocation
        - Mitigating human and economic loss
    """)

    st.subheader("🎯 Objective")
    st.write("""
        To build a deep learning application using UNet architecture that can:
        - Detect and segment flood-affected areas from satellite imagery
        - Provide district-wise visual insights into flood impact severity
        - Offer performance analytics for model transparency and improvement
    """)

    st.subheader("🔑 Key Features of the Application")
    st.markdown("""
    ✅ **Flood Prediction** – Upload satellite images and receive pixel-wise flood segmentation using a trained UNet model  
    ✅ **Model Analytics** – Evaluate the model using metrics like IoU and Accuracy, view sample predictions  
    ✅ **Flood Insights** – Explore interactive maps showing city-wise flood severity and heatmaps of flood intensity  
    ✅ **User-Friendly Interface** – Built with Streamlit for easy navigation and visualization
    """)

    st.subheader("🧪 Training Pipeline")
    st.markdown("""
    - **Dataset**: Satellite imagery from Kaggle and other open sources
    - **Preprocessing**: Image resizing, normalization, and augmentation
    - **Model**: UNet (U-Net convolutional neural network)
    - **Training Settings**:
        - Optimizer: Adam  
        - Loss Function: Binary Crossentropy  
        - Epochs: 50  
        - Batch Size: 8  
        - Validation Split: 20%  
    """)

    st.subheader("🧠 UNet Architecture Overview")
    st.markdown("""
    **UNet** is a semantic segmentation model widely used in biomedical and satellite image segmentation.  

    **Structure**:
    - **Encoder (Contracting Path)**: Extracts features using convolutional layers and max pooling
    - **Bottleneck**: Deepest layer with rich feature representation
    - **Decoder (Expanding Path)**: Performs upsampling with skip connections to reconstruct spatial details  
    - **Output**: Binary mask highlighting flooded regions in the image

    **Customizations in our model**:
    - Dropout layers to reduce overfitting
    - `he_normal` kernel initializer
    - Activation: ReLU (intermediate), Sigmoid (output)
    """)

    st.subheader("📊 Model Performance")
    st.metric(label="IoU Score (Intersection over Union)", value=f"{IOU_SCORE:.2f}")
    st.metric(label="Prediction Accuracy", value=f"{ACCURACY:.2f}")

    st.subheader("🌐 Insights Dashboard")
    st.markdown("""
    The **Insights** section provides a geospatial overview of flood-affected districts in India:

    - **Scatter Map**: Displays cities with normal and severe flooding using color-coded markers  
    - **Flood Intensity Heatmap**: Visualizes the extent of flooding using `Corrected_Percent_Flooded_Area`  
    - **District-Level Stats**: Includes population, fatalities, and flood duration data

    📍 Data source: `flood_insights.csv` in the `assets/` folder
    """)

    st.subheader("📁 Project Modules")
    st.markdown("""
    - `app.py`: Main entry point and navigation control
    - `routes/home.py`: App introduction and project overview
    - `routes/prediction.py`: Image-based flood segmentation
    - `routes/analytics.py`: Model performance visualization
    - `routes/insights.py`: Geospatial analysis using maps
    - `assets/flood_insights.csv`: CSV containing district-level flood data
    - `model/model.h5`: Pre-trained UNet model for inference
    """)

    st.subheader("📌 Future Enhancements")
    st.markdown("""
    - Add state-wise filtering in insights
    - Allow multi-image batch prediction
    - Export segmentation results as GeoTIFF
    - Integrate rainfall or river flow data for more precise modeling
    """)

    st.success("Scroll to the left sidebar to start exploring the app! 🚀")
