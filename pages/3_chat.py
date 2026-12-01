import streamlit as st
from google import genai
from google.genai import types
from theme import setup_page, render_nav, page_header, empty_state, footer

setup_page("Health Chat — MediAI", "💬")
render_nav()

SYSTEM_PROMPT = """You are MediAI, a helpful and empathetic AI health assistant.
You help users understand health conditions, symptoms, and general wellness advice.
Always recommend consulting a real doctor for diagnosis and treatment.
Keep responses clear, concise and easy to understand.
Never diagnose — only educate and inform."""


@st.cache_resource
def get_client():
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


client = get_client()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "quick_q" not in st.session_state:
    st.session_state.quick_q = None

head, clear = st.columns([5, 1])
with head:
    page_header("💬", "AI Health Assistant", "Ask health questions in plain English. Powered by Gemini.")
with clear:
    if st.session_state.messages and st.button("🗑️ Clear"):
        st.session_state.messages = []
        st.rerun()

QUICK = [
    "Symptoms of diabetes?",
    "How to lower blood pressure?",
    "What causes chest pain?",
    "How to improve heart health?",
    "What is a healthy BMI?",
]
with st.container(key="chips"):
    for i, (col, q) in enumerate(zip(st.columns(len(QUICK)), QUICK)):
        with col:
            if st.button(q, key=f"qq_{i}"):
                st.session_state.quick_q = q

user_input = st.session_state.quick_q
st.session_state.quick_q = None

if not st.session_state.messages and not user_input:
    empty_state("💬", "Ask about symptoms, conditions or healthy habits.<br>Pick a quick question above or type below.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

typed = st.chat_input("Ask a health question...")
if typed:
    user_input = typed

if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)

    # Gemini only accepts the roles "user" and "model"
    history = [
        types.Content(
            role="model" if m["role"] == "assistant" else "user",
            parts=[types.Part(text=m["content"])],
        )
        for m in st.session_state.messages
    ]
    current = types.Content(role="user", parts=[types.Part(text=user_input)])

    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_reply = ""
        try:
            stream = client.models.generate_content_stream(
                model="gemini-3.6-flash",
                contents=history + [current],
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    max_output_tokens=1024,
                    temperature=0.7,
                ),
            )
            for chunk in stream:
                if chunk.text:
                    full_reply += chunk.text
                    placeholder.markdown(full_reply + "▌")
            placeholder.markdown(full_reply)
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    st.session_state.messages.append({"role": "assistant", "content": full_reply})

footer()