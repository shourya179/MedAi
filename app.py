
import streamlit as st
from theme import sidebar_note

st.set_page_config(
    page_title="MediAI — AI Health Tools",
    page_icon=":material/local_hospital:",
    layout="wide",
    initial_sidebar_state="expanded",
)


def home():
    st.title("Welcome to MediAI")
    st.write(
        "Your AI-powered health assistant for educational "
        "health risk prediction and analysis."
    )

    st.info(
        "MediAI is an educational project. Its predictions "
        "are not a medical diagnosis."
    )

    st.subheader("Explore MediAI")
    st.write("Use the sidebar to access the available tools.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Diabetes Risk Prediction")
        st.write("Estimate diabetes risk using health measurements.")

        st.markdown("### Heart Disease Prediction")
        st.write("Explore heart disease risk prediction.")

    with col2:
        st.markdown("### AI Health Chat")
        st.write("Ask general health-related questions.")

        st.markdown("### Chest X-ray Analysis")
        st.write("Explore AI-based chest X-ray classification.")


pages = {
    "Overview": [
        st.Page(
            home,
            title="Home",
            icon=":material/home:",
            default=True,
        ),
    ],
    "Tools": [
        st.Page(
            "pages/1_predict.py",
            title="Diabetes Risk",
            icon=":material/monitor_heart:",
        ),
        st.Page(
            "pages/2_heart.py",
            title="Heart Disease",
            icon=":material/favorite:",
        ),
        st.Page(
            "pages/3_chat.py",
            title="Health Chat",
            icon=":material/chat:",
        ),
        st.Page(
            "pages/4_imaging.py",
            title="X-Ray Analyser",
            icon=":material/medical_services:",
        ),
    ],
}

pg = st.navigation(pages)

sidebar_note()

pg.run()
