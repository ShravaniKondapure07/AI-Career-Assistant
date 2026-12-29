
import re


# ==========================================
# AI CAREER ASSISTANT
# JOB DESCRIPTION ANALYSER
# ==========================================


# ==========================================
# 1. TECHNICAL SKILLS DATABASE
# ==========================================

SKILLS_DATABASE = [

    # Programming Languages

    "Python",
    "Java",
    "C",
    "C++",
    "C#",
    "JavaScript",
    "PHP",
    "R",
    "Ruby",

    # Web Development

    "HTML",
    "CSS",
    "React",
    "Angular",
    "Node.js",
    "Flask",
    "Django",
    "Bootstrap",

    # Data Analytics and AI

    "Advanced Excel",
    "Excel",
    "Power BI",
    "Tableau",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "SQL",
    "Data Analysis",
    "Data Analytics",
    "Data Visualization",
    "Data Mining",
    "Statistics",
    "Natural Language Processing",
    "Computer Vision",

    # Databases

    "MySQL",
    "MongoDB",
    "PostgreSQL",
    "Oracle",
    "SQLite",

    # Tools and Platforms

    "Streamlit",
    "Google Colab",
    "Jupyter Notebook",
    "Git",
    "GitHub",
    "Microsoft Azure",
    "AWS",
    "Google Cloud",

    # Electronics and Hardware

    "Embedded Systems",
    "Arduino",
    "Microcontrollers",
    "Microprocessors",
    "VLSI",
    "Verilog",
    "MATLAB",
    "Internet of Things",
    "Digital Electronics",
    "Signal Processing",
    "Communication Systems",

    # Mechanical Engineering

    "AutoCAD",
    "SolidWorks",
    "CATIA",
    "ANSYS",
    "Thermodynamics",
    "Fluid Mechanics",

    # Civil Engineering

    "STAAD Pro",
    "Revit",
    "ETABS",
    "Surveying",
    "Structural Analysis",

    # Commerce and Finance

    "Accounting",
    "Tally",
    "GST",
    "Financial Accounting",
    "Taxation",
    "Auditing",

    # Management

    "Marketing",
    "Digital Marketing",
    "Human Resource Management",
    "Business Management",
    "Project Management"
]


# ==========================================
# 2. IMPORTANT JOB KEYWORDS DATABASE
# ==========================================

KEYWORDS_DATABASE = [

    "Communication",
    "Verbal Communication",
    "Written Communication",
    "Teamwork",
    "Leadership",
    "Time Management",
    "Problem Solving",
    "Critical Thinking",
    "Analytical Skills",
    "Decision Making",
    "Attention to Detail",
    "Presentation Skills",
    "Adaptability",
    "Collaboration",

    "Data Cleaning",
    "Data Analysis",
    "Data Visualization",
    "Data Preparation",
    "Data Collection",
    "Data Interpretation",
    "Data Management",
    "Reporting",
    "Dashboard Creation",
    "Business Intelligence",
    "Business Analysis",
    "Market Research",

    "Project Management",
    "Research",
    "Documentation",
    "Quality Assurance",
    "Testing",
    "Automation",
    "Process Improvement",
    "Client Management",
    "Customer Support",
    "Strategic Planning"
]


# ==========================================
# 3. COMMON SKILL ALIASES
# ==========================================

SKILL_ALIASES = {

    "powerbi": "Power BI",
    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "js": "JavaScript",
    "nodejs": "Node.js",
    "ml": "Machine Learning",
    "ai": "Artificial Intelligence",
    "iot": "Internet of Things",
    "ms excel": "Excel",
    "gcp": "Google Cloud",
    "aws cloud": "AWS"

}


# ==========================================
# 4. TEXT NORMALIZATION
# ==========================================

def normalize_text(text):

    if not isinstance(text, str):
        return ""

    text = text.lower()

    text = text.replace("&", " and ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================
# 5. SKILL MATCHING HELPER
# ==========================================

def find_matches(text, database):

    normalized_text = normalize_text(text)

    detected_items = []

    sorted_database = sorted(
        database,
        key=len,
        reverse=True
    )

    for item in sorted_database:

        normalized_item = normalize_text(item)

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(normalized_item)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, normalized_text):

            detected_items.append(item)

    # Remove shorter skills contained in longer matches

    filtered_items = []

    for item in detected_items:

        normalized_item = normalize_text(item)

        contained_in_longer_match = any(
            normalized_item != normalize_text(other)
            and re.search(
                r"(?<![a-z0-9])"
                + re.escape(normalized_item)
                + r"(?![a-z0-9])",
                normalize_text(other)
            )
            for other in detected_items
        )

        if not contained_in_longer_match:

            filtered_items.append(item)

    return list(dict.fromkeys(filtered_items))


# ==========================================
# 6. EXTRACT JOB SKILLS
# ==========================================

def extract_job_skills(job_description):

    if not isinstance(job_description, str):
        return []

    if not job_description.strip():
        return []

    detected_skills = find_matches(
        job_description,
        SKILLS_DATABASE
    )

    normalized_description = normalize_text(
        job_description
    )

    for alias, actual_skill in SKILL_ALIASES.items():

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(alias)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, normalized_description):

            if normalize_text(actual_skill) not in [
                normalize_text(skill)
                for skill in detected_skills
            ]:

                detected_skills.append(actual_skill)

    return detected_skills


# ==========================================
# 7. FIND MISSING SKILLS
# ==========================================

def find_missing_skills(resume_skills, job_skills):

    resume_skill_set = {
        normalize_text(skill)
        for skill in (resume_skills or [])
    }

    missing_skills = []

    for skill in job_skills or []:

        if normalize_text(skill) not in resume_skill_set:

            if skill not in missing_skills:

                missing_skills.append(skill)

    return missing_skills


# ==========================================
# 8. FIND MATCHING SKILLS
# ==========================================

def find_matching_skills(resume_skills, job_skills):

    resume_skill_set = {
        normalize_text(skill)
        for skill in (resume_skills or [])
    }

    matching_skills = []

    for skill in job_skills or []:

        if normalize_text(skill) in resume_skill_set:

            if skill not in matching_skills:

                matching_skills.append(skill)

    return matching_skills


# ==========================================
# 9. CALCULATE JOB MATCH PERCENTAGE
# ==========================================

def calculate_job_match(resume_skills, job_skills):

    if not job_skills:
        return 0

    matching_skills = find_matching_skills(
        resume_skills,
        job_skills
    )

    percentage = (
        len(matching_skills) / len(job_skills)
    ) * 100

    return round(percentage, 2)


# ==========================================
# 10. EXTRACT IMPORTANT JOB KEYWORDS
# ==========================================

def extract_job_keywords(job_description):

    if not isinstance(job_description, str):
        return []

    if not job_description.strip():
        return []

    return find_matches(
        job_description,
        KEYWORDS_DATABASE
    )
