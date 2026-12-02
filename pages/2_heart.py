import streamlit as st
import torch
import torch.nn as nn
import numpy as np
import pickle
from theme import setup_page, render_nav, page_header, section, empty_state, risk_card, meta_strip, footer

setup_page("Heart Disease Risk — MediAI", "❤️")
render_nav()


@st.cache_resource
def load_model():
    class HeartNet(nn.Module):
        def __init__(self):
            super().__init__()
            self.network = nn.Sequential(
                nn.Linear(13, 32), nn.ReLU(), nn.Dropout(0.3),
                nn.Linear(32, 16), nn.ReLU(), nn.Dropout(0.2),
                nn.Linear(16, 8), nn.ReLU(),
                nn.Linear(8, 1),
            )

        def forward(self, x):
            return self.network(x)

    m = HeartNet()
    m.load_state_dict(torch.load("models/saved/heart_model.pth", map_location="cpu", weights_only=True))
    m.eval()
    return m


@st.cache_resource
def load_scaler():
    with open("models/saved/heart_scaler.pkl", "rb") as f:
        return pickle.load(f)


model, scaler = load_model(), load_scaler()


def predict(values):
    x = torch.tensor(scaler.transform(np.array([values])), dtype=torch.float32)
    with torch.no_grad():
        return torch.sigmoid(model(x)).item()


YES_NO = lambda v: "Yes" if v else "No"

page_header("❤️", "Heart Disease Risk Predictor", "Enter your cardiac health metrics to estimate your heart disease risk.")
meta_strip(["PyTorch neural network", "Trained on 297 patients", "83% test accuracy"])

form, result = st.columns([1.25, 1], gap="large")

with form:
    with st.container(key="panel_form"):
        section("Personal information")
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("Age", 1, 120, 45)
            sex = st.selectbox("Sex", [0, 1], format_func=lambda v: "Male" if v else "Female")
        with c2:
            cp = st.selectbox("Chest pain type", [1, 2, 3, 4],
                              format_func=lambda v: {1: "Typical angina", 2: "Atypical angina", 3: "Non-anginal", 4: "Asymptomatic"}[v])
            fbs = st.selectbox("Fasting blood sugar > 120", [0, 1], format_func=YES_NO)
        section("Clinical measurements")
        c1, c2 = st.columns(2)
        with c1:
            trestbps = st.number_input("Resting blood pressure", 80, 200, 120, help="Resting systolic blood pressure in mmHg.")
            chol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200, help="Serum cholesterol level.")
            thalach = st.number_input("Max heart rate", 60, 220, 150, help="Highest heart rate reached during an exercise test.")
            restecg = st.selectbox("Resting ECG", [0, 1, 2],
                                   format_func=lambda v: {0: "Normal", 1: "ST-T abnormality", 2: "LV hypertrophy"}[v])
        with c2:
            exang = st.selectbox("Exercise-induced angina", [0, 1], format_func=YES_NO)
            oldpeak = st.number_input("ST depression", 0.0, 7.0, 1.0, step=0.1, help="ST depression on the ECG caused by exercise, compared with rest.")
            slope = st.selectbox("Slope of ST segment", [1, 2, 3],
                                 format_func=lambda v: {1: "Upsloping", 2: "Flat", 3: "Downsloping"}[v])
            ca = st.selectbox("Major vessels colored", [0, 1, 2, 3], help="Number of major vessels (0 to 3) highlighted by fluoroscopy.")
        thal = st.selectbox("Thalassemia", [3, 6, 7],
                            format_func=lambda v: {3: "Normal", 6: "Fixed defect", 7: "Reversible defect"}[v])
        if st.button("Predict heart disease risk", type="primary"):
            st.session_state["heart_prob"] = predict(
                [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]
            )

with result:
    with st.container(key="panel_result"):
        section("Result")
        prob = st.session_state.get("heart_prob")
        if prob is None:
            empty_state("❤️", "Fill in your metrics and press <b>Predict</b> to see your risk score.")
        else:
            risk_card(
                prob, "heart disease",
                ["See a cardiologist for a proper evaluation", "Ask about an ECG or stress test", "Seek urgent care for chest pain or shortness of breath"],
                ["Stay active and keep a heart-healthy diet", "Monitor blood pressure and cholesterol", "Avoid smoking and limit alcohol"],
            )

footer()