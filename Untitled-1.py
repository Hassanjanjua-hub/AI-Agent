import streamlit as st

with st.sidebar:
    st.image("https://via.placeholder.com/150x150.png?text= ")
    st.title("About This Agent")
    st.write("Built by Dr. Science AI Academy")
    st.write("Powered by Google Gemini (free tier)")
    st.divider()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()