import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Dev Copilot", layout="wide")

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------- PREMIUM CSS ----------------
st.markdown("""
<style>
/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: #e2e8f0;
}

/* Center container */
.main {
    max-width: 900px;
    margin: auto;
}

/* Chat bubbles */
.user {
    background: linear-gradient(135deg, #6366f1, #4f46e5);
    padding: 14px;
    border-radius: 12px;
    margin: 10px 0;
    color: white;
}

.bot {
    background: rgba(255,255,255,0.05);
    padding: 14px;
    border-radius: 12px;
    margin: 10px 0;
    backdrop-filter: blur(10px);
}

/* Buttons */
.stButton>button {
    border-radius: 10px;
    background: #1f2937;
    color: white;
    border: 1px solid #374151;
}
.stButton>button:hover {
    background: #374151;
}

/* Section cards */
.card {
    background: rgba(255,255,255,0.04);
    padding: 16px;
    border-radius: 14px;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("⚡ AI Dev Copilot")
    temperature = st.slider("Creativity", 0.0, 1.0, 0.3)

    st.markdown("---")
    st.markdown("### 🚀 Quick Actions")
    action = st.radio(
        "Select Mode",
        ["General Chat", "Explain Code", "Debug Code", "Optimize Code"]
    )

    if st.button("🧹 Clear"):
        st.session_state.messages = []
        st.rerun()

# ---------------- SESSION ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- STREAM FUNCTION ----------------
def stream_response(messages):
    stream = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=temperature,
        stream=True
    )

    full = ""
    placeholder = st.empty()

    for chunk in stream:
        if chunk.choices[0].delta.content:
            full += chunk.choices[0].delta.content
            placeholder.markdown(f"<div class='bot'>{full}▌</div>", unsafe_allow_html=True)

    placeholder.markdown(f"<div class='bot'>{full}</div>", unsafe_allow_html=True)
    return full

# ---------------- HEADER ----------------
st.markdown("<h1 style='text-align:center;'>💻 AI Developer Copilot</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:gray;'>Code. Debug. Optimize. Faster 🚀</p>", unsafe_allow_html=True)

# ---------------- CHAT HISTORY ----------------
for msg in st.session_state.messages:
    role = "user" if msg["role"] == "user" else "bot"
    st.markdown(f"<div class='{role}'>{msg['content']}</div>", unsafe_allow_html=True)

# ---------------- INPUT ----------------
user_input = st.chat_input("Ask anything about code...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.markdown(f"<div class='user'>{user_input}</div>", unsafe_allow_html=True)

    # -------- PROMPT MODES --------
    if action == "Explain Code":
        prompt = f"Explain this code clearly with examples:\n{user_input}"
    elif action == "Debug Code":
        prompt = f"Find bugs and fix this code:\n{user_input}"
    elif action == "Optimize Code":
        prompt = f"Optimize and improve performance of this code:\n{user_input}"
    else:
        prompt = user_input

    messages = [{"role": "user", "content": prompt}]

    response = stream_response(messages)

    st.session_state.messages.append({"role": "assistant", "content": response})

    # ---------------- STRUCTURED OUTPUT ----------------
    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("📌 Key Insights")
        st.write("✔ Summary generated from response")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("💡 Suggestions")
        st.write("✔ Improvements & best practices")
        st.markdown("</div>", unsafe_allow_html=True)