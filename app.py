import streamlit as st
import random

from questions import QUESTIONS
from evaluator import evaluate_answer

# Page Config
st.set_page_config(
    page_title="AI Interview Simulator",
    page_icon="🎤"
)

# Session State
if "history" not in st.session_state:
    st.session_state.history = []

# Title
st.title("🎤 AI Interview Simulator")

# Role Selection
role = st.selectbox(
    "Select Role",
    list(QUESTIONS.keys())
)

# Random Question
current_question = random.choice(
    QUESTIONS[role]
)

question = current_question["question"]
keywords = current_question["keywords"]

# Display Question
st.subheader("Interview Question")
st.info(question)

# Answer Input
answer = st.text_area(
    "Write Your Answer",
    height=200
)

# Evaluate
if st.button("Evaluate"):

    score = evaluate_answer(
        answer,
        keywords
    )

    # Save History
    st.session_state.history.append(score)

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

    # Keywords Found
    st.subheader("✅ Keywords Found")

    found_keywords = []

    for keyword in keywords:

        if keyword.lower() in answer.lower():

            found_keywords.append(keyword)

    if found_keywords:

        for keyword in found_keywords:

            st.success(f"✅ {keyword}")

    else:

        st.warning(
            "No important keywords detected."
        )

    # Missing Keywords
    st.subheader("📖 Missing Concepts")

    missing_keywords = []

    for keyword in keywords:

        if keyword.lower() not in answer.lower():

            missing_keywords.append(keyword)

    if missing_keywords:

        for keyword in missing_keywords:

            st.info(
                f"Include: {keyword}"
            )

    else:

        st.success(
            "🎉 Excellent! All important concepts covered."
        )

    # Performance Summary
    st.subheader("📈 Performance Summary")

    st.metric(
        "Interview Score",
        f"{score}/10"
    )

    st.progress(score / 10)

    # Recommendation
    st.subheader("🎯 Career Recommendation")

    if score >= 8:

        st.success(
            "You are performing at a strong interview level."
        )

    elif score >= 5:

        st.warning(
            "You have a good foundation but need more practice."
        )

    else:

        st.error(
            "Spend more time learning the concepts before interviews."
        )

# Interview History
st.subheader("📊 Interview History")

if st.session_state.history:

    for i, score in enumerate(
        st.session_state.history,
        start=1
    ):
        st.write(
            f"Attempt {i}: {score}/10"
        )

    avg_score = (
        sum(st.session_state.history)
        / len(st.session_state.history)
    )

    st.metric(
        "Average Score",
        round(avg_score, 2)
    )
