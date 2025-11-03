import streamlit as st
import requests
from twilio.rest import Client
from geopy.geocoders import Nominatim
import folium
from streamlit_folium import st_folium

def show():
    st.title("🌧️ Location-Based Flood Alert & Weather System")

    # ======== CONFIGURATION =========
    TWILIO_SID = "YOUR_TWILIO_ACCOUNT_SID"
    TWILIO_TOKEN = "YOUR_TWILIO_AUTH_TOKEN"
    TWILIO_FROM = "whatsapp:+14155238886"
    TO_NUMBER = "whatsapp:+918125200703"  # Replace with your number
    OWM_API_KEY = "db0c13e3c65ba969d12f197c2e9e5b64"

    location_input = st.text_input("📍 Enter a city, town, village or coordinates:")

    def get_coordinates(place):
        geolocator = Nominatim(user_agent="flood_alert")
        location = geolocator.geocode(place)
        if location:
            return location.latitude, location.longitude
        return None, None

    def get_weather(lat, lon):
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OWM_API_KEY}&units=metric"
        response = requests.get(url, timeout=10)
        return response.json()

    def assess_risk(weather_data):
        try:
            rain = weather_data.get('rain', {}).get('1h', 0)
            condition = weather_data['weather'][0]['main'].lower()
            if rain > 10 or "storm" in condition or "rain" in condition:
                return True, rain
            return False, rain
        except:
            return False, 0

    def send_whatsapp(location, rain):
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        msg = client.messages.create(
            body=f"🚨 FLOOD ALERT in {location}! Rainfall: {rain}mm/hr. Stay safe!",
            from_=TWILIO_FROM,
            to=TO_NUMBER
        )
        return msg.sid

    if location_input:
        with st.spinner("⏳ Checking weather and flood risk..."):
            lat, lon = get_coordinates(location_input)
            if lat and lon:
                weather = get_weather(lat, lon)
                is_risk, rain_mm = assess_risk(weather)

                st.subheader("🌦️ Current Weather Report")
                st.write(f"**Location**: {location_input}")
                st.write(f"**Temperature**: {weather['main']['temp']} °C")
                st.write(f"**Humidity**: {weather['main']['humidity']}%")
                st.write(f"**Pressure**: {weather['main']['pressure']} hPa")
                st.write(f"**Wind Speed**: {weather['wind']['speed']} m/s")
                st.write(f"**Weather**: {weather['weather'][0]['description'].title()}")
                st.write(f"**Rain (last 1hr)**: {rain_mm} mm")

                st.subheader("⚠️ Flood Risk Assessment")
                if is_risk:
                    st.error(f"🚨 High Flood Risk! Rainfall: {rain_mm} mm/hr")
                    sid = send_whatsapp(location_input, rain_mm)
                    st.success("✅ WhatsApp alert sent.")
                else:
                    st.success("✅ No immediate flood risk.")

                st.subheader("🗺️ Map")
                m = folium.Map(location=[lat, lon], zoom_start=10)
                folium.Marker([lat, lon], tooltip=location_input,
                            icon=folium.Icon(color="red" if is_risk else "green")).add_to(m)
                if is_risk:
                    folium.Circle([lat, lon], radius=10000, color='red',
                                fill=True, fill_opacity=0.3, popup="⚠️ Risk Zone").add_to(m)
                st_folium(m, width=700)
            else:
                st.error("❌ Location not found.")   