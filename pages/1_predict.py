import streamlit as st
import torch
import torch.nn as nn
import numpy as np
import pickle
from theme import setup_page, render_nav, page_header, section, empty_state, risk_card, meta_strip, footer

setup_page("Diabetes Risk — MediAI", "🔬")
render_nav()


@st.cache_resource
def load_model():
    class DiabetesNet(nn.Module):
        def __init__(self):
            super().__init__()
            self.network = nn.Sequential(
                nn.Linear(8, 32), nn.ReLU(), nn.Dropout(0.3),
                nn.Linear(32, 16), nn.ReLU(), nn.Dropout(0.2),
                nn.Linear(16, 8), nn.ReLU(),
                nn.Linear(8, 1),
            )

        def forward(self, x):
            return self.network(x)

    m = DiabetesNet()
    m.load_state_dict(torch.load("models/saved/diabetes_model.pth", map_location="cpu", weights_only=True))
    m.eval()
    return m


@st.cache_resource
def load_scaler():
    with open("models/saved/scaler.pkl", "rb") as f:
        return pickle.load(f)


model, scaler = load_model(), load_scaler()


def predict(values):
    x = torch.tensor(scaler.transform(np.array([values])), dtype=torch.float32)
    with torch.no_grad():
        return torch.sigmoid(model(x)).item()


page_header("🔬", "Diabetes Risk Predictor", "Enter your health metrics to estimate your diabetes risk.")
meta_strip(["PyTorch neural network", "Trained on 768 patients", "74% test accuracy"])

form, result = st.columns([1.25, 1], gap="large")

with form:
    with st.container(key="panel_form"):
        section("Personal information")
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("Age", 1, 120, 30)
            pregnancies = st.number_input("Pregnancies", 0, 20, 0)
        with c2:
            bmi = st.number_input("BMI", 0.0, 70.0, 25.0, step=0.1, help="Body mass index: weight in kg divided by height in metres squared.")
            pedigree = st.number_input("Diabetes pedigree function", 0.0, 3.0, 0.5, step=0.01, help="A score for how strongly diabetes runs in your family (typically 0.1 to 2.5).")
        section("Clinical measurements")
        c1, c2 = st.columns(2)
        with c1:
            glucose = st.number_input("Glucose (mg/dL)", 0, 300, 120, help="Plasma glucose concentration. A fasting level under 100 mg/dL is usually considered normal.")
            blood_pressure = st.number_input("Blood pressure (mmHg)", 0, 200, 70, help="Diastolic blood pressure.")
        with c2:
            insulin = st.number_input("Insulin (μU/mL)", 0, 900, 80, help="2-hour serum insulin level.")
            skin = st.number_input("Skin thickness (mm)", 0, 100, 20, help="Triceps skin fold thickness.")
        if st.button("Predict diabetes risk", type="primary"):
            st.session_state["diabetes_prob"] = predict(
                [pregnancies, glucose, blood_pressure, skin, insulin, bmi, pedigree, age]
            )

with result:
    with st.container(key="panel_result"):
        section("Result")
        prob = st.session_state.get("diabetes_prob")
        if prob is None:
            empty_state("🔬", "Fill in your metrics and press <b>Predict</b> to see your risk score.")
        else:
            risk_card(
                prob, "diabetes",
                ["Ask your doctor about a fasting glucose or HbA1c test", "Review diet, activity and weight with a professional", "Do not start or stop any medication on your own"],
                ["Keep a balanced diet and stay active", "Get regular check-ups", "Re-check if your weight or family history changes"],
            )

footer()