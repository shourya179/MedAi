
import streamlit as st

from theme import setup_page, render_nav, html, section, footer

# Page configuration and theme
setup_page("MediAI | AI Health Platform", "🏥")
render_nav()

# Hero section
html("""
<div class="hero">
    <div class="hero-ico">✚</div>
    <div class="hero-title">Your Health, Enhanced by AI.</div>
    <p>
        Explore intelligent health tools for risk prediction,
        medical image analysis and AI-powered health assistance.
    </p>
    <div class="hero-tags">
        <span>AI & Machine Learning</span>
        <span>Health Analytics</span>
        <span>Deep Learning</span>
    </div>
</div>
""")

# Overview
section("PLATFORM OVERVIEW")

c1, c2, c3, c4 = st.columns(4)

stats = [
    (c1, "04", "AI-powered tools"),
    (c2, "02", "Risk predictors"),
    (c3, "01", "Image analyser"),
    (c4, "01", "AI assistant"),
]

for col, number, label in stats:
    with col:
        html(f"""
        <div class="stat">
            <div class="stat-num">{number}</div>
            <div class="stat-lab">{label}</div>
        </div>
        """)

# Features
section("EXPLORE YOUR TOOLS")

col1, col2 = st.columns(2, gap="large")

with col1:
    html("""
    <div class="feat-tile" style="background:#EAF1FF;">🩸</div>
    <div class="feat-title">Diabetes Risk Prediction</div>
    <div class="feat-desc">
        Explore diabetes risk estimation using health measurements
        and a trained PyTorch neural network.
    </div>
    <div class="feat-meta">PYTORCH · MACHINE LEARNING</div>
    """)

    st.page_link(
        "pages/1_predict.py",
        label="Explore Diabetes Predictor",
        icon=":material/arrow_forward:"
    )

    html("""
    <div style="height:24px"></div>
    <div class="feat-tile" style="background:#FCEEEF;">❤️</div>
    <div class="feat-title">Heart Disease Prediction</div>
    <div class="feat-desc">
        Explore cardiac risk estimation using clinical
        measurements and a trained machine learning model.
    </div>
    <div class="feat-meta">PYTORCH · HEALTH ANALYTICS</div>
    """)

    st.page_link(
        "pages/2_heart.py",
        label="Explore Heart Predictor",
        icon=":material/arrow_forward:"
    )

with col2:
    html("""
    <div class="feat-tile" style="background:#E8F7F0;">🩻</div>
    <div class="feat-title">Chest X-Ray Analysis</div>
    <div class="feat-desc">
        Upload a chest X-ray image to explore the output
        of a deep learning image classification model.
    </div>
    <div class="feat-meta">CNN · RESNET18 · PYTORCH</div>
    """)

    st.page_link(
        "pages/4_imaging.py",
        label="Explore X-Ray Analyser",
        icon=":material/arrow_forward:"
    )

    html("""
    <div style="height:24px"></div>
    <div class="feat-tile" style="background:#F0EBFF;">🤖</div>
    <div class="feat-title">AI Health Assistant</div>
    <div class="feat-desc">
        Ask general health-related questions through
        an AI assistant powered by a locally running Llama 3 model.
    </div>
    <div class="feat-meta">LLAMA 3 · OLLAMA · NLP</div>
    """)

    st.page_link(
        "pages/3_chat.py",
        label="Explore AI Assistant",
        icon=":material/arrow_forward:"
    )

# How it works
section("HOW MEDIAl WORKS")

steps = st.columns(3)

how = [
    ("01", "Choose a tool", "Select a prediction, image analysis or chat feature."),
    ("02", "Provide input", "Enter measurements, upload an image or ask a question."),
    ("03", "Explore results", "Review the model output and its limitations."),
]

for col, (number, title, desc) in zip(steps, how):
    with col:
        html(f"""
        <div class="how">
            <div class="how-num">{number}</div>
            <div class="how-title">{title}</div>
            <div class="how-desc">{desc}</div>
        </div>
        """)

# Technology
section("BUILT WITH")

html("""
<div style="margin-bottom:18px">
    <span class="chip">Python</span>
    <span class="chip">Streamlit</span>
    <span class="chip">PyTorch</span>
    <span class="chip">Scikit-learn</span>
    <span class="chip">NumPy</span>
    <span class="chip">Ollama</span>
    <span class="chip">ResNet18</span>
</div>
""")

footer()
