
import streamlit as st

from theme import (
    inject_css,
    html,
    section,
    meta_strip,
    sidebar_note,
    footer,
)


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MediAI | AI Healthcare",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
sidebar_note()


# --------------------------------------------------
# HERO
# --------------------------------------------------

html("""
<div class="hero">
    <div class="hero-ico">✚</div>
    <div class="hero-title">Healthcare, Reimagined.</div>
    <p>
        Explore intelligent healthcare tools powered by
        Artificial Intelligence and Machine Learning.
        One platform for prediction, analysis and assistance.
    </p>
    <div class="hero-tags">
        <span>AI & Machine Learning</span>
        <span>Health Analytics</span>
        <span>Deep Learning</span>
    </div>
</div>
""")


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

section("PLATFORM OVERVIEW")

stats = [
    ("04", "Healthcare Tools"),
    ("02", "Risk Predictors"),
    ("01", "X-Ray Analyser"),
    ("01", "AI Assistant"),
]

with st.container(key="stats"):
    columns = st.columns(4)

    for column, (number, label) in zip(columns, stats):
        with column:
            html(f"""
            <div class="stat">
                <div class="stat-num">{number}</div>
                <div class="stat-lab">{label}</div>
            </div>
            """)


# --------------------------------------------------
# FEATURES
# --------------------------------------------------

section("EXPLORE MEDAI")

FEATURES = [
    {
        "id": "diabetes",
        "icon": "🩸",
        "title": "Diabetes Prediction",
        "description": (
            "Estimate diabetes risk using clinical measurements "
            "and a trained neural network."
        ),
        "technology": "PYTORCH · MACHINE LEARNING",
        "page": "pages/1_predict.py",
    },
    {
        "id": "heart",
        "icon": "❤️",
        "title": "Heart Disease Prediction",
        "description": (
            "Explore cardiac risk estimation using clinical "
            "and cardiovascular measurements."
        ),
        "technology": "PYTORCH · HEALTH ANALYTICS",
        "page": "pages/2_heart.py",
    },
    {
        "id": "chat",
        "icon": "🤖",
        "title": "AI Health Assistant",
        "description": (
            "Ask general health questions and interact "
            "with your AI-powered assistant."
        ),
        "technology": "GEMINI · NLP",
        "page": "pages/3_chat.py",
    },
    {
        "id": "xray",
        "icon": "🩻",
        "title": "Chest X-Ray Analysis",
        "description": (
            "Upload a chest X-ray and explore the output "
            "of a deep learning classification model."
        ),
        "technology": "RESNET18 · PYTORCH",
        "page": "pages/4_imaging.py",
    },
]


def render_feature(feature):
    with st.container(key=f"card_{feature['id']}"):
        html(f"""
        <div class="feat-tile"
             style="background:var(--surface2)">
            {feature['icon']}
        </div>

        <div class="feat-title">
            {feature['title']}
        </div>

        <div class="feat-desc">
            {feature['description']}
        </div>

        <div class="feat-meta">
            {feature['technology']}
        </div>
        """)

        st.page_link(
            feature["page"],
            label="Open tool",
            icon=":material/arrow_forward:",
        )


for index in range(0, len(FEATURES), 2):
    columns = st.columns(2, gap="large")

    for column, feature in zip(
        columns,
        FEATURES[index:index + 2]
    ):
        with column:
            render_feature(feature)


# --------------------------------------------------
# HOW IT WORKS
# --------------------------------------------------

section("HOW IT WORKS")

STEPS = [
    ("01", "Choose a tool", "Select a healthcare feature."),
    ("02", "Enter information", "Provide measurements or upload an image."),
    ("03", "View results", "Explore the model output and its limitations."),
]

columns = st.columns(3, gap="medium")

for column, (number, title, description) in zip(columns, STEPS):
    with column:
        html(f"""
        <div class="how">
            <div class="how-num">{number}</div>
            <div class="how-title">{title}</div>
            <div class="how-desc">{description}</div>
        </div>
        """)


# --------------------------------------------------
# TECHNOLOGY STACK
# --------------------------------------------------

section("TECHNOLOGY STACK")

meta_strip([
    "Python",
    "Streamlit",
    "PyTorch",
    "Scikit-learn",
    "NumPy",
    "Gemini",
    "ResNet18",
])


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

footer()
