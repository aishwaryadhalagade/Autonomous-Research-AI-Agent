import streamlit as st
import requests

st.title("Autonomous Research AI Agent")

topic = st.text_input("Enter research topic")

if st.button("Run Research"):

    response = requests.post(
        "http://127.0.0.1:8000/research",
        json={"topic": topic}
    )

    report = response.json()["report"]

    st.write(report)