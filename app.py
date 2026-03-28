import streamlit as st
from main import autonomous_agent

st.set_page_config(page_title="AI Coding Agent", layout="wide")

st.title("🤖 Autonomous AI Coding Agent")
st.markdown("### 🚀 Write → Run → Debug → Improve")

# Language selector
language = st.selectbox("Choose Language", ["Python", "Java", "C++"])

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Enter your coding task...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.spinner("🤖 AI is working..."):
        code, output, error, explanation = autonomous_agent(user_input, language)

    st.session_state.messages.append({
        "role": "assistant",
        "code": code,
        "output": output,
        "error": error,
        "explanation": explanation
    })

# Display messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])

    else:
        with st.chat_message("assistant"):
            st.subheader("💻 Generated Code")
            st.code(msg["code"], language="python")

            st.download_button(
                "⬇️ Download Code",
                msg["code"],
                file_name="generated_code.py"
            )

            st.subheader("▶️ Output")
            if msg["output"]:
                st.success(msg["output"])
            else:
                st.info("No output")

            if msg["error"]:
                st.subheader("❌ Error")
                st.error(msg["error"])

            with st.expander("📖 Code Explanation"):
                st.write(msg["explanation"])