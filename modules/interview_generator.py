
import re


# ==========================================
# AI CAREER ASSISTANT
# INTERVIEW QUESTION GENERATOR
# ==========================================


# ==========================================
# 1. DOMAIN DETECTION
# ==========================================

DOMAINS = {
    "Software and IT": [
        "python", "java", "javascript", "react",
        "flask", "django", "html", "css", "mysql",
        "mongodb", "git", "streamlit",
        "software development", "programming"
    ],

    "Data Analytics and AI": [
        "data analytics", "data analyst",
        "data science", "data analysis",
        "machine learning", "artificial intelligence",
        "power bi", "powerbi", "tableau",
        "pandas", "numpy", "sql", "excel",
        "scikit-learn", "data visualization",
        "data cleaning"
    ],

    "Electronics and Hardware": [
        "embedded systems", "microcontrollers",
        "microprocessors", "arduino", "vlsi",
        "verilog", "vhdl", "digital electronics",
        "circuit design", "signal processing",
        "communication systems"
    ],

    "Mechanical Engineering": [
        "mechanical engineering", "thermodynamics",
        "fluid mechanics", "solidworks",
        "autocad", "catia", "creo", "machine design"
    ],

    "Civil Engineering": [
        "civil engineering", "structural engineering",
        "staad pro", "revit", "etabs",
        "surveying", "construction management"
    ],

    "Commerce and Finance": [
        "commerce", "accounting", "financial accounting",
        "cost accounting", "tally", "gst",
        "taxation", "auditing", "bookkeeping"
    ],

    "Management and Business": [
        "business administration", "business management",
        "marketing", "digital marketing",
        "human resource management",
        "business analysis", "bba", "mba"
    ],

    "Science and Research": [
        "biotechnology", "microbiology",
        "bioinformatics", "biology", "chemistry",
        "physics", "scientific research",
        "laboratory techniques"
    ],

    "Arts and Humanities": [
        "history", "geography", "political science",
        "psychology", "sociology", "literature",
        "humanities"
    ]
}


def contains_keyword(text, keyword):

    pattern = (
        r"(?<![a-z0-9])"
        + re.escape(keyword.lower())
        + r"(?![a-z0-9])"
    )

    return bool(re.search(pattern, text.lower()))


def detect_candidate_domain(resume_text, skills, education):

    resume_text = (resume_text or "").lower()

    skill_text = " ".join(
        str(skill) for skill in (skills or [])
    ).lower()

    combined_text = resume_text + " " + skill_text

    detected_domains = []

    for domain, keywords in DOMAINS.items():

        matches = sum(
            1 for keyword in keywords
            if contains_keyword(combined_text, keyword)
        )

        if matches > 0:
            detected_domains.append((domain, matches))

    # Give priority to domains with more matching keywords.
    detected_domains.sort(
        key=lambda item: item[1],
        reverse=True
    )

    return [
        domain for domain, score in detected_domains
    ]


# ==========================================
# 2. TECHNICAL AND DOMAIN QUESTION BANK
# ==========================================

QUESTION_BANK = {

    "Python": [
        "What is Python?",
        "What are the main features of Python?",
        "What is the difference between a list and a tuple?",
        "What are functions in Python?",
        "What is object-oriented programming?"
    ],

    "Java": [
        "What is Java?",
        "What is the difference between JDK, JRE and JVM?",
        "What is inheritance?",
        "What is polymorphism?",
        "What is exception handling?"
    ],

    "C++": [
        "What are the main features of C++?",
        "What is the difference between C and C++?",
        "What is a class and an object?",
        "What is inheritance?",
        "What are pointers?"
    ],

    "HTML": [
        "What is HTML?",
        "What are HTML tags and attributes?",
        "What is the difference between HTML and HTML5?"
    ],

    "CSS": [
        "What is CSS?",
        "What are the different types of CSS?",
        "What is the CSS box model?"
    ],

    "JavaScript": [
        "What is JavaScript?",
        "What is the difference between let, var and const?",
        "What is a function in JavaScript?"
    ],

    "Flask": [
        "What is Flask?",
        "What are routes in Flask?",
        "How do you connect Flask with a database?"
    ],

    "MySQL": [
        "What is MySQL?",
        "What is a primary key?",
        "What is a foreign key?",
        "What is the difference between DELETE and DROP?"
    ],

    "MongoDB": [
        "What is MongoDB?",
        "What is the difference between SQL and NoSQL?",
        "What is a collection in MongoDB?"
    ],

    "Git": [
        "What is Git?",
        "What is the difference between Git and GitHub?",
        "What is the purpose of a commit?"
    ],

    "Streamlit": [
        "What is Streamlit?",
        "How do you create an interactive application using Streamlit?",
        "What are Streamlit widgets?"
    ],

    "Scikit-learn": [
        "What is Scikit-learn?",
        "How do you train a machine learning model?",
        "What is model evaluation?"
    ],

    "SQL": [
        "What is SQL?",
        "What is the difference between WHERE and HAVING?",
        "What are joins in SQL?",
        "What is GROUP BY?",
        "What is a subquery?"
    ],

    "Excel": [
        "What are the important features of Excel?",
        "What is a VLOOKUP function?",
        "What are Pivot Tables?",
        "What is conditional formatting?"
    ],

    "Power BI": [
        "What is Power BI?",
        "What is a dashboard?",
        "What is the difference between a report and a dashboard?",
        "What is DAX?"
    ],

    "Tableau": [
        "What is Tableau?",
        "What are dimensions and measures?",
        "What are filters in Tableau?"
    ],

    "Pandas": [
        "What is Pandas in Python?",
        "What is a DataFrame?",
        "What is the difference between loc and iloc?",
        "How do you handle missing values?"
    ],

    "NumPy": [
        "What is NumPy?",
        "What is an array in NumPy?",
        "What is the difference between a list and a NumPy array?"
    ],

    "Machine Learning": [
        "What is Machine Learning?",
        "What is supervised learning?",
        "What is unsupervised learning?",
        "What is overfitting?",
        "What is a classification problem?"
    ],

    "Data Analysis": [
        "What is Data Analysis?",
        "What are the steps involved in data analysis?",
        "What is data cleaning?",
        "Why is data visualization important?"
    ],

    "Data Visualization": [
        "What is data visualization?",
        "Which charts are useful for comparing data?",
        "What is the difference between a bar chart and a histogram?"
    ],

    "Embedded Systems": [
        "What is an embedded system?",
        "What are the main components of an embedded system?",
        "What is the difference between a microprocessor and a microcontroller?"
    ],

    "Arduino": [
        "What is Arduino?",
        "What are the main components of an Arduino board?",
        "What is the purpose of digital and analog pins?"
    ],

    "Microcontrollers": [
        "What is a microcontroller?",
        "What are the applications of microcontrollers?",
        "What is the difference between RAM and ROM?"
    ],

    "Microprocessors": [
        "What is a microprocessor?",
        "What are the basic components of a microprocessor?",
        "What is the difference between a microprocessor and a microcontroller?"
    ],

    "VLSI": [
        "What is VLSI?",
        "What are the applications of VLSI?",
        "What is the difference between analog and digital circuits?"
    ],

    "Digital Electronics": [
        "What are logic gates?",
        "What is a flip-flop?",
        "What is the difference between a combinational and sequential circuit?"
    ],

    "MATLAB": [
        "What is MATLAB?",
        "What are the applications of MATLAB?",
        "What is the purpose of MATLAB toolboxes?"
    ],

    "Internet of Things": [
        "What is the Internet of Things?",
        "What are the components of an IoT system?",
        "What are real-world applications of IoT?"
    ],

    "Communication Systems": [
        "What is a communication system?",
        "What is the difference between analog and digital communication?",
        "What is modulation?"
    ],

    "Signal Processing": [
        "What is signal processing?",
        "What is the difference between analog and digital signals?",
        "What is a filter in signal processing?"
    ],

    "AutoCAD": [
        "What is AutoCAD?",
        "What is the difference between 2D and 3D modelling?",
        "Where is AutoCAD used?"
    ],

    "SolidWorks": [
        "What is SolidWorks?",
        "What is part modelling?",
        "What is an assembly in SolidWorks?"
    ],

    "CATIA": [
        "What is CATIA?",
        "Where is CATIA used?",
        "What is 3D modelling?"
    ],

    "Thermodynamics": [
        "What is thermodynamics?",
        "Explain the laws of thermodynamics.",
        "What is the difference between heat and temperature?"
    ],

    "Fluid Mechanics": [
        "What is fluid mechanics?",
        "What is viscosity?",
        "What is Bernoulli's principle?"
    ],

    "STAAD Pro": [
        "What is STAAD Pro?",
        "Where is STAAD Pro used?",
        "What is structural analysis?"
    ],

    "Revit": [
        "What is Revit?",
        "What is Building Information Modelling?",
        "What are the applications of Revit?"
    ],

    "Surveying": [
        "What is surveying?",
        "What are the different types of surveying?",
        "What is levelling?"
    ],

    "Accounting": [
        "What is accounting?",
        "What are the golden rules of accounting?",
        "What is a balance sheet?",
        "What is the difference between debit and credit?"
    ],

    "Tally": [
        "What is Tally?",
        "What is a ledger?",
        "What are vouchers in Tally?"
    ],

    "GST": [
        "What is GST?",
        "What is the difference between CGST, SGST and IGST?",
        "What is input tax credit?"
    ],

    "Financial Accounting": [
        "What is financial accounting?",
        "What are financial statements?",
        "What is a profit and loss statement?"
    ],

    "Taxation": [
        "What is taxation?",
        "What is the difference between direct and indirect taxes?",
        "Why is tax planning important?"
    ],

    "Marketing": [
        "What is marketing?",
        "What are the 4 Ps of marketing?",
        "What is digital marketing?"
    ],

    "Digital Marketing": [
        "What is digital marketing?",
        "What is SEO?",
        "What is social media marketing?"
    ],

    "Human Resource Management": [
        "What is Human Resource Management?",
        "What are the responsibilities of an HR manager?",
        "What is recruitment?"
    ],

    "Business Management": [
        "What is management?",
        "What are the main functions of management?",
        "What is strategic planning?"
    ],

    "Project Management": [
        "What is project management?",
        "What are the stages of a project?",
        "Why is time management important in a project?"
    ],

    "Biology": [
        "What are the basic characteristics of living organisms?",
        "What is the function of DNA?",
        "What is cell division?"
    ],

    "Chemistry": [
        "What is an atom?",
        "What is the periodic table?",
        "What is the difference between an acid and a base?"
    ],

    "Physics": [
        "What are Newton's laws of motion?",
        "What is the difference between speed and velocity?",
        "What is electromagnetic induction?"
    ],

    "Biotechnology": [
        "What is biotechnology?",
        "What are the applications of biotechnology?",
        "What is genetic engineering?"
    ],

    "Microbiology": [
        "What is microbiology?",
        "What are microorganisms?",
        "What is the importance of microorganisms?"
    ],

    "Geography": [
        "What is physical geography?",
        "What are the major types of landforms?",
        "What is climate change?"
    ],

    "History": [
        "Why is the study of history important?",
        "What is the difference between primary and secondary historical sources?",
        "How do historians study the past?"
    ],

    "Psychology": [
        "What is psychology?",
        "What are the major branches of psychology?",
        "What is human behaviour?"
    ],

    "Sociology": [
        "What is sociology?",
        "What is socialization?",
        "What are social institutions?"
    ]
}


# ==========================================
# 3. GENERATE TECHNICAL QUESTIONS
# ==========================================

def normalize_skill(skill):

    return re.sub(
        r"[^a-z0-9]",
        "",
        str(skill).lower()
    )


def generate_technical_questions(skills):

    questions = []

    skill_lookup = {
        normalize_skill(skill): skill
        for skill in QUESTION_BANK
    }

    for skill in skills or []:

        matched_skill = skill_lookup.get(
            normalize_skill(skill)
        )

        if matched_skill:

            questions.extend(
                QUESTION_BANK[matched_skill]
            )

    return list(dict.fromkeys(questions))


# ==========================================
# 4. GENERATE PROJECT-BASED QUESTIONS
# ==========================================

def generate_project_questions(projects, skills):

    questions = []

    for project in projects or []:

        if isinstance(project, dict):

            project_name = project.get(
                "Project Name",
                "your project"
            )

            project_tools = project.get("Tools", "")

        else:

            project_name = str(project)
            project_tools = ""

        project_name = str(project_name).strip()

        if not project_name:
            continue

        questions.extend([

            f"Explain your project '{project_name}'.",

            f"What problem does '{project_name}' solve?",

            "What was your role in developing this project?",

            "Which technologies did you use and why?",

            "Explain the working process of your project.",

            "What challenges did you face during development?",

            "How did you test your project?",

            "What improvements would you make to this project?"

        ])

        if project_tools:

            questions.append(
                f"Why did you choose {project_tools} for this project?"
            )

    return list(dict.fromkeys(questions))


# ==========================================
# 5. GENERATE COMMON HR QUESTIONS
# ==========================================

def generate_hr_questions():

    return [

        "Tell me about yourself.",

        "What are your strengths?",

        "What is one weakness you are trying to improve?",

        "Why should we hire you?",

        "Why do you want to join our organization?",

        "What are your career goals?",

        "How do you handle challenges?",

        "How do you work in a team?",

        "Tell me about an achievement you are proud of.",

        "Where do you see yourself in five years?"

    ]
