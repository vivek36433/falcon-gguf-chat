import streamlit as st
from llama_cpp import Llama

# ===== CONFIG =====
MODEL_PATH = "Falcon3-3B-Instruct-q4_k_m.gguf"  # change this
USE_GPU = False

# ===== LOAD MODEL (cached) =====
@st.cache_resource
def load_model():
    return Llama(
        model_path=MODEL_PATH,
        n_ctx=2048,
        n_threads=8,
        n_gpu_layers=-1 if USE_GPU else 0,
        verbose=False
    )

llm = load_model()

# ===== UI =====
st.set_page_config(page_title="Falcon Chat", layout="wide")
st.title("Falcon GGUF Chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Ask something..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.create_chat_completion(
                messages=st.session_state.messages,
                max_tokens=300,
                temperature=0.7,
                top_p=0.9
            )

            reply = response["choices"][0]["message"]["content"]
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})