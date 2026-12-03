import streamlit as st
from theme import inject_css, sidebar_note

st.set_page_config(
    page_title="MediAI — AI Health Tools",
    page_icon=":material/local_hospital:",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()
st.logo("assets/logo.svg", icon_image="assets/logo_icon.svg", size="large")

pages = {
    "Overview": [
        st.Page("views/home.py", title="Home", icon=":material/home:", default=True),
    ],
    "Tools": [
        st.Page("views/diabetes.py", title="Diabetes Risk", icon=":material/monitor_heart:"),
        st.Page("views/heart.py", title="Heart Disease", icon=":material/favorite:"),
        st.Page("views/chat.py", title="Health Chat", icon=":material/chat:"),
        st.Page("views/xray.py", title="X-Ray Analyser", icon=":material/medical_services:"),
    ],
}

pg = st.navigation(pages)
sidebar_note()
pg.run() 