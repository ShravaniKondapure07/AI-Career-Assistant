# 🎯 AI Career Assistant

An AI-powered career preparation platform developed using Python and Streamlit. It helps candidates analyze their resumes, identify skills, compare their profiles with job requirements, practise interviews, evaluate answers, and track their interview preparation progress.

## 🚀 Features

### 1. Resume Analysis
- Upload PDF and TXT resumes.
- Extract resume information.
- Identify technical and professional skills.
- Extract education, projects, and certifications.
- Analyze resume details.

### 2. Job Description Analysis
- Analyze job descriptions.
- Identify required skills and qualifications.
- Extract important job-related keywords.
- Organize job requirements for comparison.

### 3. Job Matching
- Compare resume skills with job requirements.
- Identify matching skills.
- Identify missing skills.
- Calculate the skill-match percentage.

### 4. AI Interview Question Generation
- Generate personalized interview questions using Google Gemini AI.
- Generate Technical, Project-Based, and HR questions.
- Support different question difficulty levels.
- Generate questions based on resume details, skills, and projects.

### 5. AI Answer Evaluation
- Evaluate interview answers using Google Gemini AI.
- Analyze the quality of answers.
- Identify missing or incomplete points.
- Provide feedback and improvement suggestions.
- Generate suggested answers.

### 6. Interview Progress Tracking
- Store interview evaluation history.
- Track mock interview sessions.
- Monitor answered and skipped questions.
- Track preparation progress.
- View interview performance information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Google Gemini AI | Interview question generation and answer evaluation |
| Pandas | Data handling |
| NumPy | Numerical computing |
| PyPDF | PDF resume text extraction |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Local data storage |
| python-dotenv | Environment variable management |

## 🤖 AI Model

**Google Gemini AI – `gemini-3.5-flash-lite`**

Gemini AI is used for two main functionalities:

- **Question Generation:** Generates personalized interview questions based on candidate information.
- **Answer Evaluation:** Evaluates interview answers and provides feedback and suggestions.

Both functionalities use Google Gemini AI in the current version.

## 📂 Project Structure

```text
AI_Career_Assistant/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── modules/
│   ├── ai_interview_generator.py
│   ├── answer_evaluator.py
│   ├── interview_generator.py
│   ├── job_analyzer.py
│   ├── progress_storage.py
│   ├── progress_tracker.py
│   ├── resume_analyzer.py
│   ├── resume_details.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── voice_interview.py
│
├── test_gemini.py
├── test_question_generator.py
├── test_voice.py
└── test_voice1.py
```

*Note: Voice interview files are retained in the repository, but the voice interview feature is not part of the completed application.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShravaniKondapure07/AI-Career-Assistant.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Career-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the root project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 💾 Database

The application uses SQLite for local data storage.

It stores information related to:
- Interview evaluation history.
- Mock interview sessions.
- Career preparation progress.

The local database file is created by the application when required.

## 🔐 Security

- API credentials are managed through environment variables.
- Sensitive configuration files are excluded using `.gitignore`.
- Local database files and virtual environments are excluded from GitHub.

## 🔮 Future Enhancements

- Cloud deployment.
- Enhanced AI-based career recommendations.
- Additional interview preparation capabilities.
- Improved performance analytics.

## 👩‍💻 Author

**Shravani Kondapure**

GitHub: [ShravaniKondapure07](https://github.com/ShravaniKondapure07)

## 📌 Project Repository

[AI Career Assistant – GitHub](https://github.com/ShravaniKondapure07/AI-Career-Assistant)

---

⭐ If you find this project interesting, consider giving the repository a star!