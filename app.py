import streamlit as st

from src.database import load_data
from src.generator import generate_quiz

st.set_page_config(page_title="Sports Quiz Generator", page_icon="🏆")

st.title("🏆 AI Sports Quiz Generator")

load_data()

sport = st.selectbox(
    "Select Sport",
    ["Football", "Cricket", "Basketball", "Tennis", "Badminton", "Hockey"]
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

if st.button("Generate Quiz"):
    with st.spinner("Generating quiz..."):
        quiz = generate_quiz(sport, difficulty)

    st.markdown("## Quiz")
    st.write(quiz)