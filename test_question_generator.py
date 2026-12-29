from modules.ai_interview_generator import generate_interview_questions

questions = generate_interview_questions(
    resume_text="B.Tech ENTC fresher with Data Analytics knowledge.",
    skills=[
        "Python", "SQL", "Excel", "Power BI",
        "Pandas", "NumPy", "Data Analysis"
    ],
    education=["B.Tech Electronics and Telecommunication"],
    projects=[
        "CA Connect - Chartered Accountant Services Platform",
        "Disease Prediction Based on User Symptoms"
    ],
    candidate_domains=["Data Analytics"]
)

for category, items in questions.items():
    print(f"\n{category}: {len(items)} questions")

    for number, question in enumerate(items, 1):
        print(f"{number}. {question}")