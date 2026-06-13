import streamlit as st
import random

from questions import QUESTIONS
from evaluator import evaluate_answer

st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎤"
)

st.title("🎤 AI Interview Simulator")

role = st.selectbox(
    "Select Role",
    list(QUESTIONS.keys())
)

current_question = random.choice(
    QUESTIONS[role]
)

question = current_question["question"]
keywords = current_question["keywords"]

st.subheader("Interview Question")
st.info(question)

answer = st.text_area(
    "Write Your Answer",
    height=200
)

if st.button("Evaluate"):

    score = evaluate_answer(
        answer,
        keywords
    )

    st.subheader("📊 Result")

    st.success(
        f"Score: {score}/10"
    )

    if score >= 8:
        st.success("🏆 Excellent Answer")
    elif score >= 5:
        st.warning("👍 Good Answer")
    else:
        st.error("📚 Needs Improvement")

    st.subheader("✅ Keywords Found")

    found = []

    for keyword in keywords:
        if keyword.lower() in answer.lower():
            found.append(keyword)

    if found:
        for item in found:
            st.success(f"✅ {item}")
    else:
        st.warning("No important keywords found")

    st.subheader("📖 Missing Concepts")

    missing = []

    for keyword in keywords:
        if keyword.lower() not in answer.lower():
            missing.append(keyword)

    if missing:
        for item in missing:
            st.info(f"Include: {item}")
    else:
        st.success("🎉 Excellent coverage of concepts")

    st.subheader("📈 Performance")

    st.metric(
        "Interview Score",
        f"{score}/10"
    )

    st.progress(score / 10)