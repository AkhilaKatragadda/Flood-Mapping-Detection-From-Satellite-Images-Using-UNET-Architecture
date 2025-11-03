import streamlit as st
from streamlit_option_menu import option_menu
from routes import home, prediction, analytics, insights, rainmap

# Horizontal navbar
# with st.container():
selected = option_menu(
    menu_title=None,
    options=["Home", "Insights", "Prediction", "Analytics", "Rainmap"],
    icons=["house", "activity", "cloud-upload", "bar-chart","rain"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#f0f2f6"},
        "icon": {"color": "blue", "font-size": "18px"},
        "nav-link": {
            "font-size": "16px",
            "text-align": "center",
            "margin": "0px",
            "--hover-color": "#eee",
            "padding": "10px",
            "color": "black"
        },
        "nav-link-selected": {
            "background-color": "#0284C7",
            "color": "white"
        },
    }
)

# Route to selected page
if selected == "Home":
    home.show()
elif selected == "Prediction":
    prediction.show()
elif selected == "Analytics":
    analytics.show()
elif selected == "Insights":
    insights.show()
elif selected == "Rainmap":
    rainmap.show()
else:
    home.show()
