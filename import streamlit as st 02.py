import streamlit as st

st.title(" Component Demo")

# Text input
name = st.text_input("Your name:")


# Button
clicked = st.button("Say Hello")
if clicked and name:
  st.success(f"Hello, {name}! ")
elif clicked and not name:
  st.error("Please enter your name first!")

  
# Spinner demo
if st.button("Loading Demo"):
    import time
    with st.spinner("Thinking..."):
         time.sleep(2)
st.success("Done!")
