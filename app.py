
# ==========================================
# AI CAREER & INTERVIEW PREPARATION ASSISTANT
# COMPLETE CORRECTED APP.PY
# ==========================================

import uuid
import hashlib
import io
import time
from concurrent.futures import ThreadPoolExecutor

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from streamlit_autorefresh import st_autorefresh

from modules.resume_parser import extract_resume_text
from modules.skill_extractor import extract_skills

from modules.resume_details import (
    extract_personal_information,
    extract_education_details,
    extract_project_details,
    extract_certifications,
)

from modules.resume_analyzer import (
    extract_education,
    extract_projects,
    generate_resume_summary,
)

from modules.job_analyzer import (
    extract_job_skills,
    find_missing_skills,
    find_matching_skills,
    calculate_job_match,
    extract_job_keywords,
)

from modules.interview_generator import detect_candidate_domain
from modules.ai_interview_generator import generate_interview_questions
from modules.answer_evaluator import evaluate_answer

from modules.progress_storage import (
    initialize_database,
    load_progress,
    load_mock_sessions,
    save_qualitative_evaluation,
    save_skill_match,
    create_mock_session,
    save_mock_session_skip,
    finish_mock_session,
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Career & Interview Assistant",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="locked",
)


# ==========================================
# 2. APPLICATION THEME
# ==========================================


st.html("""
<style>

/* =====================================
   MAIN APPLICATION THEME
===================================== */

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #101720 !important;
    color: #E8EDF4 !important;
}

[data-testid="stHeader"] {
    background-color: transparent !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1, h2, h3, h4, h5, p, label {
    color: #E8EDF4;
}

[data-testid="stSidebar"] {
    background-color: #151F2B !important;
    border-right: 1px solid #2B3948;
}

[data-testid="stMetric"] {
    background-color: #1B2734;
    border: 1px solid #2B3948;
    padding: 18px;
    border-radius: 12px;
}

hr {
    border-color: #2B3948 !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #1B2734 !important;
    border: 1px solid #34485A !important;
    border-radius: 14px !important;
    padding: 12px !important;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #55C6D6 !important;
}

/* =====================================
   SIDEBAR
===================================== */

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #E8EDF4 !important;
}

.sidebar-brand {
    padding: 18px 12px 24px 12px;
    margin-bottom: 18px;
    border-bottom: 1px solid #2B3948;
}

.sidebar-brand h2 {
    color: #55C6D6 !important;
    font-size: 25px;
    margin: 0;
}

.sidebar-brand h3 {
    color: #E8EDF4 !important;
    font-size: 17px;
    margin: 5px 0 8px 0;
}

.sidebar-brand p {
    color: #A5B2C1 !important;
    font-size: 12px;
}

/* =====================================
   METRIC CARDS
===================================== */

.metric-card {
    background: #1B2734;
    border: 1px solid #34485A;
    border-radius: 14px;
    padding: 20px;
    min-height: 110px;
}

.metric-label {
    color: #A5B2C1;
    font-size: 13px;
    margin-bottom: 12px;
}

.metric-value {
    color: #E8EDF4;
    font-size: 27px;
    font-weight: 700;
}

/* =====================================
   WORKSPACE CARDS
===================================== */

.workspace-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
    margin-top: 18px;
}

.workspace-card {
    background: #1B2734;
    border: 1px solid #34485A;
    border-radius: 14px;
    padding: 20px;
    min-height: 145px;
}

.workspace-card:hover {
    border-color: #55C6D6;
    background: #202F3E;
}

.workspace-card h3 {
    color: #E8EDF4;
    font-size: 17px;
}

.workspace-card p {
    color: #A5B2C1;
    font-size: 13px;
}

@media (max-width: 900px) {
    .workspace-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 600px) {
    .workspace-grid {
        grid-template-columns: 1fr;
    }
}

/* =====================================
   TEXT INPUTS AND TEXT AREAS
===================================== */

.stTextInput input,
.stTextArea textarea,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    background-color: #243343 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: #FFFFFF !important;
    border-color: #668FCA !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #B8C5D3 !important;
    -webkit-text-fill-color: #B8C5D3 !important;
    opacity: 1 !important;
}

/* =====================================
   NUMBER INPUT BOXES
===================================== */

div[data-testid="stNumberInput"] {
    background: transparent !important;
}

div[data-testid="stNumberInput"] input {
    background-color: #243343 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #668FCA !important;
}

div[data-testid="stNumberInput"] [data-baseweb="input"] {
    background-color: #243343 !important;
}

div[data-testid="stNumberInput"] button {
    background-color: #426D9F !important;
    color: #FFFFFF !important;
    border: 1px solid #668FCA !important;
}

div[data-testid="stNumberInput"] button svg {
    fill: #FFFFFF !important;
}

/* =====================================
   SELECTBOX - DIFFICULTY
===================================== */

div[data-testid="stSelectbox"] {
    color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] {
    background-color: #243343 !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #243343 !important;
    border: 1px solid #668FCA !important;
    color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] svg {
    fill: #FFFFFF !important;
}

/* =====================================
   DROPDOWN POPUP AND OPTIONS
===================================== */

div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #243343 !important;
}

div[role="option"],
li[role="option"] {
    background-color: #243343 !important;
    color: #FFFFFF !important;
}

div[role="option"] *,
li[role="option"] * {
    color: #FFFFFF !important;
}

div[role="option"]:hover,
li[role="option"]:hover {
    background-color: #426D9F !important;
}

div[role="option"][aria-selected="true"],
li[role="option"][aria-selected="true"] {
    background-color: #426D9F !important;
    color: #FFFFFF !important;
}

/* =====================================
   GENERATED QUESTION CATEGORY EXPANDERS
===================================== */

div[data-testid="stExpander"] {
    background-color: #1B2734 !important;
    border: 1px solid #668FCA !important;
    border-radius: 10px !important;
}

div[data-testid="stExpander"] details {
    background-color: #1B2734 !important;
}

div[data-testid="stExpander"] summary {
    background-color: #243343 !important;
    color: #FFFFFF !important;
}

div[data-testid="stExpander"] summary * {
    color: #FFFFFF !important;
}

div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background-color: #1B2734 !important;
    color: #E8EDF4 !important;
}

div[data-testid="stExpander"] p,
div[data-testid="stExpander"] strong {
    color: #E8EDF4 !important;
}

/* =====================================
   BUTTONS
===================================== */

.stButton > button {
    background-color: #426D9F !important;
    color: #FFFFFF !important;
    border: 1px solid #668FCA !important;
    opacity: 1 !important;
    visibility: visible !important;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #527FAF !important;
    color: #FFFFFF !important;
    border-color: #8BB5E8 !important;
}

.stButton > button:disabled {
    color: #D0D8E2 !important;
    opacity: 0.65 !important;
}

/* =====================================
   RADIO BUTTONS AND CHECKBOXES
===================================== */

div[data-testid="stRadio"] label,
div[data-testid="stRadio"] label p,
div[data-testid="stCheckbox"] label,
div[data-testid="stCheckbox"] label p {
    color: #E8EDF4 !important;
}

/* =====================================
   WIDGET LABELS AND MARKDOWN
===================================== */

div[data-testid="stWidgetLabel"],
div[data-testid="stWidgetLabel"] p {
    color: #E8EDF4 !important;
}

.stMarkdown p,
.stMarkdown li {
    color: #E8EDF4;
}

/* =====================================
   FILE UPLOADER
===================================== */

[data-testid="stFileUploader"] {
    color: #E8EDF4 !important;
}

[data-testid="stFileUploader"] button {
    background-color: #668FCA !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
}

/* FIX DIFFICULTY DROPDOWN WHITE BACKGROUND */

div[data-testid="stSelectbox"] [data-baseweb="select"] {
    background-color: #243343 !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #243343 !important;
    border: 1px solid #668FCA !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] div {
    background-color: #243343 !important;
    color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}
/* Difficulty selected value background and text */

div[data-testid="stSelectbox"] [data-baseweb="select"] {
    background-color: #243343 !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #243343 !important;
    color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
/* =====================================
   GLOBAL STREAMLIT NOTIFICATION STYLING
===================================== */

/* Success, Info, Warning and Error messages */
[data-testid="stAlert"],
[data-testid="stNotification"],
div[data-baseweb="notification"] {
    background-color: #1B2734 !important;
    border: 1px solid #426D9F !important;
    border-radius: 10px !important;
    color: #E8EDF4 !important;
}

/* Notification text */
[data-testid="stAlert"] *,
[data-testid="stNotification"] *,
div[data-baseweb="notification"] * {
    color: #E8EDF4 !important;
    -webkit-text-fill-color: #E8EDF4 !important;
}

/* =====================================
   GENERATED ANSWER AND SUGGESTION BOXES
===================================== */

/* Bordered content containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #1B2734 !important;
    border: 1px solid #426D9F !important;
    border-radius: 12px !important;
    color: #E8EDF4 !important;
}

/* Text inside generated content containers */
[data-testid="stVerticalBlockBorderWrapper"] p,
[data-testid="stVerticalBlockBorderWrapper"] span,
[data-testid="stVerticalBlockBorderWrapper"] strong,
[data-testid="stVerticalBlockBorderWrapper"] li,
[data-testid="stVerticalBlockBorderWrapper"] div {
    color: #E8EDF4 !important;
}

/* Markdown content */
[data-testid="stMarkdownContainer"] {
    color: #E8EDF4 !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong {
    color: #E8EDF4 !important;
}

/* =====================================
   STREAMLIT CODE AND OUTPUT BLOCKS
===================================== */

[data-testid="stCode"],
[data-testid="stCodeBlock"] {
    background-color: #1B2734 !important;
    color: #E8EDF4 !important;
}

[data-testid="stCode"] *,
[data-testid="stCodeBlock"] * {
    color: #E8EDF4 !important;
}

/* =====================================
   STREAMLIT STATUS MESSAGES
===================================== */

[data-testid="stStatusWidget"] {
    background-color: #1B2734 !important;
    color: #E8EDF4 !important;
}

[data-testid="stStatusWidget"] * {
    color: #E8EDF4 !important;
}

</style>
""")


# ==========================================
# 3. SESSION STATE
# ==========================================

DEFAULT_VALUES = {
    "last_skill_match": 0.0,
    "last_saved_skill_match": None,

    "answer_scores": [],
    "completed_questions": [],
    "evaluation_history": [],

    "resume_data": None,
    "resume_fingerprint": None,
    "resume_error": None,

    "job_analysis_result": None,
    "job_description_text": "",
    "job_description_input": "",

    "ai_questions": None,
    "generation_time": None,
    "generated_question_counts": None,
    "generated_difficulty": None,
    "generated_total_questions": 0,

    "main_navigation": "Home",
    "top_navigation": "Home",

    "mock_active": False,
    "mock_completed": False,
    "completion_balloons_shown": False,
    "mock_index": 0,
    "mock_deadline": None,
    "mock_results": [],
    "mock_last_result": None,
    "mock_pending_evaluations": [],
    "mock_awaiting_next": False,
    "mock_session_id": None,

    "latest_manual_evaluation": None,
    "progress_loaded": False,
}

for key, value in DEFAULT_VALUES.items():

    if key not in st.session_state:

        st.session_state[key] = (
            value.copy()
            if isinstance(value, (list, dict))
            else value
        )


# ==========================================
# 4. DATABASE INITIALIZATION
# ==========================================

if not st.session_state.progress_loaded:

    initialize_database()

    saved_progress = load_progress()

    st.session_state.answer_scores = (
        saved_progress.get("answer_scores", [])
    )

    st.session_state.completed_questions = (
        saved_progress.get("completed_questions", [])
    )

    st.session_state.evaluation_history = (
        saved_progress.get("evaluation_history", [])
    )

    st.session_state.last_skill_match = (
        saved_progress.get("last_skill_match", 0.0)
    )

    st.session_state.progress_loaded = True


# ==========================================
# 5. RESUME PROCESSING
# ==========================================

def process_resume(uploaded_file):

    try:

        file_bytes = uploaded_file.getvalue()

        fingerprint = hashlib.sha256(
            file_bytes
        ).hexdigest()

        if fingerprint == st.session_state.resume_fingerprint:
            return

        resume_text = extract_resume_text(
            io.BytesIO(file_bytes)
        )

        if not resume_text or not resume_text.strip():

            raise ValueError(
                "Unable to extract text from this resume."
            )

        skills = extract_skills(resume_text)

        personal_info = extract_personal_information(
            resume_text
        )

        education_details = extract_education_details(
            resume_text
        )

        project_details = extract_project_details(
            resume_text
        )

        certifications = extract_certifications(
            resume_text
        )

        education = extract_education(resume_text)

        projects = extract_projects(resume_text)

        resume_summary = generate_resume_summary(
            resume_text,
            education,
            projects,
            skills
        )

        candidate_domains = detect_candidate_domain(
            resume_text,
            skills,
            education
        )

        st.session_state.resume_data = {
            "file_name": uploaded_file.name,
            "resume_text": resume_text,
            "skills": skills,
            "personal_info": personal_info,
            "education_details": education_details,
            "project_details": project_details,
            "certifications": certifications,
            "education": education,
            "projects": projects,
            "resume_summary": resume_summary,
            "candidate_domains": candidate_domains,
        }

        st.session_state.resume_fingerprint = fingerprint
        st.session_state.resume_error = None

    except Exception as error:

        st.session_state.resume_error = str(error)


def get_resume_context():

    resume_data = st.session_state.get("resume_data")

    if not resume_data:
        return ""

    return resume_data.get("resume_text", "")


# ==========================================
# 6. MOCK INTERVIEW HELPERS
# ==========================================

def get_mock_questions():

    questions_by_category = (
        st.session_state.get("ai_questions") or {}
    )

    all_questions = []

    for category in ("Technical", "Project Based", "HR"):

        category_questions = questions_by_category.get(
            category, []
        )

        if not isinstance(category_questions, list):
            continue

        for question in category_questions:

            if isinstance(question, str):

                question_text = question.strip()

            elif isinstance(question, dict):

                question_text = str(
                    question.get(
                        "question",
                        question.get("Question", "")
                    )
                ).strip()

            else:
                continue

            if question_text:

                all_questions.append({
                    "question": question_text,
                    "category": category,
                })

    return all_questions


@st.cache_resource
def get_mock_evaluator_pool():

    return ThreadPoolExecutor(max_workers=2)


def record_mock_result(record):

    if not isinstance(record, dict):
        return

    question_number = record.get("question_number")

    if question_number is None:
        return

    results = st.session_state.mock_results

    existing_index = next(
        (
            index
            for index, item in enumerate(results)
            if item.get("question_number") == question_number
        ),
        None,
    )

    if existing_index is not None:
        results[existing_index] = record
    else:
        results.append(record)

    results.sort(
        key=lambda item: item.get("question_number", 0)
    )

    st.session_state.mock_results = results

    if record.get("status") == "Completed":

        answer = str(record.get("answer", "")).strip()
        feedback = str(record.get("feedback", "")).strip()

        if answer and feedback:

            history_record = {
                "Question": record.get("question", ""),
                "Category": record.get("category", ""),
                "Answer": answer,
                "Feedback": feedback,
                "Matched Keywords": record.get("matched_keywords", []),
                "Missing Points": record.get("missing_points", []),
                "Suggestions": record.get("suggestions", []),
                "Better Answer": record.get("better_answer", ""),
                "Essential Points": record.get("essential_points", []),
                "Source": "Mock Interview",
                "Session ID": st.session_state.get("mock_session_id"),
            }

            duplicate = any(
                item.get("Session ID") == history_record["Session ID"]
                and item.get("Question") == history_record["Question"]
                for item in st.session_state.evaluation_history
            )

            if not duplicate:

                st.session_state.evaluation_history.append(
                    history_record
                )

                save_qualitative_evaluation(
                    history_record,
                    session_id=history_record["Session ID"],
                )

            question = record.get("question", "")

            if question not in st.session_state.completed_questions:

                st.session_state.completed_questions.append(
                    question
                )

    st.session_state.mock_last_result = record


def queue_mock_answer(answer):

    questions = get_mock_questions()
    current_index = st.session_state.mock_index

    if current_index >= len(questions):
        return False

    current_question = questions[current_index]

    question = current_question["question"]
    category = current_question["category"]

    answer = str(answer).strip()

    if not answer:
        return False

    record = {
        "question_number": current_index + 1,
        "question": question,
        "category": category,
        "answer": answer,
        "status": "Pending",
        "feedback": "",
        "matched_keywords": [],
        "missing_points": [],
        "suggestions": [],
        "better_answer": "",
        "essential_points": [],
    }

    record_mock_result(record)

    future = get_mock_evaluator_pool().submit(
        evaluate_answer,
        question,
        answer,
        category,
        get_resume_context(),
    )

    st.session_state.mock_pending_evaluations.append({
        "future": future,
        "record": record,
    })

    return True


def collect_mock_evaluations():

    completed_count = 0
    pending_items = []

    for item in st.session_state.mock_pending_evaluations:

        future = item["future"]
        record = item["record"]

        if not future.done():

            pending_items.append(item)
            continue

        try:

            evaluation = future.result()

            if not isinstance(evaluation, dict):
                raise ValueError("Invalid evaluation response.")

            record["status"] = "Completed"

            record["feedback"] = evaluation.get(
                "Feedback",
                evaluation.get("feedback", "")
            )

            record["matched_keywords"] = evaluation.get(
                "Matched Keywords",
                evaluation.get("matched_keywords", [])
            )

            record["missing_points"] = evaluation.get(
                "Missing Points",
                evaluation.get("missing_points", [])
            )

            record["suggestions"] = evaluation.get(
                "Suggestions",
                evaluation.get("suggestions", [])
            )

            record["better_answer"] = evaluation.get(
                "Better Answer",
                evaluation.get("better_answer", "")
            )

            record["essential_points"] = evaluation.get(
                "Essential Points",
                evaluation.get("essential_points", [])
            )

            record_mock_result(record)

        except Exception as error:

            record["status"] = "Error"
            record["feedback"] = str(error)

            record_mock_result(record)

        completed_count += 1

    st.session_state.mock_pending_evaluations = pending_items

    return completed_count


def display_mock_evaluation(record):

    st.markdown("### Evaluation Feedback")

    st.write("**Question:**", record.get("question", ""))
    st.write("**Your Answer:**", record.get("answer", ""))

    status = record.get("status", "Pending")

    if status == "Pending":

        st.info("Your answer is being evaluated. Please wait.")
        return

    if status == "Not Attempted":

        st.warning("You skipped this question.")
        return

    if status == "Error":

        st.error(record.get("feedback", "Evaluation failed."))
        return

    st.write("**Feedback:**", record.get("feedback", ""))

    for label, key in [
        ("Matched Keywords", "matched_keywords"),
        ("Missing Points", "missing_points"),
        ("Suggestions", "suggestions"),
        ("Essential Points", "essential_points"),
    ]:

        st.markdown(f"**{label}**")

        items = record.get(key, [])

        if isinstance(items, str):
            items = [items]

        if items:

            for item in items:
                st.write(f"• {item}")

        else:
            st.write("No items returned.")

    better_answer = record.get("better_answer", "")

    if better_answer:

        st.markdown("**Suggested Better Answer**")
        st.info(better_answer)


def start_mock_interview():

    questions = get_mock_questions()

    if not questions:

        st.warning("Generate interview questions first.")
        return

    session_id = str(uuid.uuid4())

    st.session_state.mock_session_id = session_id

    st.session_state.mock_active = True
    st.session_state.mock_completed = False
    st.session_state.completion_balloons_shown = False

    st.session_state.mock_index = 0
    st.session_state.mock_deadline = time.time() + 180

    st.session_state.mock_results = []
    st.session_state.mock_last_result = None
    st.session_state.mock_pending_evaluations = []
    st.session_state.mock_awaiting_next = False

    category_counts = {}

    for item in questions:

        category = item["category"]

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    create_mock_session(
        session_id=session_id,
        total_questions=len(questions),
        category_counts=category_counts,
    )


def advance_mock_question():

    if not st.session_state.mock_awaiting_next:
        return

    questions = get_mock_questions()
    current_index = st.session_state.mock_index

    current_result = next(
        (
            item for item in st.session_state.mock_results
            if item.get("question_number") == current_index + 1
        ),
        None,
    )

    if not current_result:
        return

    if current_result.get("status") == "Pending":
        return

    st.session_state.mock_awaiting_next = False

    if current_index + 1 >= len(questions):

        st.session_state.mock_active = False
        st.session_state.mock_deadline = None
        st.session_state.mock_completed = True

        finish_mock_session(
            st.session_state.mock_session_id
        )

    else:

        st.session_state.mock_index += 1
        st.session_state.mock_deadline = time.time() + 180


def submit_mock_text_answer():

    current_index = st.session_state.mock_index

    answer = st.session_state.get(
        f"mock_answer_{current_index}", ""
    )

    if not str(answer).strip():

        st.warning("Please enter your answer before submitting.")
        return False

    if queue_mock_answer(answer):

        st.session_state.mock_awaiting_next = True
        st.session_state.mock_deadline = None

        return True

    return False


# ==========================================
# 7. SIDEBAR NAVIGATION
# ==========================================

navigation_options = [
    "Home",
    "Resume Analyser",
    "Job Description Analyser",
    "Job Matcher",
    "Interview Preparation",
    "Answer Evaluation",
    "Progress Tracker",
]


def sync_navigation():

    st.session_state.main_navigation = (
        st.session_state.top_navigation
    )


with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <h2>AI CAREER</h2>
        <h3>Interview Assistant</h3>
        <p>Your career preparation workspace</p>
    </div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "Workspace",
        navigation_options,
        key="top_navigation",
        on_change=sync_navigation,
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown("### 📄 Your Resume")

    uploaded_resume = st.file_uploader(
        "Upload Resume (PDF or TXT)",
        type=["pdf", "txt"],
        key="central_resume_uploader",
    )

    if uploaded_resume is not None:

        previous_fingerprint = st.session_state.resume_fingerprint

        process_resume(uploaded_resume)

        if st.session_state.resume_error:

            st.error(st.session_state.resume_error)

        elif st.session_state.resume_fingerprint != previous_fingerprint:

            st.success("Resume processed successfully!")

    if st.session_state.resume_data:

        st.caption(
            f"Ready: {st.session_state.resume_data['file_name']}"
        )

    else:

        st.caption("No resume uploaded yet.")

    st.divider()

    st.caption("Built with Python and Streamlit")


st.session_state.main_navigation = menu


# ==========================================
# 8. COMMON PAGE VARIABLES
# ==========================================

menu = st.session_state.main_navigation

resume_data = st.session_state.get("resume_data")

resume_available = bool(resume_data)

resume_skills = (
    resume_data.get("skills", [])
    if resume_available
    else []
)

resume_text = (
    resume_data.get("resume_text", "")
    if resume_available
    else ""
)


# ==========================================
# 9. HOME PAGE
# ==========================================

if menu == "Home":

    st.html("""
    <div style="
        background: linear-gradient(120deg, #1B2B40, #244B70);
        padding: 22px 26px;
        border: 1px solid #35536F;
        border-radius: 16px;
        margin-bottom: 28px;
    ">
        <p style="
            color: #55C6D6;
            font-size: 13px;
            font-weight: 600;
            letter-spacing: 1px;
        ">
            AI CAREER WORKSPACE
        </p>

        <h1 style="color:#E8EDF4;font-size:27px;">
            Welcome to Your Career Assistant
        </h1>

        <p style="color:#B8C7D8;">
            Analyse your resume, prepare for interviews
            and monitor your career progress.
        </p>
    </div>
    """)

    st.markdown("### Workspace Overview")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Resume Status",
            "Ready" if resume_available else "Not Uploaded",
        )

    with col2:

        st.metric(
            "Resume Skills",
            len(resume_skills),
        )

    with col3:

        st.metric(
            "Generated Questions",
            st.session_state.generated_total_questions,
        )

    if resume_available:

        st.success(
            f"Resume ready: {resume_data['file_name']}"
        )

    else:
        st.markdown(
    """
    <div style="
        background-color: #1B2734;
        color: #E8EDF4;
        border: 1px solid #426D9F;
        border-radius: 10px;
        padding: 14px 18px;
        font-size: 15px;
        margin: 10px 0;
    ">
        Upload your resume using the sidebar uploader to get started.
    </div>
    """,
    unsafe_allow_html=True
)

        
    st.divider()

    st.markdown("### Explore Your Workspace")

    st.html("""
    <div class="workspace-grid">

        <div class="workspace-card">
            <div style="font-size:24px;">📄</div>
            <h3>Resume Analyser</h3>
            <p>Review resume details, skills, education and projects.</p>
        </div>

        <div class="workspace-card">
            <div style="font-size:24px;">🎯</div>
            <h3>Job Matcher</h3>
            <p>Compare your skills with job requirements.</p>
        </div>

        <div class="workspace-card">
            <div style="font-size:24px;">💼</div>
            <h3>Job Description Analyser</h3>
            <p>Extract important skills and job keywords.</p>
        </div>

        <div class="workspace-card">
            <div style="font-size:24px;">🎤</div>
            <h3>Interview Preparation</h3>
            <p>Generate questions and practise mock interviews.</p>
        </div>

        <div class="workspace-card">
            <div style="font-size:24px;">✍️</div>
            <h3>Answer Evaluation</h3>
            <p>Evaluate answers and identify areas to improve.</p>
        </div>

        <div class="workspace-card">
            <div style="font-size:24px;">📊</div>
            <h3>Progress Tracker</h3>
            <p>Monitor practice activity and saved evaluations.</p>
        </div>

    </div>
    """)


# ==========================================
# 10. RESUME ANALYSER
# ==========================================

elif menu == "Resume Analyser":

    st.title("📄 Resume Analyser")

    st.caption(
        "Review the information extracted from your uploaded resume."
    )

    if not resume_available:

        st.warning(
            "Please upload your resume using the sidebar uploader."
        )

    else:

        personal_info = resume_data.get("personal_info", {})
        education_details = resume_data.get("education_details", [])
        project_details = resume_data.get("project_details", [])
        certifications = resume_data.get("certifications", [])
        summary = resume_data.get("resume_summary", "")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Skills Identified",
                len(resume_skills),
            )

        with col2:

            education_count = (
                len(resume_data.get("education", []))
                if isinstance(resume_data.get("education"), list)
                else 0
            )

            st.metric(
                "Education Entries",
                education_count,
            )

        with col3:

            project_count = (
                len(project_details)
                if isinstance(project_details, list)
                else 0
            )

            st.metric(
                "Projects Identified",
                project_count,
            )

        st.divider()

        st.subheader("Personal Information")

        if isinstance(personal_info, dict) and personal_info:

            for key, value in personal_info.items():

                if value:

                    st.write(
                        f"**{key.replace('_', ' ').title()}:** {value}"
                    )

        else:

            st.info("Personal information was not identified.")

        st.divider()

        st.subheader("Education")

        if education_details:

            if isinstance(education_details, list):

                for item in education_details:
                    st.write(f"• {item}")

            else:

                st.write(education_details)

        else:

            st.info("No education details were identified.")

        st.divider()

        st.subheader("Skills")

        if resume_skills:

            st.write(
                ", ".join(str(skill) for skill in resume_skills)
            )

        else:

            st.info("No skills were identified.")

        st.divider()

        st.subheader("Projects")

        if project_details:

            if isinstance(project_details, list):

                for index, project in enumerate(
                    project_details, start=1
                ):

                    st.markdown(f"**Project {index}**")

                    if isinstance(project, dict):

                        for key, value in project.items():

                            if value:
                                st.write(f"**{key}:** {value}")

                    else:

                        st.write(project)

                    st.write("")

            else:

                st.write(project_details)

        else:

            st.info("No project details were identified.")

        st.divider()

        st.subheader("Resume Summary")

        if summary:
            st.write(summary)
        else:
            st.info("No resume summary was generated.")

        st.divider()

        st.subheader("Certifications")

        if certifications:

            if isinstance(certifications, list):

                for item in certifications:
                    st.write(f"• {item}")

            else:

                st.write(certifications)

        else:

            st.info("No certifications were identified.")

        with st.expander("View Extracted Resume Text"):

            st.text(resume_text)


# ==========================================
# 11. JOB DESCRIPTION ANALYSER
# ==========================================

elif menu == "Job Description Analyser":

    st.title("💼 Job Description Analyser")

    st.caption(
        "Extract required skills and important keywords "
        "from a job description."
    )

    job_description = st.text_area(
        "Paste Job Description",
        value=st.session_state.job_description_input,
        height=250,
        placeholder="Paste the complete job description here...",
        key="job_description_text_area",
    )

    if st.button(
        "🔍 Analyse Job Description",
        use_container_width=True,
    ):

        if not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            with st.spinner("Analysing job description..."):

                try:

                    job_skills = extract_job_skills(
                        job_description
                    )

                    job_keywords = extract_job_keywords(
                        job_description
                    )

                    st.session_state.job_analysis_result = {
                        "skills": job_skills,
                        "keywords": job_keywords,
                        "description": job_description,
                    }

                    st.session_state.job_description_input = (
                        job_description
                    )

                    st.success(
                        "Job description analysed successfully!"
                    )

                except Exception as error:

                    st.error(f"Analysis failed: {error}")

    result = st.session_state.get("job_analysis_result")

    if result:

        st.divider()

        st.subheader("Required Skills")

        skills = result.get("skills", [])

        if skills:

            st.write(", ".join(str(skill) for skill in skills))

        else:

            st.info("No specific skills were identified.")

        st.subheader("Important Keywords")

        keywords = result.get("keywords", [])

        if keywords:

            st.write(", ".join(str(item) for item in keywords))

        else:

            st.info("No important keywords were identified.")

        if st.button(
            "Continue to Job Matcher",
            use_container_width=True,
        ):

            st.session_state.top_navigation = "Job Matcher"
            st.session_state.main_navigation = "Job Matcher"

            st.rerun()


# ==========================================
# 12. JOB MATCHER
# ==========================================

elif menu == "Job Matcher":

    st.title("🎯 Job Matcher")

    st.caption(
        "Compare your resume skills with the selected job description."
    )

    if not resume_available:

        st.warning("Please upload your resume first.")

    elif not st.session_state.job_analysis_result:

        st.warning("Please analyse a job description first.")

        if st.button("Go to Job Description Analyser"):

            st.session_state.top_navigation = (
                "Job Description Analyser"
            )

            st.session_state.main_navigation = (
                "Job Description Analyser"
            )

            st.rerun()

    else:

        result = st.session_state.job_analysis_result

        job_skills = result.get("skills", [])
        job_keywords = result.get("keywords", [])

        matched_skills = find_matching_skills(
            resume_skills,
            job_skills,
        )

        missing_skills = find_missing_skills(
            resume_skills,
            job_skills,
        )

        match_percentage = calculate_job_match(
            resume_skills,
            job_skills,
        )

        try:

            match_percentage = float(match_percentage)

            if match_percentage <= 1:
                match_percentage *= 100

            match_percentage = max(
                0,
                min(100, match_percentage),
            )

        except (ValueError, TypeError):

            match_percentage = 0.0

        previous_match = st.session_state.get(
            "last_saved_skill_match"
        )

        st.session_state.last_skill_match = match_percentage

        # Save only when the result changes.
        if previous_match is None or abs(
            float(previous_match) - match_percentage
        ) > 0.001:

            save_skill_match(match_percentage)

            st.session_state.last_saved_skill_match = (
                match_percentage
            )

        st.divider()

        st.subheader("Job Match Result")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Overall Match",
                f"{match_percentage:.2f}%",
            )

        with col2:

            st.metric(
                "Matching Skills",
                len(matched_skills),
            )

        with col3:

            st.metric(
                "Missing Skills",
                len(missing_skills),
            )

        st.progress(int(match_percentage))

        st.divider()

        left_col, right_col = st.columns(2)

        with left_col:

            st.subheader("✅ Matching Skills")

            if matched_skills:

                for skill in matched_skills:
                    st.write(f"• {skill}")

            else:

                st.info("No matching skills found.")

        with right_col:

            st.subheader("📌 Skills to Improve")

            if missing_skills:

                for skill in missing_skills:
                    st.write(f"• {skill}")

            else:

                st.success(
                    "All identified job skills are matched."
                )

        st.divider()

        st.subheader("Job Description Keywords")

        if job_keywords:

            for keyword in job_keywords:
                st.write(f"• {keyword}")

        else:

            st.info("No keywords available.")

        st.divider()

        st.subheader("Recommendations")

        if missing_skills:

            st.write(
                "Focus on learning and practising these missing skills:"
            )

            for skill in missing_skills:
                st.write(f"• {skill}")

        else:

            st.success(
                "Your identified resume skills match all the required skills."
            )


# ==========================================
# 13. INTERVIEW PREPARATION
# ==========================================

elif menu == "Interview Preparation":

    st.title("🎤 Interview Preparation")

    st.caption(
        "Generate personalized interview questions "
        "and practise with a timed mock interview."
    )

    if not resume_available:

        st.warning(
            "Please upload your resume before generating interview questions."
        )

    else:

        st.subheader("Generate Interview Questions")

        col1, col2 = st.columns(2)

        with col1:

            technical_count = st.number_input(
                "Technical Questions",
                min_value=1,
                max_value=15,
                value=5,
                step=1,
                key="technical_question_count",
            )

            project_count = st.number_input(
                "Project-Based Questions",
                min_value=1,
                max_value=15,
                value=5,
                step=1,
                key="project_question_count",
            )

        with col2:

            hr_count = st.number_input(
                "HR Questions",
                min_value=1,
                max_value=15,
                value=5,
                step=1,
                key="hr_question_count",
            )

            difficulty = st.selectbox(
                "Difficulty",
                [
                    "Basic",
                    "Intermediate",
                    "Scenario Based",
                ],
                key="interview_difficulty",
            )

        if st.button(
            "✨ Generate Interview Questions",
            use_container_width=True,
        ):

            question_counts = {
                "Technical": int(technical_count),
                "Project Based": int(project_count),
                "HR": int(hr_count),
            }

            with st.spinner(
                "Generating personalized questions..."
            ):

                try:

                    generated_questions = generate_interview_questions(
                        resume_text=resume_text,
                        skills=resume_skills,
                        education=resume_data.get("education", []),
                        projects=resume_data.get("project_details", []),
                        candidate_domains=resume_data.get(
                            "candidate_domains", []
                        ),
                        question_counts=question_counts,
                        difficulty=difficulty,
                    )

                    if not isinstance(generated_questions, dict):

                        raise ValueError(
                            "The question generator returned an invalid response."
                        )

                    st.session_state.ai_questions = generated_questions

                    st.session_state.generated_question_counts = (
                        question_counts
                    )

                    st.session_state.generated_difficulty = difficulty

                    st.session_state.generation_time = (
                        time.strftime("%Y-%m-%d %H:%M:%S")
                    )

                    st.session_state.generated_total_questions = sum(
                        len(generated_questions.get(category, []))
                        for category in question_counts
                        if isinstance(
                            generated_questions.get(category, []),
                            list,
                        )
                    )

                    # Reset previous mock interview when new questions
                    # are generated.
                    st.session_state.mock_active = False
                    st.session_state.mock_completed = False
                    st.session_state.mock_results = []
                    st.session_state.mock_pending_evaluations = []
                    st.session_state.mock_awaiting_next = False
                    st.session_state.mock_deadline = None

                    st.success(
                        "Interview questions generated successfully!"
                    )

                except Exception as error:

                    st.error(
                        f"Question generation failed: {error}"
                    )

        generated_questions = st.session_state.get("ai_questions")

        if generated_questions:

            st.divider()

            st.subheader("Generated Questions")

            for category in ("Technical", "Project Based", "HR"):

                category_questions = generated_questions.get(
                    category, []
                )

                if not isinstance(category_questions, list):
                    continue

                with st.expander(
                    f"{category} ({len(category_questions)} Questions)",
                    expanded=True,
                ):

                    for index, item in enumerate(
                        category_questions, start=1
                    ):

                        if isinstance(item, dict):

                            question = item.get(
                                "question",
                                item.get("Question", ""),
                            )

                        else:

                            question = str(item)

                        st.write(f"**Q{index}.** {question}")

            st.divider()

            st.subheader("Mock Interview")

            st.write(
                "Answer each question using text. "
                "You will have 3 minutes per question."
            )

            st.info(
                f"Total Questions: "
                f"{len(get_mock_questions())}"
            )

            # ----------------------------------
            # COMPLETION MESSAGE
            # ----------------------------------

            if st.session_state.mock_completed:

                st.success(
                    "🎉 Your mock interview has been completed!"
                )

                if not st.session_state.completion_balloons_shown:

                    st.balloons()

                    st.session_state.completion_balloons_shown = True

                st.write(
                    f"Questions completed: "
                    f"{len(st.session_state.mock_results)}"
                )

                if st.button(
                    "Start New Mock Interview",
                    use_container_width=True,
                ):

                    start_mock_interview()
                    st.rerun()

            # ----------------------------------
            # START INTERVIEW
            # ----------------------------------

            elif not st.session_state.mock_active:

                if st.button(
                    "🚀 Start Mock Interview",
                    use_container_width=True,
                ):

                    start_mock_interview()
                    st.rerun()

            # ----------------------------------
            # ACTIVE MOCK INTERVIEW
            # ----------------------------------

            if st.session_state.mock_active:

                st.divider()

                st.subheader("🎤 Active Mock Interview")

                st_autorefresh(
                    interval=1000,
                    key="mock_interview_refresh",
                )

                completed_count = collect_mock_evaluations()

                if completed_count > 0:
                    st.rerun()

                all_questions = get_mock_questions()

                total_questions = len(all_questions)
                current_index = st.session_state.mock_index

                if current_index >= total_questions:

                    st.session_state.mock_active = False
                    st.session_state.mock_completed = True
                    st.session_state.mock_deadline = None

                    finish_mock_session(
                        st.session_state.mock_session_id
                    )

                    st.rerun()

                else:

                    current_question = all_questions[current_index]

                    question_text = current_question["question"]
                    category = current_question["category"]

                    current_result = next(
                        (
                            item
                            for item in st.session_state.mock_results
                            if item.get("question_number") == current_index + 1
                        ),
                        None,
                    )

                    st.progress(
                        (current_index + 1) / total_questions
                    )

                    st.write(
                        f"**Question {current_index + 1} "
                        f"of {total_questions}**"
                    )

                    st.caption(f"Category: {category}")

                    st.markdown("### " + question_text)

                    # TIMER
                    if not st.session_state.mock_awaiting_next:

                        if st.session_state.mock_deadline is None:

                            st.session_state.mock_deadline = (
                                time.time() + 180
                            )

                        remaining_seconds = max(
                            0,
                            int(
                                st.session_state.mock_deadline
                                - time.time()
                            ),
                        )

                        minutes, seconds = divmod(
                            remaining_seconds, 60
                        )

                        st.metric(
                            "⏱️ Time Remaining",
                            f"{minutes:02d}:{seconds:02d}",
                        )

                        # TIME EXPIRED
                        if remaining_seconds <= 0:

                            if not current_result:

                                timeout_record = {
                                    "question_number": current_index + 1,
                                    "question": question_text,
                                    "category": category,
                                    "answer": "",
                                    "status": "Not Attempted",
                                    "feedback": "Time expired.",
                                    "matched_keywords": [],
                                    "missing_points": [],
                                    "suggestions": [],
                                    "better_answer": "",
                                    "essential_points": [],
                                }

                                record_mock_result(timeout_record)

                                save_mock_session_skip(
                                    st.session_state.mock_session_id,
                                    current_index + 1,
                                    question_text,
                                    category,
                                )

                            st.session_state.mock_awaiting_next = True
                            st.session_state.mock_deadline = None

                            st.rerun()

                    # ANSWER INPUT
                    if not st.session_state.mock_awaiting_next:

                        st.text_area(
                            "Your Answer",
                            height=180,
                            placeholder="Type your interview answer here...",
                            key=f"mock_answer_{current_index}",
                        )

                        submit_col, skip_col = st.columns(2)

                        with submit_col:

                            if st.button(
                                "Submit Answer",
                                use_container_width=True,
                                key=f"submit_mock_{current_index}",
                            ):

                                if submit_mock_text_answer():
                                    st.rerun()

                        with skip_col:

                            if st.button(
                                "⏭️ Skip Question",
                                use_container_width=True,
                                key=f"skip_mock_{current_index}",
                            ):

                                skipped_record = {
                                    "question_number": current_index + 1,
                                    "question": question_text,
                                    "category": category,
                                    "answer": "",
                                    "status": "Not Attempted",
                                    "feedback": "Question skipped.",
                                    "matched_keywords": [],
                                    "missing_points": [],
                                    "suggestions": [],
                                    "better_answer": "",
                                    "essential_points": [],
                                }

                                record_mock_result(skipped_record)

                                save_mock_session_skip(
                                    st.session_state.mock_session_id,
                                    current_index + 1,
                                    question_text,
                                    category,
                                )

                                st.session_state.mock_awaiting_next = True
                                st.session_state.mock_deadline = None

                                st.rerun()

                    # FEEDBACK AND NEXT QUESTION
                    if st.session_state.mock_awaiting_next:

                        latest_result = next(
                            (
                                item
                                for item in st.session_state.mock_results
                                if item.get("question_number") == current_index + 1
                            ),
                            None,
                        )

                        if latest_result:

                            display_mock_evaluation(latest_result)

                        if (
                            latest_result
                            and latest_result.get("status") == "Pending"
                        ):

                            st.info(
                                "Please wait while your answer is evaluated."
                            )

                        else:

                            is_last_question = (
                                current_index + 1 >= total_questions
                            )

                            button_label = (
                                "🏁 Finish Interview"
                                if is_last_question
                                else "Next Question ➡️"
                            )

                            if st.button(
                                button_label,
                                use_container_width=True,
                                key=f"next_mock_{current_index}",
                            ):

                                advance_mock_question()
                                st.rerun()


# ==========================================
# 14. ANSWER EVALUATION
# ==========================================

elif menu == "Answer Evaluation":

    st.title("✍️ Interview Answer Evaluation")

    st.caption(
        "Enter an interview question and your answer "
        "to receive AI feedback."
    )

    if not resume_available:

        st.warning(
            "Please upload your resume before evaluating answers."
        )

    else:

        question = st.text_area(
            "Interview Question",
            height=100,
            placeholder="Enter your interview question...",
            key="manual_evaluation_question",
        )

        category = st.selectbox(
            "Question Category",
            ["Technical", "Project Based", "HR"],
            key="manual_evaluation_category",
        )

        answer = st.text_area(
            "Your Answer",
            height=200,
            placeholder="Type your answer here...",
            key="manual_evaluation_answer",
        )

        if st.button(
            "Evaluate My Answer",
            use_container_width=True,
        ):

            if not question.strip():

                st.warning("Please enter an interview question.")

            elif not answer.strip():

                st.warning("Please enter your answer.")

            else:

                with st.spinner("Evaluating your answer..."):

                    try:

                        evaluation = evaluate_answer(
                            question,
                            answer,
                            category,
                            get_resume_context(),
                        )

                        if not isinstance(evaluation, dict):

                            raise ValueError(
                                "Invalid evaluation response."
                            )

                        feedback = evaluation.get(
                            "Feedback",
                            evaluation.get("feedback", ""),
                        )

                        if not str(feedback).strip():

                            raise ValueError(
                                "The evaluator did not return feedback."
                            )

                        qualitative_record = {
                            "Question": question,
                            "Category": category,
                            "Answer": answer,
                            "Feedback": feedback,
                            "Matched Keywords": evaluation.get(
                                "Matched Keywords",
                                evaluation.get("matched_keywords", []),
                            ),
                            "Missing Points": evaluation.get(
                                "Missing Points",
                                evaluation.get("missing_points", []),
                            ),
                            "Suggestions": evaluation.get(
                                "Suggestions",
                                evaluation.get("suggestions", []),
                            ),
                            "Better Answer": evaluation.get(
                                "Better Answer",
                                evaluation.get("better_answer", ""),
                            ),
                            "Essential Points": evaluation.get(
                                "Essential Points",
                                evaluation.get("essential_points", []),
                            ),
                            "Source": "Manual Evaluation",
                        }

                        saved = save_qualitative_evaluation(
                            qualitative_record
                        )

                        st.session_state.latest_manual_evaluation = (
                            qualitative_record
                        )

                        if saved:

                            st.session_state.evaluation_history.append(
                                qualitative_record
                            )

                            st.success(
                                "Evaluation completed and saved successfully!"
                            )

                        else:

                            st.warning(
                                "Evaluation completed, but it could not be saved to the database."
                            )

                    except Exception as error:

                        st.error(f"Evaluation failed: {error}")

        latest_evaluation = st.session_state.get(
            "latest_manual_evaluation"
        )

        if latest_evaluation:

            st.divider()

            st.subheader("Evaluation Results")

            st.write(
                "**Question:**",
                latest_evaluation.get("Question", ""),
            )

            st.write(
                "**Your Answer:**",
                latest_evaluation.get("Answer", ""),
            )

            st.markdown("### Feedback")

            st.write(latest_evaluation.get("Feedback", ""))

            for label, key in [
                ("Matched Keywords", "Matched Keywords"),
                ("Missing Points", "Missing Points"),
                ("Suggestions", "Suggestions"),
                ("Essential Points", "Essential Points"),
            ]:

                st.markdown(f"### {label}")

                items = latest_evaluation.get(key, [])

                if isinstance(items, str):
                    items = [items]

                if items:

                    for item in items:
                        st.write(f"• {item}")

                else:

                    st.info(f"No {label.lower()} returned.")

            better_answer = latest_evaluation.get(
                "Better Answer", ""
            )

            if better_answer:

                st.markdown("### Suggested Better Answer")
                st.info(better_answer)


# ==========================================
# 15. PROGRESS TRACKER
# ==========================================

elif menu == "Progress Tracker":

    st.title("📊 Career Progress Dashboard")

    st.caption(
        "Monitor your interview preparation, practice activity "
        "and career readiness."
    )

    saved_progress = load_progress()

    evaluation_history = saved_progress.get(
        "evaluation_history", []
    )

    mock_sessions = saved_progress.get(
        "mock_sessions", []
    )

    skill_match = saved_progress.get(
        "last_skill_match", 0.0
    )

    try:
        skill_match = float(skill_match or 0)
    except (ValueError, TypeError):
        skill_match = 0.0

    total_evaluations = len(evaluation_history)

    unique_questions = len({
        item.get("Question", "")
        for item in evaluation_history
        if item.get("Question")
    })

    total_sessions = len(mock_sessions)

    total_answers = sum(
        session.get("Answered", 0) or 0
        for session in mock_sessions
    )

    total_skipped = sum(
        session.get("Skipped", 0) or 0
        for session in mock_sessions
    )

    # KPI CARDS

    st.markdown("""
    <style>

    .dashboard-card {
        background: #1B2734;
        border: 1px solid #34485A;
        border-radius: 14px;
        padding: 20px;
        min-height: 110px;
    }

    .dashboard-label {
        color: #A5B2C1;
        font-size: 12px;
        font-weight: 600;
    }

    .dashboard-value {
        color: #E8EDF4;
        font-size: 27px;
        font-weight: 700;
        margin-top: 12px;
    }
    /* =====================================
   INFO, SUCCESS, WARNING AND ERROR BOXES
===================================== */

[data-testid="stAlert"] {
    background-color: #1B2734 !important;
    border: 1px solid #426D9F !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #E8EDF4 !important;
}

/* =====================================
   SIDEBAR EXPAND / COLLAPSE CONTROL
===================================== */

[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"] {
    visibility: visible !important;
    display: flex !important;
    opacity: 1 !important;
}

[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapsedControl"] button {
    color: #E8EDF4 !important;
    background-color: #1B2734 !important;
}

[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarCollapsedControl"] svg {
    fill: #E8EDF4 !important;
    color: #E8EDF4 !important;
}

    </style>
    """, unsafe_allow_html=True)

    metrics = [
        ("TOTAL EVALUATIONS", total_evaluations),
        ("UNIQUE QUESTIONS", unique_questions),
        ("MOCK SESSIONS", total_sessions),
        ("JOB SKILL MATCH", f"{skill_match:.1f}%"),
    ]

    columns = st.columns(4)

    for column, (label, value) in zip(columns, metrics):

        with column:

            st.markdown(
                f"""
                <div class="dashboard-card">
                    <div class="dashboard-label">{label}</div>
                    <div class="dashboard-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()

    st.subheader("Mock Interview Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Mock Sessions", total_sessions)

    with col2:
        st.metric("Answers Submitted", total_answers)

    with col3:
        st.metric("Questions Skipped", total_skipped)

    # --------------------------------------
    # CHART DATA
    # --------------------------------------

    category_counts = {}

    practice_type_counts = {}

    for item in evaluation_history:

        category = item.get("Category", "Unknown")

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

        practice_type = item.get("Source", "Unknown")

        practice_type_counts[practice_type] = (
            practice_type_counts.get(practice_type, 0) + 1
        )

    activity_data = []

    for session in mock_sessions:

        started_at = session.get("Started At")

        if started_at:

            activity_data.append({
                "Date": str(started_at)[:10],
                "Answered": session.get("Answered", 0) or 0,
                "Skipped": session.get("Skipped", 0) or 0,
            })

    activity_df = pd.DataFrame(activity_data)

    if not activity_df.empty:

        activity_df = (
            activity_df.groupby("Date", as_index=False)
            [["Answered", "Skipped"]]
            .sum()
        )

    score_data = []

    for item in evaluation_history:

        score = item.get("Score")

        if score is not None:

            try:
                score_data.append(float(score))
            except (ValueError, TypeError):
                pass

    score_data = score_data[-10:]

    # --------------------------------------
    # IMPROVEMENT AREAS
    # --------------------------------------

    missing_counts = {}

    for item in evaluation_history:

        missing_points = item.get("Missing Points", [])

        if isinstance(missing_points, str):
            missing_points = [missing_points]

        if isinstance(missing_points, list):

            for point in missing_points:

                point = str(point).strip()

                if point:

                    missing_counts[point] = (
                        missing_counts.get(point, 0) + 1
                    )

    top_improvements = sorted(
        missing_counts.items(),
        key=lambda item: item[1],
        reverse=True,
    )[:5]

    if top_improvements:

        st.subheader("📌 Areas to Improve")

        for point, count in top_improvements:

            st.write(f"• **{point}** — appeared {count} time(s)")

    st.divider()

    st.subheader("📈 Performance Analytics")

    # CHART ROW 1

    chart_row1 = st.columns(2, gap="large")

    with chart_row1[0]:

        st.markdown("**Practice by Category**")

        if category_counts:

            fig, ax = plt.subplots(figsize=(7, 4))

            fig.patch.set_facecolor("#101720")
            ax.set_facecolor("#1B2734")

            sns.barplot(
                x=list(category_counts.values()),
                y=list(category_counts.keys()),
                color="#668FCA",
                ax=ax,
            )

            ax.set_xlabel("Evaluations", color="white")
            ax.set_ylabel("")

            ax.tick_params(
                axis="both",
                colors="white",
                labelsize=9,
            )

            ax.grid(axis="x", linestyle="--", alpha=0.2)
            ax.set_axisbelow(True)

            fig.tight_layout()

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        else:

            st.info("No category data available yet.")

    with chart_row1[1]:

        st.markdown("**Practice Type Breakdown**")

        if practice_type_counts:

            fig, ax = plt.subplots(figsize=(7, 4))

            fig.patch.set_facecolor("#101720")
            ax.set_facecolor("#1B2734")

            wedges, texts, autotexts = ax.pie(
                list(practice_type_counts.values()),
                labels=list(practice_type_counts.keys()),
                autopct="%1.1f%%",
                startangle=90,
                pctdistance=0.75,
                wedgeprops={
                    "width": 0.45,
                    "edgecolor": "#1B2734",
                },
                textprops={
                    "color": "white",
                    "fontsize": 9,
                },
            )

            for text in autotexts:
                text.set_fontweight("bold")

            ax.axis("equal")

            fig.tight_layout()

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        else:

            st.info("No practice type data available yet.")

    # CHART ROW 2

    chart_row2 = st.columns(2, gap="large")

    with chart_row2[0]:

        st.markdown("**Practice Activity Over Time**")

        if not activity_df.empty:

            fig, ax = plt.subplots(figsize=(7, 4))

            fig.patch.set_facecolor("#101720")
            ax.set_facecolor("#1B2734")

            sns.lineplot(
                data=activity_df,
                x="Date",
                y="Answered",
                marker="o",
                label="Answered",
                ax=ax,
            )

            sns.lineplot(
                data=activity_df,
                x="Date",
                y="Skipped",
                marker="o",
                label="Skipped",
                ax=ax,
            )

            ax.set_xlabel("Practice Date", color="white")
            ax.set_ylabel("Number of Questions", color="white")

            ax.tick_params(
                axis="both",
                colors="white",
                labelsize=8,
            )

            ax.tick_params(axis="x", rotation=30)

            ax.grid(axis="y", linestyle="--", alpha=0.25)
            ax.set_axisbelow(True)

            fig.tight_layout()

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        else:

            st.info("No activity data available yet.")

    with chart_row2[1]:

        st.markdown("**Evaluation Score Trend**")

        if score_data:

            fig, ax = plt.subplots(figsize=(7, 4))

            fig.patch.set_facecolor("#101720")
            ax.set_facecolor("#1B2734")

            sns.lineplot(
                x=range(1, len(score_data) + 1),
                y=score_data,
                marker="o",
                markersize=8,
                linewidth=2,
                color="#668FCA",
                ax=ax,
            )

            ax.set_xlabel("Evaluation Number", color="white")
            ax.set_ylabel("Score", color="white")
            ax.set_ylim(0, 100)

            ax.tick_params(
                axis="both",
                colors="white",
                labelsize=9,
            )

            ax.grid(axis="y", linestyle="--", alpha=0.25)
            ax.set_axisbelow(True)

            fig.tight_layout()

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        else:

            st.info(
                "No historical numeric scores available yet."
            )


# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        color:#9CA3AF;
    ">
        <h4>🎯 AI Career & Interview Preparation Assistant</h4>
        <p>
            Resume Analysis |
            Job Matching |
            Interview Preparation |
            Answer Evaluation |
            Progress Tracking
        </p>
        <p>Built with Python and Streamlit</p>
    </div>
    """,
    unsafe_allow_html=True,
)
