import streamlit as st
import pandas as pd
import plotly.express as px
import os

def show():
    st.title("Flood Insights Across Indian Cities")

    # Load data from CSV
    csv_path = os.path.join("assets", "flood_severity.csv")
    data = pd.read_csv(csv_path)

    # Drop rows with missing lat/lon or intensity
    data = data.dropna(subset=["Latitude", "Longitude", "Corrected_Percent_Flooded_Area"])

    # Map Severity values to strings for coloring
    data["Severity_Label"] = data["Severity"].map({True: "Severe", False: "Normal"})

    # First Map – Scatter plot
    st.subheader("📍 Flood Severity by City (Scatter Map)")
    fig1 = px.scatter_mapbox(
        data,
        lat="Latitude",
        lon="Longitude",
        hover_name="Dist_Name",
        color=data["Severity_Label"].map({"Severe": "red", "Normal": "green"}),
        zoom=4,
        height=500,
        mapbox_style="carto-positron",
        color_discrete_map={"red": "red", "green": "green"},
        size_max=15
    )
    st.plotly_chart(fig1)

    # Second Map – Flood Intensity Heatmap
    st.subheader("🔥 Flood Intensity Heatmap (Corrected Flooded Area %)")
    fig2 = px.density_mapbox(
        data,
        lat="Latitude",
        lon="Longitude",
        z="Corrected_Percent_Flooded_Area",
        radius=30,
        center=dict(lat=data["Latitude"].mean(), lon=data["Longitude"].mean()),
        zoom=4,
        mapbox_style="carto-darkmatter",
        height=500,
        hover_name="Dist_Name"
    )
    st.plotly_chart(fig2)
