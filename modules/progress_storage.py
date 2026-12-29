# ==========================================
# AI CAREER ASSISTANT
# PROGRESS STORAGE
# PART 1: DATABASE SETUP
# ==========================================

import sqlite3
import json

from pathlib import Path


# ==========================================
# DATABASE PATH
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_DIR / "career_progress.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    connection = sqlite3.connect(
        DB_PATH,
        timeout=30,
    )

    connection.row_factory = sqlite3.Row

    connection.execute(
        "PRAGMA foreign_keys = ON"
    )

    return connection


# ==========================================
# SAFE JSON HELPERS
# ==========================================

def safe_json_load(value, default=None):

    if default is None:
        default = []

    if value is None:
        return default

    try:

        return json.loads(value)

    except (TypeError, ValueError):

        return default


def safe_json_dump(value):

    try:

        return json.dumps(
            value,
            ensure_ascii=False,
        )

    except (TypeError, ValueError):

        return json.dumps([])


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

def initialize_database():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        # NUMERICAL EVALUATIONS

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS evaluations (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                question TEXT NOT NULL,

                category TEXT,

                answer TEXT,

                score REAL NOT NULL,

                grade TEXT,

                missing_points TEXT,

                suggestions TEXT,

                source TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # SKILL MATCH HISTORY

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS skill_match (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                percentage REAL NOT NULL DEFAULT 0
            )
        """)

        # QUALITATIVE EVALUATIONS

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS qualitative_evaluations (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                question TEXT NOT NULL,

                category TEXT,

                answer TEXT,

                feedback TEXT,

                matched_keywords TEXT,

                missing_points TEXT,

                suggestions TEXT,

                better_answer TEXT,

                source TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                essential_points TEXT DEFAULT '[]',

                session_id TEXT
            )
        """)

        # MOCK INTERVIEW SESSIONS

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS mock_sessions (

                session_id TEXT PRIMARY KEY,

                started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                completed_at TIMESTAMP,

                total_questions INTEGER NOT NULL DEFAULT 0,

                category_counts TEXT DEFAULT '{}',

                status TEXT NOT NULL DEFAULT 'In Progress'
            )
        """)

        # SKIPPED MOCK QUESTIONS

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS mock_session_skips (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                session_id TEXT NOT NULL,

                question_number INTEGER NOT NULL,

                question TEXT NOT NULL,

                category TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                UNIQUE(session_id, question_number)
            )
        """)

        # INDEXES

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_qualitative_created_at
            ON qualitative_evaluations(created_at)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_numeric_created_at
            ON evaluations(created_at)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_qualitative_session_id
            ON qualitative_evaluations(session_id)
        """)

        connection.commit()

    finally:

        connection.close()
        # ==========================================
# PART 2: SAVE EVALUATIONS
# ==========================================


# ==========================================
# SAVE NUMERICAL EVALUATION
# ==========================================

def save_evaluation(evaluation):

    if not isinstance(evaluation, dict):
        return False

    question = evaluation.get(
        "Question",
        evaluation.get("question", ""),
    )

    if not str(question).strip():
        return False

    connection = get_connection()

    try:

        connection.execute(
            """
            INSERT INTO evaluations (
                question,
                category,
                answer,
                score,
                grade,
                missing_points,
                suggestions,
                source
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                question,
                evaluation.get(
                    "Category",
                    evaluation.get("category", "Unknown"),
                ),
                evaluation.get(
                    "Answer",
                    evaluation.get("answer", ""),
                ),
                float(
                    evaluation.get(
                        "Score",
                        evaluation.get("score", 0),
                    )
                ),
                evaluation.get(
                    "Grade",
                    evaluation.get("grade", ""),
                ),
                safe_json_dump(
                    evaluation.get(
                        "Missing Points",
                        evaluation.get("missing_points", []),
                    )
                ),
                safe_json_dump(
                    evaluation.get(
                        "Suggestions",
                        evaluation.get("suggestions", []),
                    )
                ),
                evaluation.get(
                    "Source",
                    evaluation.get("source", "Manual"),
                ),
            ),
        )

        connection.commit()

        return True

    except (sqlite3.Error, TypeError, ValueError):

        connection.rollback()

        return False

    finally:

        connection.close()


# ==========================================
# SAVE QUALITATIVE EVALUATION
# ==========================================

def save_qualitative_evaluation(
    evaluation,
    session_id=None,
):

    if not isinstance(evaluation, dict):
        return False

    question = evaluation.get(
        "Question",
        evaluation.get("question", ""),
    )

    answer = evaluation.get(
        "Answer",
        evaluation.get("answer", ""),
    )

    feedback = evaluation.get(
        "Feedback",
        evaluation.get("feedback", ""),
    )

    if not str(question).strip():
        return False

    if not str(answer).strip():
        return False

    if not str(feedback).strip():
        return False

    connection = get_connection()

    try:

        connection.execute(
            """
            INSERT INTO qualitative_evaluations (
                question,
                category,
                answer,
                feedback,
                matched_keywords,
                missing_points,
                suggestions,
                better_answer,
                source,
                essential_points,
                session_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                question,
                evaluation.get(
                    "Category",
                    evaluation.get("category", "Unknown"),
                ),
                answer,
                feedback,
                safe_json_dump(
                    evaluation.get(
                        "Matched Keywords",
                        evaluation.get("matched_keywords", []),
                    )
                ),
                safe_json_dump(
                    evaluation.get(
                        "Missing Points",
                        evaluation.get("missing_points", []),
                    )
                ),
                safe_json_dump(
                    evaluation.get(
                        "Suggestions",
                        evaluation.get("suggestions", []),
                    )
                ),
                evaluation.get(
                    "Better Answer",
                    evaluation.get("better_answer", ""),
                ),
                evaluation.get(
                    "Source",
                    evaluation.get("source", "Manual"),
                ),
                safe_json_dump(
                    evaluation.get(
                        "Essential Points",
                        evaluation.get("essential_points", []),
                    )
                ),
                session_id or evaluation.get("Session ID"),
            ),
        )

        connection.commit()

        return True

    except sqlite3.Error:

        connection.rollback()

        return False

    finally:

        connection.close()
        # ==========================================
# PART 3: SKILL MATCH AND MOCK SESSIONS
# ==========================================


# ==========================================
# SAVE SKILL MATCH
# ==========================================

def save_skill_match(percentage):

    connection = get_connection()

    try:

        connection.execute(
            """
            INSERT INTO skill_match (percentage)
            VALUES (?)
            """,
            (float(percentage),),
        )

        connection.commit()

        return True

    except (sqlite3.Error, TypeError, ValueError):

        connection.rollback()

        return False

    finally:

        connection.close()


# ==========================================
# CREATE MOCK INTERVIEW SESSION
# ==========================================

def create_mock_session(
    session_id,
    total_questions,
    category_counts=None,
):

    if not session_id:
        return False

    if category_counts is None:
        category_counts = {}

    connection = get_connection()

    try:

        connection.execute(
            """
            INSERT INTO mock_sessions (
                session_id,
                total_questions,
                category_counts,
                status
            )
            VALUES (?, ?, ?, 'In Progress')
            """,
            (
                session_id,
                int(total_questions),
                safe_json_dump(category_counts),
            ),
        )

        connection.commit()

        return True

    except sqlite3.Error:

        connection.rollback()

        return False

    finally:

        connection.close()


# ==========================================
# SAVE SKIPPED MOCK QUESTION
# ==========================================

def save_mock_session_skip(
    session_id,
    question_number,
    question,
    category="Unknown",
):

    if not session_id or not str(question).strip():
        return False

    connection = get_connection()

    try:

        connection.execute(
            """
            INSERT OR IGNORE INTO mock_session_skips (
                session_id,
                question_number,
                question,
                category
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                session_id,
                int(question_number),
                question,
                category,
            ),
        )

        connection.commit()

        return True

    except (sqlite3.Error, TypeError, ValueError):

        connection.rollback()

        return False

    finally:

        connection.close()


# ==========================================
# FINISH MOCK INTERVIEW SESSION
# ==========================================

def finish_mock_session(session_id):

    if not session_id:
        return False

    connection = get_connection()

    try:

        cursor = connection.execute(
            """
            UPDATE mock_sessions

            SET
                status = 'Completed',
                completed_at = CURRENT_TIMESTAMP

            WHERE session_id = ?
            """,
            (session_id,),
        )

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error:

        connection.rollback()

        return False

    finally:

        connection.close()
        # ==========================================
# PART 4: LOAD SAVED PROGRESS
# ==========================================


# ==========================================
# LOAD EVALUATION HISTORY
# ==========================================

def load_progress():

    connection = get_connection()

    try:

        numeric_rows = connection.execute(
            """
            SELECT *
            FROM evaluations
            ORDER BY created_at DESC
            """
        ).fetchall()

        qualitative_rows = connection.execute(
            """
            SELECT *
            FROM qualitative_evaluations
            ORDER BY created_at DESC
            """
        ).fetchall()

        skill_row = connection.execute(
            """
            SELECT percentage
            FROM skill_match
            ORDER BY id DESC
            LIMIT 1
            """
        ).fetchone()

        evaluation_history = []

        # NUMERICAL EVALUATIONS

        for row in numeric_rows:

            evaluation_history.append({
                "Question": row["question"],
                "Category": row["category"],
                "Answer": row["answer"],
                "Score": row["score"],
                "Grade": row["grade"],
                "Missing Points": safe_json_load(
                    row["missing_points"]
                ),
                "Suggestions": safe_json_load(
                    row["suggestions"]
                ),
                "Source": row["source"],
                "Created At": row["created_at"],
                "Evaluation Type": "Numerical",
            })

        # QUALITATIVE EVALUATIONS

        for row in qualitative_rows:

            evaluation_history.append({
                "Question": row["question"],
                "Category": row["category"],
                "Answer": row["answer"],
                "Feedback": row["feedback"],
                "Matched Keywords": safe_json_load(
                    row["matched_keywords"]
                ),
                "Missing Points": safe_json_load(
                    row["missing_points"]
                ),
                "Suggestions": safe_json_load(
                    row["suggestions"]
                ),
                "Better Answer": row["better_answer"],
                "Essential Points": safe_json_load(
                    row["essential_points"]
                ),
                "Source": row["source"],
                "Created At": row["created_at"],
                "Session ID": row["session_id"],
                "Evaluation Type": "Qualitative",
            })

        # SORT ALL EVALUATIONS BY DATE

        evaluation_history.sort(
            key=lambda item: item.get("Created At") or "",
            reverse=True,
        )

        # LOAD SKILL MATCH

        last_skill_match = (
            float(skill_row["percentage"])
            if skill_row
            else 0.0
        )

        # NUMERICAL ANSWER SCORES

        answer_scores = [
            item["Score"]
            for item in evaluation_history
            if item.get("Score") is not None
        ]

        # COMPLETED QUESTIONS

        completed_questions = [
            item["Question"]
            for item in evaluation_history
            if item.get("Question")
        ]

        return {
            "evaluation_history": evaluation_history,
            "answer_scores": answer_scores,
            "completed_questions": completed_questions,
            "last_skill_match": last_skill_match,
            "mock_sessions": load_mock_sessions(),
        }

    except sqlite3.Error:

        return {
            "evaluation_history": [],
            "answer_scores": [],
            "completed_questions": [],
            "last_skill_match": 0.0,
            "mock_sessions": [],
        }

    finally:

        connection.close()


# ==========================================
# LOAD MOCK INTERVIEW SESSIONS
# ==========================================

def load_mock_sessions():

    connection = get_connection()

    try:

        sessions = connection.execute(
            """
            SELECT *
            FROM mock_sessions
            ORDER BY started_at DESC
            """
        ).fetchall()

        all_sessions = []

        for session in sessions:

            session_id = session["session_id"]

            # LOAD COMPLETED ANSWERS

            evaluation_rows = connection.execute(
                """
                SELECT *
                FROM qualitative_evaluations

                WHERE session_id = ?

                ORDER BY created_at ASC
                """,
                (session_id,),
            ).fetchall()

            evaluations = []

            for row in evaluation_rows:

                evaluations.append({
                    "Question": row["question"],
                    "Category": row["category"],
                    "Answer": row["answer"],
                    "Feedback": row["feedback"],
                    "Matched Keywords": safe_json_load(
                        row["matched_keywords"]
                    ),
                    "Missing Points": safe_json_load(
                        row["missing_points"]
                    ),
                    "Suggestions": safe_json_load(
                        row["suggestions"]
                    ),
                    "Better Answer": row["better_answer"],
                    "Essential Points": safe_json_load(
                        row["essential_points"]
                    ),
                    "Source": row["source"],
                    "Created At": row["created_at"],
                })

            # LOAD SKIPPED QUESTIONS

            skipped_rows = connection.execute(
                """
                SELECT *
                FROM mock_session_skips

                WHERE session_id = ?

                ORDER BY question_number ASC
                """,
                (session_id,),
            ).fetchall()

            skipped_questions = [
                {
                    "Question Number": row["question_number"],
                    "Question": row["question"],
                    "Category": row["category"],
                    "Created At": row["created_at"],
                }
                for row in skipped_rows
            ]

            total_questions = session["total_questions"]

            answered = len(evaluations)

            skipped = len(skipped_questions)

            remaining = max(
                0,
                total_questions - answered - skipped,
            )

            all_sessions.append({
                "Session ID": session_id,
                "Started At": session["started_at"],
                "Completed At": session["completed_at"],
                "Total Questions": total_questions,
                "Category Counts": safe_json_load(
                    session["category_counts"],
                    {},
                ),
                "Status": session["status"],
                "Evaluations": evaluations,
                "Skipped Questions": skipped_questions,
                "Answered": answered,
                "Skipped": skipped,
                "Remaining": remaining,
            })

        return all_sessions

    except sqlite3.Error:

        return []

    finally:

        connection.close()