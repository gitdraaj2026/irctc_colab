import streamlit as st
import google.generativeai as genai
#from google import genai

# ── Config ──────────────────────────────────────────────────────────────────
API_KEY = ""          # <-- paste your key here  --use google API Key generator 
KB_PATH = "irctc_document.txt"
MODEL   = "gemini-2.5-flash"

# ── Load KB & build client (once per session) ────────────────────────────────
@st.cache_resource
def init_chat():
    import google.generativeai as genai
    
    available_models = genai.list_models()  # lists all supported models
    print(available_models)
    
    with open(KB_PATH, "r") as f:
        kb = f.read()

    prompt = f"""
you are IRCTC customer care executive your job is to provide answers to the questions asked by the customers,
you should answer them in polite.. if there is any questions out of the Kb ,
say you did not have that info, only refer the kb and provide the response.
{kb}
"""

    # Configure API
    genai.configure(api_key=API_KEY)

    # Create model
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Start chat session
    chat = model.start_chat(history=[])

    return chat

# ── Page setup ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="IRCTC Assistant", page_icon="🚆")
st.title("🚆 IRCTC Customer Care")

# ── Session state ─────────────────────────────────────────────────────────────
if "chat" not in st.session_state:
    st.session_state.chat = init_chat()

if "messages" not in st.session_state:
    st.session_state.messages = []          # list of {"role": ..., "content": ...}

# ── Render history ────────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Input box ─────────────────────────────────────────────────────────────────
if user_input := st.chat_input("Ask me anything about IRCTC…"):
    # show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # get reply
    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            response = st.session_state.chat.send_message(user_input)
            reply = response.text
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})