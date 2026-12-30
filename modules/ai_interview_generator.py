
import os
import json
import re
import time
import streamlit as st

from dotenv import load_dotenv
from google import genai


load_dotenv()

try:
    GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    GEMINI_API_KEY = ""

if not GEMINI_API_KEY:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"

MAX_RETRIES = 3
RETRY_DELAY = 3

DEFAULT_QUESTION_COUNTS = {
    "Technical": 10,
    "Project Based": 5,
    "HR": 5
}

VALID_DIFFICULTIES = [
    "Basic",
    "Intermediate",
    "Scenario-Based"
]


# ==========================================
# 1. NORMALIZE QUESTIONS
# ==========================================

def normalize_question(question):

    question = str(question or "").lower().strip()

    question = re.sub(
        r"[^a-z0-9\s]",
        "",
        question
    )

    return re.sub(r"\s+", " ", question)


# ==========================================
# 2. EXTRACT JSON
# ==========================================

def extract_json(text):

    if isinstance(text, dict):
        return text

    text = str(text or "").strip()

    try:
        return json.loads(text)

    except (ValueError, TypeError):
        pass

    text = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        text,
        flags=re.IGNORECASE
    ).strip()

    try:
        return json.loads(text)

    except (ValueError, TypeError):
        pass

    match = re.search(
        r"\{.*\}",
        text,
        re.DOTALL
    )

    if match:

        try:
            return json.loads(match.group())

        except (ValueError, TypeError):
            pass

    return None


# ==========================================
# 3. CALL GEMINI API
# ==========================================

def call_gemini(prompt):

    if not GEMINI_API_KEY:

        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

    last_error = None

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={
                    "temperature": 0.3,
                    "response_mime_type": "application/json"
                }
            )

            if not response.text:

                raise ValueError(
                    "Gemini returned an empty response."
                )

            return response.text

        except Exception as error:

            last_error = error

            message = str(error).lower()

            temporary_error = any(
                keyword in message
                for keyword in [
                    "503",
                    "unavailable",
                    "429",
                    "resource_exhausted",
                    "500",
                    "internal",
                    "timeout",
                    "deadline exceeded"
                ]
            )

            if not temporary_error:
                raise

            if attempt < MAX_RETRIES:

                time.sleep(RETRY_DELAY)

            else:

                raise RuntimeError(
                    "Gemini is temporarily unavailable. "
                    f"Details: {last_error}"
                )


# ==========================================
# 4. CREATE QUESTION PROMPT
# ==========================================

def create_question_prompt(
    resume_text,
    skills,
    education,
    projects,
    job_description,
    candidate_domains,
    question_counts,
    difficulty
):

    category_instructions = []

    for category, count in question_counts.items():

        if count == 0:
            continue

        category_instructions.append(
            f"{category}: exactly {count} questions"
        )

    distribution = "\n".join(
        category_instructions
    )

    return f"""
You are an experienced interviewer preparing
interview questions for a fresher candidate.

CANDIDATE RESUME:
{(resume_text or "Not provided")[:5000]}

DOMAINS:
{candidate_domains}

EDUCATION:
{education}

SKILLS:
{skills}

PROJECTS:
{projects}

JOB DESCRIPTION:
{job_description or "Not provided"}

QUESTION DISTRIBUTION:
{distribution}

DIFFICULTY LEVEL:
{difficulty}

DIFFICULTY GUIDELINES:

Basic:
Ask fundamental questions about definitions,
basic concepts and introductory knowledge.

Intermediate:
Ask practical questions, comparisons,
applications and problem-solving concepts.

Scenario-Based:
Ask realistic situations requiring the candidate
to apply their knowledge and explain decisions.

CATEGORY GUIDELINES:

TECHNICAL:
- Focus on skills in the resume.
- Include relevant definitions and practical concepts.
- Ask about Python, SQL, Excel, Power BI, Pandas,
  NumPy and Data Analytics when relevant.
- Avoid unrelated technologies.

PROJECT BASED:
- Use only projects in the resume.
- Ask about objectives, tools, workflow,
  implementation, challenges and results.
- Never invent project features.

HR:
- Suitable for freshers.
- Include introduction, strengths, weaknesses,
  career goals, motivation, teamwork and communication.
- Do not assume professional work experience.

GENERAL RULES:

1. Generate exactly the requested number of questions
   in each category.
2. Do not generate questions for categories with count zero.
3. Avoid duplicate and repetitive questions.
4. Use simple English.
5. Personalize questions using the resume.
6. Do not generate answers or explanations.
7. Return valid JSON only.

EXPECTED JSON STRUCTURE:

{{
    "Technical": [],
    "Project Based": [],
    "HR": []
}}

Include only categories with a requested count greater than zero.
"""


# ==========================================
# 5. VALIDATE GENERATED QUESTIONS
# ==========================================

def validate_questions(
    questions,
    question_counts
):

    if not isinstance(questions, dict):
        return None

    cleaned_questions = {}

    seen_questions = set()

    for category, required_count in question_counts.items():

        if required_count == 0:
            continue

        cleaned_questions[category] = []

        items = questions.get(
            category,
            []
        )

        if not isinstance(items, list):
            return None

        for question in items:

            if not isinstance(question, str):
                continue

            question = question.strip()

            normalized = normalize_question(
                question
            )

            if not normalized:
                continue

            if normalized in seen_questions:
                continue

            seen_questions.add(normalized)

            cleaned_questions[category].append(
                question
            )

            if len(cleaned_questions[category]) == required_count:
                break

        if len(cleaned_questions[category]) != required_count:
            return None

    return cleaned_questions


# ==========================================
# 6. GENERATE INTERVIEW QUESTIONS
# ==========================================

def generate_interview_questions(
    resume_text,
    skills=None,
    education=None,
    projects=None,
    project_details=None,
    job_description=None,
    number_of_questions=20,
    candidate_domains=None,
    question_counts=None,
    difficulty="Intermediate"
):

    skills = skills or []

    education = education or []

    # Support both project_details and projects
    if projects is None:

        projects = project_details or []

    candidate_domains = candidate_domains or []

    if difficulty not in VALID_DIFFICULTIES:

        raise ValueError(
            "Choose Basic, Intermediate or Scenario-Based difficulty."
        )

    counts = dict(
        DEFAULT_QUESTION_COUNTS
    )

    if question_counts is not None:

        if not isinstance(question_counts, dict):

            raise ValueError(
                "Question counts must be a dictionary."
            )

        for category, count in question_counts.items():

            if category not in counts:

                raise ValueError(
                    f"Invalid category: {category}"
                )

            if isinstance(count, bool) or not isinstance(count, int):

                raise ValueError(
                    f"Question count for {category} must be an integer."
                )

            if count < 0 or count > 20:

                raise ValueError(
                    f"Question count for {category} must be between 0 and 20."
                )

            counts[category] = count

    total_questions = sum(
        counts.values()
    )

    if total_questions == 0:

        raise ValueError(
            "Select at least one interview question."
        )

    try:

        prompt = create_question_prompt(
            resume_text=resume_text,
            skills=skills,
            education=education,
            projects=projects,
            job_description=job_description,
            candidate_domains=candidate_domains,
            question_counts=counts,
            difficulty=difficulty
        )

        response = call_gemini(
            prompt
        )

        questions = extract_json(
            response
        )

        if questions is None:

            raise RuntimeError(
                "Gemini returned invalid JSON."
            )

        cleaned_questions = validate_questions(
            questions,
            counts
        )

        if cleaned_questions is None:

            raise RuntimeError(
                "Gemini did not generate the required "
                "number of unique questions. Please try again."
            )

        return cleaned_questions

    except Exception as error:

        raise RuntimeError(
            f"Gemini question generation failed: {error}"
        ) from error
