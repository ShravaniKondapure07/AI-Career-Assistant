
import re


# ==========================================
# 1. EDUCATION DETECTION
# ==========================================

def extract_education(resume_text):

    if not resume_text:
        return []

    education_patterns = [

        (r"\bB\.?\s*Tech\b|\bBachelor of Technology\b",
         "Bachelor of Technology (B.Tech)"),

        (r"\bM\.?\s*Tech\b|\bMaster of Technology\b",
         "Master of Technology (M.Tech)"),

        (r"\bB\.?\s*E\.?\b|\bBachelor of Engineering\b",
         "Bachelor of Engineering (B.E.)"),

        (r"\bM\.?\s*E\.?\b|\bMaster of Engineering\b",
         "Master of Engineering (M.E.)"),

        (r"\bBCA\b|\bBachelor of Computer Applications\b",
         "Bachelor of Computer Applications (BCA)"),

        (r"\bMCA\b|\bMaster of Computer Applications\b",
         "Master of Computer Applications (MCA)"),

        (r"\bBBA\b|\bBachelor of Business Administration\b",
         "Bachelor of Business Administration (BBA)"),

        (r"\bMBA\b|\bMaster of Business Administration\b",
         "Master of Business Administration (MBA)"),

        (r"\bB\.?\s*Com\b|\bBachelor of Commerce\b",
         "Bachelor of Commerce (B.Com)"),

        (r"\bM\.?\s*Com\b|\bMaster of Commerce\b",
         "Master of Commerce (M.Com)"),

        (r"\bB\.?\s*Sc\b|\bBachelor of Science\b",
         "Bachelor of Science (B.Sc)"),

        (r"\bM\.?\s*Sc\b|\bMaster of Science\b",
         "Master of Science (M.Sc)"),

        (r"\bB\.?\s*A\.?\b|\bBachelor of Arts\b",
         "Bachelor of Arts (B.A.)"),

        (r"\bM\.?\s*A\.?\b|\bMaster of Arts\b",
         "Master of Arts (M.A.)"),

        (r"\bLLB\b|\bBachelor of Laws\b",
         "Bachelor of Laws (LLB)"),

        (r"\bLLM\b|\bMaster of Laws\b",
         "Master of Laws (LLM)"),

        (r"\bPh\.?\s*D\b|\bDoctor of Philosophy\b",
         "Doctor of Philosophy (Ph.D.)"),

        (r"\bDiploma\b",
         "Diploma"),

        (r"\bITI\b",
         "ITI")
    ]

    detected_education = []

    for pattern, degree_name in education_patterns:

        if re.search(pattern, resume_text, re.IGNORECASE):

            if degree_name not in detected_education:
                detected_education.append(degree_name)

    return detected_education


# ==========================================
# 2. PROJECT DETECTION
# ==========================================

def extract_projects(resume_text):

    if not resume_text:
        return []

    normalized_text = resume_text.replace("ﬁ", "fi")
    normalized_text = normalized_text.replace("ﬂ", "fl")

    # Find project section

    project_start = re.search(
        r"^\s*(?:Academic\s+)?Projects?\s*:?\s*$",
        normalized_text,
        re.IGNORECASE | re.MULTILINE
    )

    if not project_start:
        return []

    project_text = normalized_text[project_start.end():]

    # Stop at the next section

    boundary = re.search(
        r"^\s*(Education|Technical Skills|Skills|"
        r"Experience|Professional Experience|"
        r"Activities\s*&\s*Certifications|"
        r"Certifications|Certificates|"
        r"Achievements|Internships|"
        r"Personal Details|Declaration)\s*:?\s*$",
        project_text,
        re.IGNORECASE | re.MULTILINE
    )

    if boundary:
        project_text = project_text[:boundary.start()]

    project_titles = []

    detail_labels = (
        "tools:",
        "technologies:",
        "tech stack:",
        "working principle:",
        "description:",
        "overview:",
        "flow:",
        "result:",
        "objective:",
        "features:",
        "role:",
        "responsibilities:"
    )

    for line in project_text.splitlines():

        clean_line = line.strip()

        clean_line = re.sub(
            r'^[•*\-–—\d.)\s]+',
            '',
            clean_line
        ).strip()

        if not clean_line:
            continue

        normalized = clean_line.lower()

        # Ignore project detail labels

        if any(
            normalized.startswith(label)
            for label in detail_labels
        ):
            continue

        # Ignore flow continuation lines

        if "→" in clean_line or "->" in clean_line:
            continue

        # Ignore sentence-like descriptions

        if clean_line.endswith((".", ";")):
            continue

        # Ignore very long lines

        words = clean_line.split()

        if 2 <= len(words) <= 12:

            if clean_line not in project_titles:
                project_titles.append(clean_line)

    return project_titles


# ==========================================
# 3. RESUME SUMMARY
# ==========================================

def generate_resume_summary(
    resume_text,
    education,
    projects,
    skills
):

    summary = []

    if education:

        summary.append(
            f"Education: {', '.join(education)}."
        )

    if skills:

        summary.append(
            f"Skills: {', '.join(skills)}."
        )

    project_count = len(projects) if projects else 0

    summary.append(
        f"Projects identified: {project_count}."
    )

    if not education and not skills and project_count == 0:

        return (
            "Limited information could be extracted "
            "from this resume. Please check the resume format."
        )

    return " ".join(summary)
