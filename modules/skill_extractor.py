
import re


# ==========================================
# 1. SKILLS DATABASE
# ==========================================

SKILLS_DATABASE = [

    # Programming and Software
    "Python", "Java", "C", "C++", "C#", "JavaScript",
    "HTML", "CSS", "React", "Node.js", "Flask", "Django",
    "Streamlit", "Git", "GitHub", "PHP", "R", "Kotlin",
    "Swift", "TypeScript", "Angular", "Bootstrap",

    # Data Analytics and AI
    "SQL", "Excel", "Power BI", "Tableau",
    "Pandas", "NumPy", "Matplotlib", "Seaborn",
    "Scikit-learn", "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "TensorFlow", "PyTorch",
    "Data Analysis", "Data Visualization", "Statistics",
    "Google Colab", "Data Cleaning", "Data Science",
    "Natural Language Processing", "Predictive Analytics",
    "Data Mining", "Data Modeling",

    # Databases
    "MySQL", "MongoDB", "PostgreSQL", "SQLite",
    "Database Management", "Oracle Database",
    "Microsoft SQL Server",

    # Electronics and Hardware
    "Embedded Systems", "Arduino", "Raspberry Pi",
    "Microcontrollers", "Microprocessors",
    "Digital Electronics", "Analog Electronics",
    "VLSI", "Verilog", "VHDL", "PCB Design",
    "Internet of Things", "IoT", "MATLAB",
    "Simulink", "Proteus", "Multisim",
    "Communication Systems", "Circuit Design",
    "Control Systems", "Signal Processing",
    "Digital Signal Processing", "Electronics",

    # Mechanical Engineering
    "AutoCAD", "SolidWorks", "CATIA",
    "Creo", "ANSYS", "CNC",
    "Thermodynamics", "Fluid Mechanics",
    "Manufacturing", "Machine Design",
    "Engineering Drawing", "Finite Element Analysis",

    # Civil Engineering
    "STAAD Pro", "Revit", "ETABS",
    "Structural Analysis", "Surveying",
    "Construction Management",
    "Building Information Modeling",
    "Quantity Surveying", "Concrete Technology",

    # Commerce and Finance
    "Tally", "Tally Prime", "GST",
    "Accounting", "Financial Accounting",
    "Cost Accounting", "Taxation",
    "Auditing", "Financial Analysis",
    "Bookkeeping", "Budgeting",
    "Financial Management", "Income Tax",
    "Corporate Accounting", "Payroll",

    # Management and Business
    "Marketing", "Digital Marketing",
    "Human Resource Management",
    "Business Management", "Business Analysis",
    "Project Management", "Leadership",
    "Communication", "Teamwork",
    "Problem Solving", "MS Office",
    "Customer Relationship Management",
    "Market Research", "Operations Management",
    "Strategic Planning", "Sales Management",

    # Science and Research
    "Research Methodology", "Laboratory Techniques",
    "Biotechnology", "Microbiology",
    "Chemistry", "Physics", "Biology",
    "Bioinformatics", "Genetics",
    "Molecular Biology", "Cell Biology",
    "Scientific Research", "Data Collection",

    # General Professional Skills
    "Critical Thinking", "Time Management",
    "Analytical Skills", "Decision Making",
    "Adaptability", "Presentation Skills",
    "Report Writing", "Documentation",
    "Public Speaking", "Team Management"
]


# ==========================================
# 2. SKILL SECTION HEADINGS
# ==========================================

SKILL_HEADINGS = [

    "technical skills",
    "technical skill",
    "skills",
    "key skills",
    "core skills",
    "core competencies",
    "technical knowledge",
    "software skills",
    "computer skills",
    "areas of expertise",
    "professional skills",
    "skills and abilities",
    "skill set",
    "competencies",
    "expertise",
    "tools and technologies",
    "technical proficiencies",
    "technical expertise",
    "key competencies",
    "tools",
    "tools known",
    "areas of knowledge",
    "professional expertise",
    "computer proficiency",
    "software proficiency",
    "functional skills"
]


# ==========================================
# 3. SECTION STOP HEADINGS
# ==========================================

STOP_HEADINGS = [

    "projects",
    "academic projects",
    "education",
    "experience",
    "professional experience",
    "work experience",
    "employment history",
    "activities & certifications",
    "certifications",
    "certificates",
    "achievements",
    "internships",
    "personal details",
    "contact",
    "objective",
    "career objective",
    "professional summary",
    "summary",
    "declaration",
    "references",
    "interests",
    "hobbies"
]


# ==========================================
# 4. NORMALIZE TEXT
# ==========================================

def normalize_text(text):

    text = text.replace("ﬁ", "fi")
    text = text.replace("ﬂ", "fl")
    text = text.replace("\u00a0", " ")

    return text


# ==========================================
# 5. CHECK SKILL SECTION HEADINGS
# ==========================================

def clean_heading(line):

    line = line.lower().strip()

    line = re.sub(
        r'^[\s•*\-–—]+|[\s:•*\-–—]+$',
        '',
        line
    )

    return line


# ==========================================
# 6. EXTRACT SKILLS
# ==========================================

def extract_skills(resume_text):

    if not resume_text:
        return []

    normalized_text = normalize_text(resume_text)

    lines = normalized_text.splitlines()

    skills_section = []

    inside_skills = False

    for line in lines:

        clean_line = line.strip()

        heading = clean_heading(clean_line)

        # Start skill section

        if heading in SKILL_HEADINGS:

            inside_skills = True
            continue

        # Stop skill section

        if heading in STOP_HEADINGS:

            inside_skills = False
            continue

        # Collect skill section content

        if inside_skills and clean_line:

            skills_section.append(clean_line)

    # Search only inside the skills section

    skills_text = " ".join(skills_section).lower()

    detected_skills = []

    # Check longer skill names first

    sorted_skills = sorted(
        SKILLS_DATABASE,
        key=len,
        reverse=True
    )

    for skill in sorted_skills:

        pattern = (
            r"(?<![a-zA-Z0-9])"
            + re.escape(skill.lower())
            + r"(?![a-zA-Z0-9])"
        )

        if re.search(pattern, skills_text):

            detected_skills.append(skill)

    return detected_skills
