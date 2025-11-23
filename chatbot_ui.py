import streamlit as st
import requests
import json

st.set_page_config(page_title="Recipe Chef Chatbot", page_icon="🍳", layout="wide")

st.title("🍳 Local Recipe Chef Chatbot")
st.markdown("**Enter ingredients → Get instant recipes!** (Powered by local Gemma LLM)")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("What ingredients do you have? (e.g., egg, onion, tomato)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Cooking up a recipe..."):
            try:
                response = requests.post("http://127.0.0.1:8000/recipe", json={"ingredients": prompt})
                if response.status_code == 200:
                    recipe = response.json()["recipe"]
                else:
                    recipe = "Backend error – ensure server is running on port 8000."
            except requests.exceptions.ConnectionError:
                recipe = "Server not running. Start with: uvicorn app:app --reload"
        
        st.markdown(f"**{recipe}**")
        st.session_state.messages.append({"role": "assistant", "content": recipe})

# Sidebar info
with st.sidebar:
    st.header("Quick Start")
    st.code("uvicorn app:app --reload  # Terminal 1")
    st.code("streamlit run chatbot_ui.py  # Terminal 2")
    st.markdown("---")
    st.header("Sample Inputs")
    st.info("egg, onion → Egg Bhurji")
    st.info("potato, tomato → Aloo Curry")