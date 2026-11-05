import streamlit as st

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="MedAI - AI Health Assistant",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f8faff;
}

/* Hide Streamlit default elements */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: white;
    border-right: 1px solid #e5e9f2;
}

section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

/* Logo */
.logo-container {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 5px 25px 5px;
}

.logo-icon {
    width: 45px;
    height: 45px;
    border-radius: 14px;
    background: linear-gradient(135deg, #4f7cff, #7557e8);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 23px;
}

.logo-text {
    font-size: 23px;
    font-weight: 800;
    color: #263b72;
}

.logo-subtitle {
    font-size: 12px;
    color: #71809e;
}

/* Navigation */
.nav-title {
    font-size: 11px;
    color: #9aa5ba;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin: 15px 8px 8px;
}

/* Hero */
.hero {
    background: linear-gradient(
        110deg,
        #eaf2ff 0%,
        #eef3ff 50%,
        #e8eaff 100%
    );

    border-radius: 24px;
    padding: 45px 48px;
    min-height: 285px;

    display: flex;
    align-items: center;

    border: 1px solid #dce5fa;
}

.hero-badge {
    display: inline-block;
    background: #d9e5ff;
    color: #3864db;
    padding: 8px 15px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 17px;
}

.hero h1 {
    color: #102347;
    font-size: 48px;
    line-height: 1.05;
    margin: 0;
    font-weight: 800;
}

.hero p {
    color: #53627e;
    font-size: 15px;
    line-height: 1.7;
    max-width: 560px;
    margin-top: 20px;
}

/* Heart graphic */
.heart-container {
    text-align: center;
    font-size: 130px;
    filter: drop-shadow(0px 15px 20px rgba(70, 95, 180, 0.2));
}

/* Cards */
.feature-card {
    background: white;
    border-radius: 20px;
    padding: 25px;
    min-height: 250px;
    border: 1px solid #e4e9f3;
    box-shadow: 0 6px 25px rgba(60, 80, 120, 0.05);
}

.feature-icon {
    width: 54px;
    height: 54px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
    margin-bottom: 20px;
}

.green {
    background: #dff8eb;
}

.red {
    background: #ffe5e9;
}

.blue {
    background: #e3edff;
}

.purple {
    background: #eee5ff;
}

.feature-card h3 {
    color: #15264a;
    font-size: 18px;
    margin-bottom: 10px;
}

.feature-card p {
    color: #65728c;
    font-size: 13px;
    line-height: 1.6;
    min-height: 62px;
}

/* How it works */
.workflow {
    background: white;
    border: 1px solid #e4e9f3;
    border-radius: 20px;
    padding: 30px;
    margin-top: 25px;
}

.workflow h2 {
    color: #16284b;
    font-size: 22px;
}

.step {
    text-align: center;
    padding: 10px;
}

.step-number {
    width: 35px;
    height: 35px;
    border-radius: 50%;
    background: #e7edff;
    color: #466fe0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
}

.step h4 {
    color: #1c3158;
    margin: 10px 0 5px;
}

.step p {
    color: #76829a;
    font-size: 12px;
    line-height: 1.5;
}

/* Buttons */
div.stButton > button {
    border-radius: 10px;
    border: none;
    font-weight: 600;
    padding: 10px 20px;
    transition: 0.2s;
}

div.stButton > button:hover {
    transform: translateY(-2px);
}

/* Footer */
.footer {
    text-align: center;
    color: #8792a8;
    font-size: 12px;
    padding: 30px 0 10px;
}

/* Disclaimer */
.disclaimer {
    background: #f1f5fc;
    border: 1px solid #dce4f2;
    border-radius: 14px;
    padding: 15px;
    color: #65718a;
    font-size: 11px;
    line-height: 1.5;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "page" not in st.session_state:
    st.session_state.page = "Home"


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div class="logo-container">
        <div class="logo-icon">♥</div>
        <div>
            <div class="logo-text">MedAI</div>
            <div class="logo-subtitle">AI Health Assistant</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="nav-title">Main Menu</div>',
        unsafe_allow_html=True
    )

    navigation = {
        "🏠  Home": "Home",
        "🩺  Disease Predictor": "Disease Predictor",
        "💬  AI Chat Assistant": "AI Chat Assistant",
        "🖼️  Image Analyser": "Image Analyser",
        "📊  Health Insights": "Health Insights",
    }

    for label, page in navigation.items():

        if st.button(
            label,
            key=page,
            use_container_width=True
        ):
            st.session_state.page = page
            st.rerun()

    st.markdown("---")

    if st.button(
        "👤  Profile",
        use_container_width=True
    ):
        st.session_state.page = "Profile"
        st.rerun()

    if st.button(
        "❔  About",
        use_container_width=True
    ):
        st.session_state.page = "About"
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer">
        <b>⚕️ Disclaimer</b><br><br>
        This application is for educational and
        informational purposes only. It should not
        replace professional medical advice,
        diagnosis, or treatment.
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

def home_page():

    # Hero section
    col1, col2 = st.columns([1.55, 1])

    with col1:
        st.markdown("""
        <div class="hero">
            <div>
                <div class="hero-badge">
                    ✦ AI Powered Healthcare
                </div>

                <h1>
                    Your Health,<br>
                    Our Priority
                </h1>

                <p>
                    MedAI uses advanced AI models to predict
                    diseases, analyze medical images and
                    assist you with health-related queries.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="hero">
            <div class="heart-container">
                ❤️
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Feature cards
    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (
            c1,
            "🩺",
            "green",
            "Disease Predictor",
            "Predict Diabetes or Heart Disease using advanced machine learning models.",
            "Start Prediction",
            "Disease Predictor"
        ),
        (
            c2,
            "♡",
            "red",
            "AI Chat Assistant",
            "Ask health-related questions and get AI-powered answers.",
            "Start Chat",
            "AI Chat Assistant"
        ),
        (
            c3,
            "🖼️",
            "blue",
            "Image Analyser",
            "Upload medical images such as X-rays and get AI-powered analysis.",
            "Upload Image",
            "Image Analyser"
        ),
        (
            c4,
            "▥",
            "purple",
            "Health Insights",
            "View your previous predictions and health insights in one place.",
            "View Insights",
            "Health Insights"
        )
    ]

    for col, icon, color, title, description, button, target in cards:

        with col:

            st.markdown(f"""
            <div class="feature-card">

                <div class="feature-icon {color}">
                    {icon}
                </div>

                <h3>{title}</h3>

                <p>
                    {description}
                </p>

            </div>
            """, unsafe_allow_html=True)

            if st.button(
                f"{button}  →",
                key=f"button_{target}",
                use_container_width=True
            ):
                st.session_state.page = target
                st.rerun()

    # Workflow
    st.markdown("""
    <div class="workflow">

        <h2>How It Works</h2>

    </div>
    """, unsafe_allow_html=True)

    s1, s2, s3, s4, s5 = st.columns(5)

    steps = [
        ("1", "Collect Data", "Use trusted medical datasets for training our AI models."),
        ("2", "AI Processing", "Advanced AI models analyze patterns and learn from data."),
        ("3", "Make Predictions", "Get model predictions for selected diseases."),
        ("4", "AI Assistance", "Chat with an AI assistant for health-related queries."),
        ("5", "Better Health", "Use the information to make informed decisions.")
    ]

    for col, (num, title, text) in zip(
        [s1, s2, s3, s4, s5],
        steps
    ):

        with col:

            st.markdown(f"""
            <div class="step">

                <div class="step-number">
                    {num}
                </div>

                <h4>{title}</h4>

                <p>{text}</p>

            </div>
            """, unsafe_allow_html=True)


# --------------------------------------------------
# DISEASE PREDICTOR
# --------------------------------------------------

def disease_predictor():

    st.title("🩺 Disease Predictor")
    st.write(
        "Use our machine learning models to estimate disease risk."
    )

    st.markdown("---")

    disease = st.selectbox(
        "Select Disease Model",
        [
            "Diabetes",
            "Heart Disease"
        ]
    )

    st.subheader(f"{disease} Prediction")

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=30
        )

        if disease == "Diabetes":

            glucose = st.number_input(
                "Glucose Level",
                min_value=0.0,
                value=120.0
            )

            bmi = st.number_input(
                "BMI",
                min_value=0.0,
                value=24.0
            )

            blood_pressure = st.number_input(
                "Blood Pressure",
                min_value=0.0,
                value=80.0
            )

        else:

            cholesterol = st.number_input(
                "Cholesterol",
                min_value=0.0,
                value=200.0
            )

            heart_rate = st.number_input(
                "Maximum Heart Rate",
                min_value=0.0,
                value=150.0
            )

    with col2:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        smoking = st.selectbox(
            "Smoking",
            ["No", "Yes"]
        )

        family_history = st.selectbox(
            "Family History",
            ["No", "Yes"]
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "🔍 Predict Disease",
        use_container_width=True
    ):

        # ------------------------------------------------
        # CONNECT YOUR PYTORCH MODEL HERE
        # ------------------------------------------------

        st.info(
            "Model integration will be added here. "
            "Connect your trained PyTorch model in Phase 1."
        )


# --------------------------------------------------
# AI CHAT
# --------------------------------------------------

def ai_chat():

    st.title("💬 AI Chat Assistant")

    st.write(
        "Ask questions about health, symptoms, nutrition, "
        "fitness, or general medical information."
    )

    st.markdown("---")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input(
        "Ask MedAI something..."
    )

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        # ------------------------------------------------
        # CLAUDE API WILL GO HERE
        # ------------------------------------------------

        response = (
            "This is the AI response area. "
            "Connect your Claude API in Phase 3."
        )

        with st.chat_message("assistant"):
            st.write(response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })


# --------------------------------------------------
# IMAGE ANALYSER
# --------------------------------------------------

def image_analyser():

    st.title("🖼️ Medical Image Analyser")

    st.write(
        "Upload a chest X-ray and let the trained CNN model "
        "analyze the image."
    )

    st.markdown("---")

    uploaded_file = st.file_uploader(
        "Upload Chest X-Ray",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        st.image(
            uploaded_file,
            caption="Uploaded X-Ray",
            use_container_width=True
        )

        if st.button(
            "🔬 Analyse Image",
            use_container_width=True
        ):

            # --------------------------------------------
            # CNN MODEL WILL GO HERE
            # --------------------------------------------

            st.info(
                "CNN image analysis will be connected "
                "in Phase 4."
            )


# --------------------------------------------------
# HEALTH INSIGHTS
# --------------------------------------------------

def health_insights():

    st.title("📊 Health Insights")

    st.write(
        "Your prediction history and health information."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Predictions",
            "12"
        )

    with col2:
        st.metric(
            "Images Analysed",
            "5"
        )

    with col3:
        st.metric(
            "AI Chats",
            "18"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Recent Activity")

    data = {
        "Date": [
            "02 Sep 2026",
            "30 Aug 2026",
            "27 Aug 2026"
        ],
        "Type": [
            "Diabetes Prediction",
            "Heart Disease Prediction",
            "X-Ray Analysis"
        ],
        "Result": [
            "Low Risk",
            "Moderate Risk",
            "Analysis Complete"
        ]
    }

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# PROFILE
# --------------------------------------------------

def profile():

    st.title("👤 Profile")

    st.write(
        "Manage your MedAI profile."
    )

    st.markdown("---")

    name = st.text_input(
        "Name",
        "MedAI User"
    )

    email = st.text_input(
        "Email",
        "user@example.com"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

    if st.button(
        "Save Profile",
        use_container_width=True
    ):
        st.success(
            "Profile updated successfully."
        )


# --------------------------------------------------
# ABOUT
# --------------------------------------------------

def about():

    st.title("ℹ️ About MedAI")

    st.markdown("""
    ## MedAI

    MedAI is an educational AI healthcare project that
    combines machine learning, deep learning and AI
    assistance into a single application.

    ### Planned Technologies

    **Machine Learning**
    - PyTorch
    - Diabetes prediction
    - Heart disease prediction

    **Deep Learning**
    - CNN
    - Chest X-ray analysis

    **AI Assistant**
    - Claude API

    **Frontend**
    - Streamlit

    **Deployment**
    - Streamlit Cloud

    > ⚠️ MedAI is an educational project and should not
    > be used as a replacement for professional medical
    > diagnosis or treatment.
    """)


# --------------------------------------------------
# PAGE ROUTER
# --------------------------------------------------

if st.session_state.page == "Home":

    home_page()

elif st.session_state.page == "Disease Predictor":

    disease_predictor()

elif st.session_state.page == "AI Chat Assistant":

    ai_chat()

elif st.session_state.page == "Image Analyser":

    image_analyser()

elif st.session_state.page == "Health Insights":

    health_insights()

elif st.session_state.page == "Profile":

    profile()

elif st.session_state.page == "About":

    about()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    © 2026 MedAI &nbsp; • &nbsp;
    AI-powered healthcare education
</div>
""", unsafe_allow_html=True)