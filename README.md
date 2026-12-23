# Resume Matcher AI

An explainable resume-to-job matching application built with Python, FastAPI, and React.

The application extracts information from PDF and DOCX resumes, identifies supported skills, and calculates a matching score against a job description.

## Features

- PDF and DOCX resume parsing
- Skill normalization and matching
- TF-IDF text similarity using cosine similarity
- Hybrid candidate ranking
- Required and preferred skill analysis
- FastAPI backend
- React dashboard
- Synthetic candidate and job datasets
- Automated tests with pytest

## Technology Stack

**Backend:** Python 3.12, FastAPI, PyPDF, python-docx

**Frontend:** React, Vite, JavaScript, CSS

**Testing:** pytest

## Matching Methodology

The prototype uses a weighted scoring approach:

- Skill matching: 70%
- Text similarity: 30%
- Required skills: 80% of the skill score
- Preferred skills: 20% of the skill score

These weights are heuristic design choices, not statistically validated hiring criteria.

## Project Structure

```text
resume-matcher-ai/
├── data/
│   └── synthetic/
├── frontend/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
├── src/
│   └── matcher/
├── tests/
├── pyproject.toml
└── requirements.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Nashiman-01/Resume_Matcher_AI.git
cd Resume_Matcher_AI
```

### 2. Set up the backend

```bash
python -m venv .venv
```

On Windows, activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn matcher.main:app --reload --app-dir src
```

API documentation: http://127.0.0.1:8000/docs

### 3. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite, usually http://localhost:5173.

## Running Tests

From the project root:

```bash
python -m pytest -v
```

## Dataset

The included candidate profiles, jobs, and application outcomes are synthetically generated. They are not real candidate records or actual hiring outcomes.

## Limitations

- Matching scores are heuristic estimates, not predictions of hiring success.
- Skill detection relies on supported keywords.
- Keyword detection does not prove that a candidate genuinely possesses a skill.
- The system is not a replacement for human review.
- Synthetic data does not establish real-world model performance.

## Privacy

The prototype processes uploaded resumes for analysis and does not provide persistent resume storage. Never upload private resumes or sensitive personal documents to this public repository.

## Future Improvements

- Semantic matching with embedding models
- Improved skill extraction and contextual understanding
- More detailed matching explanations
- Database integration
- Authentication and role-based access
- Evaluation using appropriately consented, representative data

## Disclaimer

This is an educational portfolio prototype. Its matching scores should not be used as the sole basis for employment decisions.
