import streamlit as st

st.set_page_config(page_title="Azure Demo App")

st.title("Azure VM + Docker + ACR Demo")

st.success("Application deployed successfully!")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write(f"Hello, {name} 👋")

st.divider()

st.write("This app is running inside Docker on Azure VM.")