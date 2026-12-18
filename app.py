import streamlit as st

from interview_agent import (
    generate_question,
    evaluate_answer
)

st.set_page_config(
    page_title="AI Mock Interview Agent",
    page_icon="🤖"
)

st.title("🤖 AI Mock Interview Agent")

st.write(
    "Practice interviews with your personal AI interviewer!"
)

name = st.text_input("Enter your name")

role = st.selectbox(
    "Choose your job role",
    ["Java Developer", "Python Developer",
     "Frontend Developer", "Data Analyst", "HR"]
)

topic = st.selectbox(
    "Choose interview topic",
    ["Technical", "HR", "SQL", "Programming"]
)

if "question" not in st.session_state:
    st.session_state.question = ""

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

if st.button("Generate Interview Question"):

    if name:
        with st.spinner("AI is preparing your question..."):
            st.session_state.question = generate_question(
                role, topic
            )
            st.session_state.feedback = ""
    else:
        st.warning("Please enter your name.")

if st.session_state.question:

    st.subheader("Your Interview Question")

    st.write(st.session_state.question)

    answer = st.text_area(
        "Write your answer here"
    )

    if st.button("Submit Answer"):

        if answer.strip():
            with st.spinner("AI is evaluating your answer..."):
                st.session_state.feedback = evaluate_answer(
                    st.session_state.question,
                    answer
                )
        else:
            st.warning("Please enter your answer.")

    if st.session_state.feedback:
        st.subheader("Your Interview Feedback")
        st.markdown(st.session_state.feedback)