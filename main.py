import streamlit as st
import os
import json
from utils import (
    initial_greeting,
    generate_questions_prompt,
    check_exit,
    end_conversation,
    call_model
)

# Page setup
st.set_page_config(page_title="AI Hiring Assistant")
st.title("💼 AI Hiring Assistant")

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.candidate_info = {}
    st.session_state.finished = False
    st.session_state.started = False

# Question list
questions = [
    {"key": "full_name", "question": "What's your full name?"},
    {"key": "email", "question": "Great! What's your email address?"},
    {"key": "phone", "question": "Your phone number?"},
    {"key": "location", "question": "Where are you currently located?"},
    {"key": "experience", "question": "How many years of experience do you have?"},
    {"key": "position", "question": "What position are you applying for?"},
    {"key": "tech_stack", "question": "Which technologies are you proficient in? (e.g., Python, React, SQL, etc.)"}
]

# Step 0: Initial greeting
if st.session_state.step == 0 and not st.session_state.started:
    st.write(initial_greeting())
    if st.button("Start"):
        st.session_state.step = 1
        st.session_state.started = True
        st.rerun()
    st.stop()

# Steps 1 to N: Ask each question
if 1 <= st.session_state.step <= len(questions):
    current_q = questions[st.session_state.step - 1]
    answer = st.text_input(current_q["question"], key=f"q_{current_q['key']}")

    if answer:
        if check_exit(answer):
            st.write("👋 Exiting. Thank you!")
            st.stop()

        st.session_state.candidate_info[current_q["key"]] = answer
        st.session_state.step += 1
        st.rerun()

# Final Step: Generate technical questions and save
elif not st.session_state.finished:
    tech_stack = st.session_state.candidate_info.get("tech_stack", "")
    prompt = generate_questions_prompt(tech_stack)

    st.write("🔍 Generating questions based on your tech stack...")

    with st.spinner("Thinking..."):
        questions_out = call_model([{"role": "user", "content": prompt}])

    st.markdown("### 🤖 Technical Questions")
    st.write(questions_out)

    st.write(end_conversation(st.session_state.candidate_info["full_name"]))

    # Ensure 'responses' folder exists
    if os.path.isfile("responses"):
        os.remove("responses")
    os.makedirs("responses", exist_ok=True)

    filename = st.session_state.candidate_info["full_name"].replace(" ", "_").lower() + ".json"
    filepath = os.path.join("responses", filename)

    st.session_state.candidate_info["technical_questions"] = questions_out

    with open(filepath, "w") as f:
        json.dump(st.session_state.candidate_info, f, indent=2)

    st.success(f"✅ Your information has been saved to `{filepath}`")
    st.session_state.finished = True

# Restart button
if st.session_state.finished:
    if st.button("🔁 Restart"):
        st.session_state.clear()
        st.rerun()
