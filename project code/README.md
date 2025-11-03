# 🌊 Flood Mapping and Analysis using Deep Learning

This project provides a complete pipeline to map and analyze flood-affected regions across India using deep learning and geospatial visualizations. The application is built with **Streamlit** and leverages a **UNet-based semantic segmentation model** to perform flood prediction on satellite imagery. It also offers detailed analytics and real-time visual insights based on district-level flood impact data.

---

## 🔍 Features

### 1. 🧠 **Flood Mapping (Prediction)**

- Upload satellite images and predict flood-affected regions.
- Uses a pre-trained **UNet model** to generate flood segmentation masks.
- Visualizes both the original image and the predicted flood mask.

### 2. 📊 **Analytics**

- View model performance metrics like **IoU score** and **Accuracy**.
- Analyze distribution of prediction accuracy over the dataset.
- Compare sample image vs. prediction for validation.

### 3. 📌 **Insights**

- Explore flood severity and intensity across Indian districts.
- **Interactive Map (Scatter)**: Visualize cities with **severe (red)** and **normal (green)** flood regions.
- **Intensity Heatmap**: Understand flood severity distribution with weighted heatmap using `Corrected_Percent_Flooded_Area`.

---

## 📁 Project Structure

```

flood-mapping-app/
├── app.py
├── assets/
│ └── flood_insights.csv
├── model/
│ └── model.h5
├── routes/
│ ├── home.py
│ ├── prediction.py
│ ├── analytics.py
│ └── insights.py
├── requirements.txt
└── README.md

```

---

## ⚙️ Installation and Setup

### 1. 📦 Install dependencies

It is recommended to use a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 🚀 Run the application

```bash
streamlit run app.py
```

---

## 🧠 Model Details

- **Architecture**: UNet for semantic segmentation.
- **Training Dataset**: Satellite imagery of flood-affected regions (sourced from Kaggle).
- **Training Details**:
  - Optimizer: Adam
  - Loss Function: Binary Crossentropy
  - Epochs: 50, Batch Size: 8
  - Metrics: Accuracy, IoU
- **Output**: Binary segmentation mask highlighting flood areas.

---

## 🗺️ Dataset

- `flood_insights.csv`: Contains district-level flood impact data across India.
  - Includes:
    - `Dist_Name`, `Latitude`, `Longitude`
    - `Corrected_Percent_Flooded_Area`
    - `Severity` (True/False for severe/normal)
    - Population impact and other statistics

---

## 📌 To-Do / Improvements

- [ ] Add filtering by state/region in insights
- [ ] Improve prediction performance using post-processing
- [ ] Upload satellite image via map selection
- [ ] Export prediction as GeoTIFF

---

## 🙌 Acknowledgements

- UNet architecture inspired by Ronneberger et al.
- Dataset courtesy of Kaggle and open GIS sources
- Data souce for Flood insights across India: https://zenodo.org/records/11275211
- Developed with 💙 using Streamlit and TensorFlow

---
