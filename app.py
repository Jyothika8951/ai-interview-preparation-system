import re
from agents.question_agent import question_agent
from agents.feedback_agent import feedback_agent
import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="AI Interview Preparation System")

st.title("AI Interview Preparation System")

# ---------------- SESSION STATE ----------------
if "questions" not in st.session_state:
    st.session_state.questions = []

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "scores" not in st.session_state:
    st.session_state.scores = []

if "show_report" not in st.session_state:
    st.session_state.show_report = False

if "show_badge" not in st.session_state:
    st.session_state.show_badge = False

# ---------------- RESUME UPLOAD ----------------
st.subheader("Upload Resume (Optional)")

uploaded_file = st.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    st.session_state.resume_text = text

    st.success("Resume uploaded successfully!")

# ---------------- INTERVIEW TYPE ----------------
role = st.selectbox(
    "Select Interview Type",
    ["HR Interview", "Technical Interview"]
)

# ---------------- START INTERVIEW ----------------
if st.button("Start Interview"):

    st.session_state.scores = []
    st.session_state.feedback = ""

    # Resume Based Questions
    if st.session_state.resume_text:

        if role == "HR Interview":

            prompt = f"""
You are an HR interviewer.

Based on this resume:

{st.session_state.resume_text}

Generate 5 HR interview questions.

Focus on:
- Self introduction
- Strengths and weaknesses
- Communication skills
- Teamwork
- Career goals
- Resume projects

Return only numbered questions.
"""

        else:

            prompt = f"""
You are a Technical interviewer.

Based on this resume:

{st.session_state.resume_text}

Generate 5 technical interview questions.

Focus on:
- Python
- OOP
- Data Structures
- Projects
- Technical skills

Return only numbered questions.
"""

    else:

        if role == "HR Interview":

            prompt = """
Generate 5 beginner HR interview questions.

Return only numbered questions.
"""

        else:

            prompt = """
Generate 5 beginner Python technical interview questions.

Return only numbered questions.
"""

    response = question_agent.run(prompt)

    questions = []

    for line in response.content.split("\n"):

        line = line.strip()

        if line and line[0].isdigit():

            question = line.split(".", 1)[-1].strip()

            questions.append(question)

    st.session_state.questions = questions
    st.session_state.current_question = 0
    st.session_state.interview_started = True

# ---------------- SAFETY ----------------
if (
    st.session_state.interview_started
    and len(st.session_state.questions) == 0
):
    st.warning("No questions generated.")
    st.stop()

# ---------------- PROGRESS ----------------
if (
    st.session_state.interview_started
    and len(st.session_state.questions) > 0
):

    progress = (
        st.session_state.current_question
        / len(st.session_state.questions)
    )

    st.progress(progress)

# ---------------- QUESTION FLOW ----------------
if (
    st.session_state.interview_started
    and st.session_state.current_question
    < len(st.session_state.questions)
):

    current_q = st.session_state.questions[
        st.session_state.current_question
    ]

    st.subheader(
        f"Question {st.session_state.current_question + 1}/{len(st.session_state.questions)}"
    )

    st.write(current_q)

    answer = st.text_area(
        "Enter Your Answer",
        key=f"answer_{st.session_state.current_question}"
    )

    if st.button("Submit Answer"):

        if answer.strip() == "":

            st.warning("Please enter your answer.")

        else:

            evaluation_prompt = f"""
Question:
{current_q}

Candidate Answer:
{answer}

Evaluate:

1. Communication Skills (0-10)
2. Confidence (0-10)
3. Clarity (0-10)
4. Relevance (0-10)

Return exactly:

Communication Skills: X/10
Confidence: X/10
Clarity: X/10
Relevance: X/10

Overall Score: X/10

Strengths:
- Point 1
- Point 2

Areas for Improvement:
- Point 1
- Point 2

Recommended Answer:
Provide a better sample answer.
"""

            response = feedback_agent.run(
                evaluation_prompt
            )

            feedback_text = response.content

            match = re.search(
                r"Overall Score:\s*([0-9]+(?:\.[0-9]+)?)/10",
                feedback_text
            )

            if match:

                score = float(
                    match.group(1)
                )

                st.session_state.scores.append(
                    score
                )

            st.session_state.feedback = (
                feedback_text
            )

# ---------------- FEEDBACK ----------------
if st.session_state.feedback:

    st.subheader("Interview Feedback")

    st.write(
        st.session_state.feedback
    )

    if st.button("Next Question"):

        st.session_state.current_question += 1

        st.session_state.feedback = ""

        st.rerun()

# ---------------- COMPLETION ----------------
# ---------------- COMPLETION ----------------
if (
    st.session_state.interview_started
    and len(st.session_state.questions) > 0
    and st.session_state.current_question
    >= len(st.session_state.questions)
):

    st.success("🎉 Interview Completed Successfully!")
    st.balloons()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📄 View Report"):
            st.session_state.show_report = True
            st.session_state.show_badge = False

    with col2:
        if st.button("🏅 View Badge"):
            st.session_state.show_badge = True
            st.session_state.show_report = False

    if len(st.session_state.scores) > 0:

        avg_score = (
            sum(st.session_state.scores)
            / len(st.session_state.scores)
        )

    else:

        avg_score = 0

    # REPORT
    if st.session_state.show_report:

        st.subheader("📄 Final Report")

        st.write(
            f"Average Score: {avg_score:.1f}/10"
        )

        if avg_score >= 8:
            st.success("Excellent Performance")

        elif avg_score >= 6:
            st.info("Good Performance")

        else:
            st.warning("Needs Improvement")

        if st.button("➡ Next"):

            st.session_state.show_report = False
            st.session_state.show_badge = True
            st.rerun()

    # BADGE
    if st.session_state.show_badge:

        st.subheader("🏅 Achievement Badge")

        if avg_score >= 8:

            st.success(
                "🥇 GOLD BADGE - Excellent Performance"
            )

        elif avg_score >= 6:

            st.info(
                "🥈 SILVER BADGE - Good Performance"
            )

        else:

            st.warning(
                "🥉 BRONZE BADGE - Needs Improvement"
            )

        st.download_button(
            "⬇ Download Badge",
            data=f"Badge Awarded - Score {avg_score:.1f}/10",
            file_name="badge.txt"
        )