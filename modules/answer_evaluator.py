
import os
import json
import re
import time
import streamlit as st

from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. GEMINI CONFIGURATION
# ==========================================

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


# ==========================================
# 2. TEXT NORMALIZATION
# ==========================================

def normalize_text(text):

    text = str(text or "").lower()

    text = re.sub(
        r"[^a-z0-9+#.\s]",
        " ",
        text
    )

    return re.sub(
        r"\s+",
        " ",
        text
    ).strip()


# ==========================================
# 3. JSON EXTRACTION
# ==========================================

def extract_json(text):

    if isinstance(text, dict):
        return text

    text = str(text or "").strip()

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
# 4. LIST CLEANING
# ==========================================

def clean_list(value):

    if not isinstance(value, list):
        return []

    cleaned = []

    for item in value:

        item = str(item).strip()

        if item and item not in cleaned:
            cleaned.append(item)

    return cleaned


# ==========================================
# 5. GEMINI API CALL WITH RETRIES
# ==========================================

def call_gemini(prompt):

    if not GEMINI_API_KEY:

        raise ValueError(
            "Gemini API key not found. "
            "Please check your .env file."
        )

    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

    last_error = None

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:

                raise ValueError(
                    "Gemini returned an empty response."
                )

            return response.text

        except Exception as error:

            last_error = error

            error_message = str(error).lower()

            temporary_error = any(
                keyword in error_message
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
                    "Gemini is temporarily unavailable "
                    "after 3 attempts. Please try again later. "
                    f"Details: {last_error}"
                )


# ==========================================
# 6. EVALUATION PROMPT
# ==========================================

def create_evaluation_prompt(
    question,
    answer,
    category="Technical",
    resume_context=None
):

    resume_context = (
        str(resume_context or "Not provided")[:10000]
    )

    prompt = f"""
You are an experienced interviewer evaluating a fresher.

Evaluate the candidate's answer fairly and accurately.

INTERVIEW QUESTION:
{question}

QUESTION CATEGORY:
{category}

CANDIDATE ANSWER:
{answer}

RESUME CONTEXT:
{resume_context}

EVALUATION RULES:

1. Check whether the answer directly addresses the question.
2. Identify the concepts correctly explained.
3. Identify important concepts that are absent or incomplete.
4. Do not mark a correct explanation as missing.
5. Do not demand unnecessary advanced information.
6. Consider the question category and expected fresher-level knowledge.
7. Use simple and constructive language.
8. Do not provide numerical scores or grades.
9. Do not judge the candidate personally.
10. Provide a clear sample answer suitable for a fresher.

IMPORTANT DIFFERENCE:

MISSING POINTS:
- Include important information that the candidate did not explain.
- Also include important concepts that the candidate mentioned
  but explained incompletely.
- Describe exactly what is missing.
- Do not include optional details or minor improvements.
- If the answer is complete, return an empty list.

SUGGESTIONS:
- Explain how the candidate can improve the answer.
- Suggestions may include examples, clarity, or additional detail.
- A suggestion does not automatically mean a missing point.

ESSENTIAL POINTS:
- List the main concepts needed for a complete answer.
- These are reference points for evaluating the answer.
- Do not use this list to remove or rewrite missing points.

Return ONLY valid JSON in this exact structure:

{{
    "feedback": "Overall feedback about the answer",
    "matched_keywords": [
        "Correct concept 1",
        "Correct concept 2"
    ],
    "missing_points": [
        "Important missing or incomplete concept 1"
    ],
    "suggestions": [
        "Suggestion 1",
        "Suggestion 2"
    ],
    "better_answer": "A clear and improved sample answer",
    "essential_points": [
        "Essential point 1",
        "Essential point 2"
    ]
}}

FINAL INSTRUCTIONS:

- Be fair to beginner-level answers.
- Do not invent missing concepts.
- Do not copy suggestions into missing_points unless they
  represent genuinely incomplete or absent information.
- If an important concept is partially explained, identify
  the specific missing part.
- Return an empty array when there are no genuine omissions.
- Return valid JSON only.
- Do not include Markdown outside the JSON.
"""

    return prompt


# ==========================================
# 7. VALIDATE EVALUATION
# ==========================================

def validate_evaluation(data):

    if not isinstance(data, dict):
        return None

    required_fields = [
        "feedback",
        "matched_keywords",
        "missing_points",
        "suggestions",
        "better_answer",
        "essential_points"
    ]

    for field in required_fields:

        if field not in data:
            return None

    data["feedback"] = str(
        data["feedback"] or ""
    ).strip()

    data["better_answer"] = str(
        data["better_answer"] or ""
    ).strip()

    data["matched_keywords"] = clean_list(
        data["matched_keywords"]
    )

    data["missing_points"] = clean_list(
        data["missing_points"]
    )

    data["suggestions"] = clean_list(
        data["suggestions"]
    )

    data["essential_points"] = clean_list(
        data["essential_points"]
    )

    if not data["feedback"] or not data["better_answer"]:
        return None

    # IMPORTANT:
    # Do not remove missing points simply because their
    # wording differs from the essential points.

    return data


# ==========================================
# 8. MAIN ANSWER EVALUATION
# ==========================================

def evaluate_answer(
    question,
    answer,
    category="Technical",
    resume_context=None
):

    question = str(question or "").strip()
    answer = str(answer or "").strip()

    if not question:

        return {
            "error": "Please provide an interview question."
        }

    if not answer:

        return {
            "error": "Please provide your answer."
        }

    try:

        prompt = create_evaluation_prompt(
            question,
            answer,
            category,
            resume_context
        )

        response = call_gemini(prompt)

        data = extract_json(response)

        if data is None:

            return {
                "error": (
                    "Gemini returned an invalid response. "
                    "Please try again."
                )
            }

        data = validate_evaluation(data)

        if data is None:

            return {
                "error": (
                    "Gemini returned incomplete evaluation "
                    "details. Please try again."
                )
            }

        return {
            "feedback": data["feedback"],
            "matched_keywords": data["matched_keywords"],
            "missing_points": data["missing_points"],
            "suggestions": data["suggestions"],
            "better_answer": data["better_answer"],
            "essential_points": data["essential_points"]
        }

    except Exception as error:

        return {
            "error": "Gemini evaluation failed: " + str(error)
        }
