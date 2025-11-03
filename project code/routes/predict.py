import streamlit as st
import requests
from geopy.geocoders import Nominatim
import folium
from streamlit_folium import st_folium
import time

def show():
    st.set_page_config(page_title="🌧️ Rainfall & Rescue Map", layout="centered")
    st.title("🌍 Real-Time Rainfall & Rescue Center Map")

    location_input = st.text_input("📍 Enter a location (city, town, village):")
    OWM_API_KEY = "db0c13e3c65ba969d12f197c2e9e5b64"

    def get_coordinates(place):
        geolocator = Nominatim(user_agent="rain_map")
        location = geolocator.geocode(place)
        if location:
            return location.latitude, location.longitude
        return None, None

    def get_weather(lat, lon):
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OWM_API_KEY}&units=metric"
        response = requests.get(url)
        return response.json()

    def sample_rainfall_grid(lat, lon):
        points = []
        delta = 0.1
        for dx in [-delta, 0, delta]:
            for dy in [-delta, 0, delta]:
                try:
                    sub_lat = lat + dx
                    sub_lon = lon + dy
                    weather = get_weather(sub_lat, sub_lon)
                    rain = weather.get("rain", {}).get("1h", 0)
                    points.append((sub_lat, sub_lon, rain))
                    time.sleep(1)
                except:
                    continue
        return points

    def fetch_rescue_centers(lat, lon, radius=25000):
        query = f"""
        [out:json];
        (
          node["emergency"="shelter"](around:{radius},{lat},{lon});
          node["amenity"="hospital"](around:{radius},{lat},{lon});
          node["amenity"="police"](around:{radius},{lat},{lon});
        );
        out body;
        """
        url = "https://overpass-api.de/api/interpreter"
        response = requests.post(url, data={"data": query})
        results = []
        if response.status_code == 200:
            data = response.json()
            for el in data["elements"]:
                name = el.get("tags", {}).get("name", "Unnamed")
                results.append((el["lat"], el["lon"], name))
        return results

    if location_input:
        lat, lon = get_coordinates(location_input)
        if lat and lon:
            st.success(f"📌 Location found: {location_input} (Lat: {lat}, Lon: {lon})")

            with st.spinner("📡 Sampling rainfall and fetching rescue data..."):
                rainfall_points = sample_rainfall_grid(lat, lon)
                centers = fetch_rescue_centers(lat, lon)

            m = folium.Map(location=[lat, lon], zoom_start=10)
            folium.Marker([lat, lon], tooltip="Your Location", icon=folium.Icon(color="blue")).add_to(m)

            for rlat, rlon, rain in rainfall_points:
                folium.Circle(
                    location=(rlat, rlon),
                    radius=4000,
                    color="blue" if rain < 5 else "orange" if rain < 10 else "red",
                    fill=True,
                    fill_opacity=0.5,
                    popup=f"{rain} mm/h"
                ).add_to(m)

            st.subheader("🌧 Rainfall Intensity Zones")
            st.write("🟦 <5 mm/h | 🟧 5-10 mm/h | 🔴 >10 mm/h")

            st.subheader("🚑 Rescue Centers Nearby")
            if centers:
                for c_lat, c_lon, name in centers:
                    folium.Marker(
                        location=[c_lat, c_lon],
                        tooltip=name,
                        icon=folium.Icon(color="green", icon="plus-sign")
                    ).add_to(m)
                st.success(f"✅ {len(centers)} rescue centers found.")
            else:
                st.warning("⚠️ No rescue centers found within 25 km.")

            st.subheader("🗺️ Combined Live Map")
            st_folium(m, width=700)
        else:
            st.error("❌ Could not locate the place.")
