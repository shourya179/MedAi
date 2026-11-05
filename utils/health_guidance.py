import streamlit as st


HEALTH_GUIDANCE = {
    "diabetes": {
        "title": "Diabetes Risk Guidance",
        "explanation": (
            "This model estimates diabetes risk from the submitted "
            "measurements. It cannot confirm or rule out diabetes."
        ),
        "actions": [
            "Discuss HbA1c and blood glucose testing with a healthcare professional.",
            "Review your diet and physical activity habits.",
            "Follow up with a clinician if you have concerning symptoms or risk factors."
        ],
        "precautions": [
            "Limit sugary drinks and excessive added sugar.",
            "Avoid prolonged inactivity; choose physical activity appropriate for your health.",
            "Do not start, stop, or change medication based on this prediction.",
            "Do not skip recommended medical checkups."
        ],
        "warning_signs": [
            "Persistent excessive thirst or frequent urination.",
            "Unexplained weight loss or unusual fatigue.",
            "Seek emergency care for vomiting, abdominal pain, deep or rapid breathing, or confusion."
        ]
    },

    "heart": {
        "title": "Heart Health Guidance",
        "explanation": (
            "This model estimates a pattern associated with heart disease "
            "in its training data. It is not a clinical cardiac assessment."
        ),
        "actions": [
            "Discuss the result with a qualified healthcare professional.",
            "Ask your clinician whether further assessment or tests are appropriate.",
            "Review blood pressure, cholesterol, and other cardiovascular risk factors."
        ],
        "precautions": [
            "Avoid smoking and tobacco.",
            "Limit excess salt and follow a balanced diet.",
            "Choose physical activity appropriate to your health and medical advice.",
            "Do not change prescribed heart medication without medical advice."
        ],
        "warning_signs": [
            "New or worsening chest discomfort or unusual breathlessness needs prompt medical assessment.",
            "Call emergency services for chest pressure or pain, especially with sweating, nausea, faintness, or pain spreading to the arm, jaw, or back.",
            "Do not wait for an AI result if you think you may be having a heart attack."
        ]
    },

    "xray": {
        "title": "Chest X-ray Guidance",
        "explanation": (
            "The model classifies the uploaded image based on patterns "
            "learned during training. It does not provide a radiological diagnosis."
        ),
        "actions": [
            "Have the X-ray reviewed by a qualified radiologist or treating clinician.",
            "Discuss the findings alongside your symptoms and medical history.",
            "Follow the clinician's advice about further evaluation or follow-up."
        ],
        "precautions": [
            "Do not self-diagnose from the AI classification.",
            "Do not start antibiotics or other medication based on the model output.",
            "Do not delay medical evaluation because an image is classified as normal.",
            "Use appropriate precautions if you have a respiratory infection."
        ],
        "warning_signs": [
            "Seek medical assessment for persistent fever, cough, or worsening breathlessness.",
            "Seek emergency care for severe difficulty breathing, blue or grey lips, or confusion."
        ]
    }
}


def show_health_guidance(condition: str):
    """Render educational guidance after a model prediction."""

    guidance = HEALTH_GUIDANCE[condition]

    st.markdown("---")
    st.subheader("📋 Understand Your Result")
    st.info(guidance["explanation"])

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("### ✅ Recommended Actions")
        for item in guidance["actions"]:
            st.markdown(f"- {item}")

    with col2:
        st.markdown("### 🛡️ Precautions")
        for item in guidance["precautions"]:
            st.markdown(f"- {item}")

    st.markdown("### 🚨 Warning Signs")
    for item in guidance["warning_signs"]:
        st.markdown(f"- {item}")

    st.markdown("---")
    st.markdown("### 💬 Need more information?")

    if st.button(
        "Discuss this result with MedAI Assistant",
        key=f"chat_{condition}",
        use_container_width=True
    ):
        st.session_state["health_context"] = (
            f"User received a {guidance['title']} result. "
            "Explain that this is an educational model output, "
            "not a diagnosis. Answer questions using safe, "
            "general health information."
        )
        st.switch_page("pages/3_chat.py")

    st.caption(
        "Medical disclaimer: This guidance is educational and "
        "does not replace professional medical advice, diagnosis, "
        "or treatment. Seek medical attention when needed."
    )
