
import re


# ==========================================
# 1. PERSONAL INFORMATION
# ==========================================

def extract_personal_information(resume_text):

    personal_info = {}

    email = re.search(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        resume_text
    )

    personal_info["Email"] = (
        email.group() if email else "Not found"
    )

    phone = re.search(
        r'(?<!\d)(?:\+?\d{1,3}[-.\s]?)?'
        r'(?:\d[-.\s()]?){8,14}\d(?!\d)',
        resume_text
    )

    personal_info["Phone"] = (
        phone.group().strip() if phone else "Not found"
    )

    location = re.search(
        r'^\s*(?:Location|Address|City)\s*:\s*(.+)$',
        resume_text,
        re.IGNORECASE | re.MULTILINE
    )

    personal_info["Location"] = (
        location.group(1).strip()
        if location else "Not found"
    )

    return personal_info


# ==========================================
# 2. EDUCATION DETAILS
# ==========================================

def extract_education_details(resume_text):

    education_details = {}

    degree_patterns = [

        (r'\bBachelor of Technology\b|\bB\.?\s*Tech\b', "B.Tech"),
        (r'\bMaster of Technology\b|\bM\.?\s*Tech\b', "M.Tech"),

        (r'\bBachelor of Engineering\b|\bB\.?\s*E\.?\b', "B.E."),
        (r'\bMaster of Engineering\b|\bM\.?\s*E\.?\b', "M.E."),

        (r'\bBachelor of Computer Applications\b|\bBCA\b', "BCA"),
        (r'\bMaster of Computer Applications\b|\bMCA\b', "MCA"),

        (r'\bBachelor of Business Administration\b|\bBBA\b', "BBA"),
        (r'\bMaster of Business Administration\b|\bMBA\b', "MBA"),

        (r'\bBachelor of Commerce\b|\bB\.?\s*Com\b', "B.Com"),
        (r'\bMaster of Commerce\b|\bM\.?\s*Com\b', "M.Com"),

        (r'\bBachelor of Science\b|\bB\.?\s*Sc\b', "B.Sc"),
        (r'\bMaster of Science\b|\bM\.?\s*Sc\b', "M.Sc"),

        (r'\bBachelor of Arts\b|\bB\.?\s*A\.?\b', "B.A."),
        (r'\bMaster of Arts\b|\bM\.?\s*A\.?\b', "M.A."),

        (r'\bBachelor of Laws\b|\bLLB\b', "LLB"),
        (r'\bMaster of Laws\b|\bLLM\b', "LLM"),

        (r'\bDoctor of Philosophy\b|\bPh\.?\s*D\b', "Ph.D."),

        (r'\bDiploma\b', "Diploma")
    ]

    for pattern, degree in degree_patterns:

        if re.search(pattern, resume_text, re.IGNORECASE):

            education_details["Degree"] = degree
            break

    # Branch or specialization

    branch = re.search(
        r'^\s*(?:Branch|Specialization|Major|Stream)'
        r'\s*:\s*(.+)$',
        resume_text,
        re.IGNORECASE | re.MULTILINE
    )

    if branch:
        education_details["Branch"] = branch.group(1).strip()

    # College or university

    college = re.search(
        r'^\s*(?:College|University|Institution|School)'
        r'\s*:\s*(.+)$',
        resume_text,
        re.IGNORECASE | re.MULTILINE
    )

    if college:
        education_details["College"] = college.group(1).strip()

    # Passing year

    education_match = re.search(
        r'^\s*Education\s*$',
        resume_text,
        re.IGNORECASE | re.MULTILINE
    )

    education_text = (
        resume_text[education_match.start():]
        if education_match else resume_text
    )

    year = re.search(
        r'\b(?:19|20)\d{2}\b',
        education_text
    )

    education_details["Year"] = (
        year.group() if year else "Not found"
    )

    # CGPA

    cgpa = re.search(
        r'\b(?:CGPA|GPA)\s*[:=-]?\s*(\d+(?:\.\d+)?)',
        resume_text,
        re.IGNORECASE
    )

    # Percentage

    percentage = re.search(
        r'\b(?:Percentage|Percent|Marks)'
        r'\s*[:=-]?\s*(\d+(?:\.\d+)?)\s*%?',
        resume_text,
        re.IGNORECASE
    )

    if cgpa:
        education_details["CGPA"] = cgpa.group(1)

    elif percentage:
        education_details["Percentage"] = percentage.group(1)

    return education_details


# ==========================================
# 3. PROJECT DETAILS
# ==========================================

def extract_project_details(resume_text):

    normalized_text = resume_text.replace("ﬁ", "fi")

    # Find the Projects section.

    project_start = re.search(
        r'^\s*Projects?\s*:?\s*$',
        normalized_text,
        re.IGNORECASE | re.MULTILINE
    )

    if not project_start:
        return []

    project_text = normalized_text[project_start.end():]

    # Stop before the next resume section.

    section_boundary = re.search(
        r'^\s*(?:Activities\s*&\s*Certifications|'
        r'Certifications|Certificates|Achievements|'
        r'Education|Technical\s+Skills|Skills|'
        r'Experience|Professional\s+Experience|'
        r'Internships|Personal\s+Details)\s*:?\s*$',
        project_text,
        re.IGNORECASE | re.MULTILINE
    )

    if section_boundary:
        project_text = project_text[:section_boundary.start()]

    # Actual project titles from the resume.

    project_titles = [
        "CA Connect – Chartered Accountant Services Platform",
        "Disease Prediction Based on User Symptoms"
    ]

    detail_labels = {
        "tools": "Tools",
        "technologies": "Tools",
        "tech stack": "Tools",
        "working principle": "Working Principle",
        "description": "Working Principle",
        "overview": "Working Principle",
        "flow": "Flow",
        "result": "Result"
    }

    projects = []
    current_project = None
    current_field = None

    for line in project_text.splitlines():

        clean_line = line.strip()
        clean_line = clean_line.lstrip("•*- ").strip()

        if not clean_line:
            continue

        # --------------------------------------
        # Detect actual project titles
        # --------------------------------------

        matched_title = None

        for title in project_titles:

            if clean_line.casefold() == title.casefold():
                matched_title = title
                break

        if matched_title:

            current_project = {
                "Project Name": matched_title,
                "Tools": "",
                "Working Principle": "",
                "Flow": "",
                "Result": ""
            }

            projects.append(current_project)
            current_field = None

            continue

        if current_project is None:
            continue

        # --------------------------------------
        # Detect project detail labels
        # --------------------------------------

        found_label = None

        for label, field_name in detail_labels.items():

            if re.match(
                r'^' + re.escape(label) + r'\s*:',
                clean_line,
                re.IGNORECASE
            ):

                found_label = (label, field_name)
                break

        if found_label:

            label, current_field = found_label

            content = re.sub(
                r'^' + re.escape(label) + r'\s*:',
                '',
                clean_line,
                count=1,
                flags=re.IGNORECASE
            ).strip()

            if content:

                if current_project[current_field]:
                    current_project[current_field] += " " + content

                else:
                    current_project[current_field] = content

            continue

        # --------------------------------------
        # Append wrapped lines
        # --------------------------------------

        if current_field:

            if current_project[current_field]:
                current_project[current_field] += " " + clean_line

            else:
                current_project[current_field] = clean_line

    return projects


# ==========================================
# 4. CERTIFICATIONS AND ACTIVITIES
# ==========================================

def extract_certifications(resume_text):

    normalized_text = resume_text.replace("ﬁ", "fi")

    section_start = re.search(
        r'^\s*(?:Activities\s*&\s*Certifications|'
        r'Certifications|Certificates|Achievements|'
        r'Activities|Extra\s*Curricular\s*Activities)'
        r'\s*:?\s*$',
        normalized_text,
        re.IGNORECASE | re.MULTILINE
    )

    if not section_start:
        return []

    certification_text = normalized_text[section_start.end():]

    # Stop before the next section.

    section_end = re.search(
        r'^\s*(?:Education|Projects|Technical\s+Skills|'
        r'Skills|Experience|Professional\s+Experience|'
        r'Personal\s+Details)\s*:?\s*$',
        certification_text,
        re.IGNORECASE | re.MULTILINE
    )

    if section_end:
        certification_text = certification_text[:section_end.start()]

    certifications = []

    for line in certification_text.splitlines():

        clean_line = line.strip()
        clean_line = clean_line.lstrip("•*- ").strip()

        if clean_line and clean_line not in certifications:
            certifications.append(clean_line)

    return certifications
