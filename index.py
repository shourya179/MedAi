import streamlit as st
from theme import inject_css, html, section, footer, ico

inject_css()


html('''<div class="hero"><div class="hero-ico"><i class="ic ic-stethoscope"></i></div><div class="hero-title">MediAI</div>
<p>AI-powered health tools: risk prediction, medical imaging and an intelligent health chat.</p>
<div class="hero-tags"><span>PyTorch</span><span>ResNet18</span><span>Gemini</span><span>Streamlit</span></div></div>''')

STATS = [("3", "Trained models"), ("90%", "X-ray test accuracy"), ("6,281", "Training samples"), ("4", "Tools")]
with st.container(key="stats"):
    for col, (num, lab) in zip(st.columns(4), STATS):
        with col:
            html(f'<div class="stat"><div class="stat-num">{num}</div><div class="stat-lab">{lab}</div></div>')

TOOLS = [
    ("card_diabetes", "activity", "linear-gradient(135deg,#7C3AED,#A78BFA)", "Diabetes Risk", "Predict diabetes risk from 8 clinical measurements such as glucose, BMI and age.", "PyTorch · 74% accuracy", "views/diabetes.py"),
    ("card_heart", "heart", "linear-gradient(135deg,#E11D48,#FB7185)", "Heart Disease Risk", "Estimate heart disease risk from 13 cardiac indicators including ECG and cholesterol.", "PyTorch · 83% accuracy", "views/heart.py"),
    ("card_chat", "message", "linear-gradient(135deg,#059669,#34D399)", "Health Chat", "Ask health questions in plain English and get streaming answers from Gemini.", "Gemini · live streaming", "views/chat.py"),
    ("card_xray", "stethoscope", "linear-gradient(135deg,#0284C7,#38BDF8)", "X-Ray Analyser", "Upload a chest X-ray and a ResNet18 model looks for signs of pneumonia.", "ResNet18 · 90% test accuracy", "views/xray.py"),
]

section("Choose a tool")
for col, (key, icon, grad, title, desc, meta, path) in zip(st.columns(4, gap="medium"), TOOLS):
    with col:
        with st.container(key=key):
            html(f'<div class="feat-tile" style="background:{grad}">{ico(icon)}</div><div class="feat-title">{title}</div><div class="feat-desc">{desc}</div><div class="feat-meta">{meta}</div>')
            st.page_link(path, label="Open tool →")

section("How it works")
STEPS = [
    ("1", "Enter your data", "Fill in a short form or upload an X-ray image."),
    ("2", "The model analyses it", "A trained neural network scores your input in under a second."),
    ("3", "Review the result", "See a risk score with clear next steps to discuss with a doctor."),
]
for col, (n, title, desc) in zip(st.columns(3, gap="medium"), STEPS):
    with col:
        html(f'<div class="how"><div class="how-num">{n}</div><div class="how-title">{title}</div><div class="how-desc">{desc}</div></div>')

section("About")
left, right = st.columns(2, gap="medium")
with left:
    with st.container(key="panel_built"):
        chips = ["PyTorch", "ResNet18", "Transfer learning", "scikit-learn", "Streamlit", "Gemini"]
        html('<div class="feat-title">Built with</div><div>' + "".join(f'<span class="chip">{c}</span>' for c in chips) + '</div>')
with right:
    with st.container(key="panel_data"):
        html('''<div class="feat-title">Training data</div>
<div class="kv"><span>Pima Indians Diabetes</span><span>768 patients</span></div>
<div class="kv"><span>Cleveland Heart Disease</span><span>297 patients</span></div>
<div class="kv"><span>Chest X-Ray Pneumonia</span><span>5,216 images</span></div>''')

footer()