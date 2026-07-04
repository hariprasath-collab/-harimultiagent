import streamlit as st
import requests

# ---------------- Page Config ---------------- #
st.set_page_config(
    page_title="Hari's Multi Agent",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CSS ---------------- #
st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#0F172A,#1E3A8A);
}

[data-testid="stSidebar"]{
    background:#111827;
}

h1{
    text-align:center;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ---------------- #

with st.sidebar:

    st.title("🤖 Hari's AI")

    st.markdown("---")

    st.write("### Available Agents")
    st.write("🔍 Search Agent")
    st.write("💻 Coding Agent")

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- Session ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- Title ---------------- #

st.title("🤖 Hari's Multi-Agent")
st.caption("Powered by FastAPI • LangChain • Ollama")

# ---------------- Display Previous Messages ---------------- #

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Chat Input ---------------- #

prompt = st.chat_input("💬 Type your message and press Enter...")

# ---------------- Send ---------------- #

if prompt:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Get AI response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking..."):

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/chatbot",
                    json={"request": prompt},
                    timeout=120
                )

                if response.ok:
                    answer = response.json().get(
                        "response",
                        "No response received."
                    )
                else:
                    answer = f"❌ Error {response.status_code}\n\n{response.text}"

            except requests.exceptions.ConnectionError:
                answer = "❌ Cannot connect to FastAPI.\n\nMake sure uvicorn is running."

            except requests.exceptions.Timeout:
                answer = "⏳ Request timed out."

            except Exception as e:
                answer = f"❌ {e}"

            st.markdown(answer)

    # Save assistant reply
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )