import streamlit as st
import google.generativeai as genai

# =============================================
# DR. SCIENCE AI ACADEMY — AI Chat App
# Your agent as a real website
# =============================================


# Page settings — must be first Streamlit command
st.set_page_config(
page_title="Dr. Science AI Agent",
page_icon="",
layout="centered"
)
# Your API key
GEMINI_KEY = "YOUR_GEMINI_KEY_HERE"
SYSTEM_PROMPT = """
You are a helpful AI assistant created by Dr. Science AI Academy.
You are friendly, clear, and encouraging.
Always keep your answers concise and easy to understand.
If asked something harmful, politely decline and redirect.
"""
# Initialise session state for chat history
if "messages" not in st.session_state:
  st.session_state.messages = []
if "chat" not in st.session_state:
  genai.configure(apiKey=GEMINI_KEY)
  model = genai.GenerativeModel("gemini-1.5-flash",
      system_instruction=SYSTEM_PROMPT)
  st.session_state.chat = model.start_chat(history=[])

# Header
st.title(" Dr. Science AI Agent")
st.caption("Powered by Google Gemini · Built by Dr. Science AI Academy")
st.divider()

# Show all previous messages
for msg in st.session_state.messages:
   with st.chat_message(msg["role"]):
    st.write(msg["content"])

# Chat input bar at the bottom
user_input = st.chat_input("Ask me anything...")


if user_input:
  # Show user message
  st.session_state.messages.append({"role": "user", "content": user_input})
  with st.chat_message("user"):
     st.write(user_input)


# Get AI response
with st.chat_message("assistant"):
 with st.spinner("Thinking..."):
   try:
      response = st.session_state.chat.send_message(user_input)
      answer = response.text
   except Exception as e:
      answer = f"Sorry, I encountered an error: {e}"
st.write(answer)


# Save AI message to history
st.session_state.messages.append({"role": "assistant", "content": answer})
