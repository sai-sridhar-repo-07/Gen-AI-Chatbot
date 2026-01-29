import streamlit as st
import requests
import uuid
import json
from datetime import datetime

st.set_page_config(page_title="GenAI Assistant", layout="wide")

if "sessions" not in st.session_state:
    st.session_state.sessions = {}

if "current" not in st.session_state:
    sid = str(uuid.uuid4())
    st.session_state.current = sid
    st.session_state.sessions[sid] = []

with st.sidebar:
    st.title("🤖 GenAI Assistant")

    if st.button("➕ New Chat"):
        sid = str(uuid.uuid4())
        st.session_state.current = sid
        st.session_state.sessions[sid] = []

    st.markdown("### 💬 Chats")
    for sid in st.session_state.sessions:
        if st.button(sid[:8]):
            st.session_state.current = sid

    if st.button("💾 Save Chats"):
        with open("saved_chats.json", "w") as f:
            json.dump(st.session_state.sessions, f, indent=2)
        st.success("Chats saved")

st.title("Chat")

messages = st.session_state.sessions[st.session_state.current]

for m in messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        st.caption(m["time"])

prompt = st.chat_input("Ask about DS, ML, careers...")

if prompt:
    messages.append({
        "role": "user",
        "content": prompt,
        "time": datetime.now().strftime("%H:%M")
    })

    res = requests.post(
        "http://localhost:8000/chat",
        json={"message": prompt, "history": messages}
    ).json()["response"]

    messages.append({
        "role": "assistant",
        "content": res,
        "time": datetime.now().strftime("%H:%M")
    })

    st.rerun()

if st.button("🔗 Share Chat"):
    chat_text = "\n".join(f"{m['role']}: {m['content']}" for m in messages)
    st.text_area("Copy this", chat_text, height=200)
