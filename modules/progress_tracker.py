
# ==========================================
# AI CAREER ASSISTANT
# INTERVIEW PROGRESS TRACKER
# ==========================================


# ==========================================
# 1. SAFE PERCENTAGE CONVERSION
# ==========================================

def safe_percentage(value):

    try:
        value = float(value)

        if not (value == value):  # Check for NaN
            return 0.0

        return max(0.0, min(100.0, value))

    except (TypeError, ValueError):
        return 0.0


# ==========================================
# 2. CALCULATE INTERVIEW READINESS SCORE
# ==========================================

def calculate_readiness_score(
    skill_match_percentage=0,
    average_answer_score=0,
    practice_completion=0
):

    skill_match_percentage = safe_percentage(
        skill_match_percentage
    )

    average_answer_score = safe_percentage(
        average_answer_score
    )

    practice_completion = safe_percentage(
        practice_completion
    )

    # Performance-Based Scoring
    # Answer Performance = 70%
    # Skill Match = 30%
    # Practice Completion is displayed separately.

    readiness_score = (
        average_answer_score * 0.70
        + skill_match_percentage * 0.30
    )

    return round(readiness_score, 2)


# ==========================================
# 3. DETERMINE READINESS LEVEL
# ==========================================

def get_readiness_level(score):

    score = safe_percentage(score)

    if score >= 85:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 50:
        return "Average"

    else:
        return "Needs Improvement"


# ==========================================
# 4. GENERATE PROGRESS SUMMARY
# ==========================================

def generate_progress_summary(
    skill_match_percentage=0,
    average_answer_score=0,
    practice_completion=0
):

    skill_match_percentage = safe_percentage(
        skill_match_percentage
    )

    average_answer_score = safe_percentage(
        average_answer_score
    )

    practice_completion = safe_percentage(
        practice_completion
    )

    readiness_score = calculate_readiness_score(
        skill_match_percentage,
        average_answer_score,
        practice_completion
    )

    readiness_level = get_readiness_level(
        readiness_score
    )

    summary = {

        "Readiness Score": readiness_score,

        "Readiness Level": readiness_level,

        "Skill Match": round(
            skill_match_percentage, 2
        ),

        "Average Answer Score": round(
            average_answer_score, 2
        ),

        "Practice Completion": round(
            practice_completion, 2
        )

    }

    return summary


# ==========================================
# 5. GENERATE IMPROVEMENT SUGGESTIONS
# ==========================================

def generate_improvement_suggestions(
    skill_match_percentage=0,
    average_answer_score=0,
    practice_completion=0
):

    skill_match_percentage = safe_percentage(
        skill_match_percentage
    )

    average_answer_score = safe_percentage(
        average_answer_score
    )

    practice_completion = safe_percentage(
        practice_completion
    )

    suggestions = []

    if average_answer_score < 70:

        suggestions.append(
            "Practise answering interview questions and improve your explanations."
        )

    if skill_match_percentage < 70:

        suggestions.append(
            "Improve your job-related skills and focus on missing skills."
        )

    if practice_completion < 70:

        suggestions.append(
            "Complete more technical, project-based and HR interview questions."
        )

    if not suggestions:

        suggestions.append(
            "Your preparation is progressing well. Continue practising to maintain your performance."
        )

    return suggestions


# ==========================================
# 6. GENERATE COMPLETE PROGRESS REPORT
# ==========================================

def generate_progress_report(
    skill_match_percentage=0,
    average_answer_score=0,
    practice_completion=0
):

    progress = generate_progress_summary(
        skill_match_percentage,
        average_answer_score,
        practice_completion
    )

    suggestions = generate_improvement_suggestions(
        skill_match_percentage,
        average_answer_score,
        practice_completion
    )

    report = {

        "Progress": progress,

        "Improvement Suggestions": suggestions

    }

    return report
