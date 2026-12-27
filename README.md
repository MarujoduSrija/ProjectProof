# ProjectProof

### Idea → Feedback → Evidence → Decision

ProjectProof is a web-based platform designed to help students validate their project ideas through structured feedback and evidence-based decision-making.

## Problem Statement

Students often develop project ideas without having a proper way to collect feedback, evaluate their ideas, and identify areas for improvement.

ProjectProof provides a simple platform to organize project ideas, collect feedback, and support better project decisions.

## Key Features

- **Project Submission:** Add and manage project ideas.
- **Feedback Collection:** Collect feedback on submitted projects.
- **Project Dashboard:** View submitted projects and their feedback.
- **Evidence-Based Decisions:** Use collected feedback to improve project ideas.

## Technology Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python Flask
- **Database:** SQLite

## Project Structure

```text
ProjectProof/
│
├── app.py
├── projectproof.db
├── static/
├── templates/
├── .gitignore
└── README.md
```

## Getting Started

1. Clone the repository:

```bash
git clone https://github.com/MarujoduSrija/ProjectProof.git
```

2. Navigate to the project folder:

```bash
cd ProjectProof
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

4. Install Flask:

```bash
pip install flask
```

5. Run the application:

```bash
python app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Future Enhancements

- AI-powered feedback analysis.
- Intelligent feedback summarization.
- Improved project evaluation.
