import streamlit as st
from google import genai
from google.genai import types
from theme import inject_css, html, page_header, meta_strip, footer, ico

inject_css()

SYSTEM_PROMPT = """You are MediAI, a helpful and empathetic AI health assistant.
You help users understand health conditions, symptoms, and general wellness advice.
Always recommend consulting a real doctor for diagnosis and treatment.
Keep responses clear, concise and easy to understand.
Never diagnose — only educate and inform."""

EMERGENCY_WORDS = (
    "chest pain", "can't breathe", "cannot breathe", "trouble breathing",
    "difficulty breathing", "stroke", "unconscious", "severe bleeding",
    "overdose", "suicid",
)

PROMPTS = [
    "Symptoms of diabetes?",
    "How to lower blood pressure?",
    "What causes chest pain?",
    "How to improve heart health?",
    "What is a healthy BMI?",
    "Foods that support heart health?",
]


@st.cache_resource
def get_client():
    return genai.Client(api_key=st.secrets["GEMINI_API_KEY"])


client = get_client()

st.session_state.setdefault("messages", [])
st.session_state.setdefault("quick_q", None)


def ask(question: str):
    st.session_state.quick_q = question


# the chat bar is pinned to the bottom of the page wherever it is called
typed = st.chat_input("Ask a health question...")
user_input = st.session_state.quick_q or typed
st.session_state.quick_q = None

# header
head, clear = st.columns([5, 1])
with head:
    page_header("message", "AI Health Assistant", "Ask health questions in plain English.")
with clear:
    if st.session_state.messages and st.button("Clear", icon=":material/delete:"):
        st.session_state.messages = []
        st.rerun()
meta_strip(["Powered by Gemini", "Streaming replies", "Educational use only"])

# welcome screen or compact quick prompts
started = bool(st.session_state.messages) or bool(user_input)
if not started:
    html(f'''<div class="welcome"><div class="welcome-ico">{ico("stethoscope")}</div>
    <div class="welcome-title">How can I help today?</div>
    <div class="welcome-sub">Ask about symptoms, conditions or healthy habits. I can explain and inform, but I do not diagnose.</div></div>''')
    with st.container(key="prompts"):
        for start in range(0, len(PROMPTS), 3):
            for col, q in zip(st.columns(3), PROMPTS[start:start + 3]):
                with col:
                    st.button(q, key=f"prompt_{q}", on_click=ask, args=(q,))
else:
    with st.container(key="chips"):
        for col, q in zip(st.columns(len(PROMPTS)), PROMPTS):
            with col:
                st.button(q, key=f"chip_{q}", on_click=ask, args=(q,))

# conversation history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# handle a new message
if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)

    if any(word in user_input.lower() for word in EMERGENCY_WORDS):
        st.error(
            "If this could be an emergency, contact your local emergency number or a crisis line right now. "
            "Do not wait for a chat reply.",
            icon=":material/warning:",
        )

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
        placeholder.markdown("_Thinking..._")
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
            st.session_state.messages.pop()  # drop the unanswered question
            placeholder.empty()
            st.error(f"Something went wrong: {e}")
            st.stop()

    st.session_state.messages.append({"role": "assistant", "content": full_reply})

footer()