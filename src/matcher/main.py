
import re
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from matcher.matching import rank_candidate
from matcher.resume_parser import extract_resume_text


app = FastAPI(
    title="Resume Matcher AI",
    description="An explainable resume-to-job matching API.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_FILE_SIZE = 5 * 1024 * 1024


SUPPORTED_SKILLS = [
    # Programming
    "python",
    "sql",
    "javascript",

    # Data science and AI
    "data analysis",
    "machine learning",
    "machine learning fundamentals",
    "deep learning",
    "generative ai",
    "retrieval-augmented generation",
    "rag",
    "pandas",
    "numpy",

    # Backend and APIs
    "fastapi",
    "api integration",
    "pydantic",
    "uvicorn",
    "postman",

    # Frontend
    "html",
    "css",
    "react",

    # Tools and databases
    "git",
    "github",
    "mysql",
    "sqlite",
    "postgresql",
]


def extract_skills(text):
    """Identify supported skills mentioned in resume text."""
    normalized_text = text.lower()
    found_skills = []

    for skill in SUPPORTED_SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, normalized_text):
            found_skills.append(skill)

    return found_skills


def parse_skill_list(value):
    """Convert comma-separated skills into a clean list."""
    return [
        skill.strip()
        for skill in value.split(",")
        if skill.strip()
    ]


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_title: str = Form(...),
    required_skills: str = Form(...),
    preferred_skills: str = Form(""),
):
    """Analyze an uploaded resume against a job description."""

    extension = Path(resume.filename or "").suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX resumes are supported.",
        )

    file_content = await resume.read(MAX_FILE_SIZE + 1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Resume file must be 5 MB or smaller.",
        )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded resume is empty.",
        )

    required = parse_skill_list(required_skills)
    preferred = parse_skill_list(preferred_skills)

    if not job_title.strip():
        raise HTTPException(
            status_code=400,
            detail="Job title cannot be empty.",
        )

    if not required:
        raise HTTPException(
            status_code=400,
            detail="Please provide at least one required skill.",
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False,
        ) as temp_file:
            temp_file.write(file_content)
            temp_path = Path(temp_file.name)

        resume_text = extract_resume_text(temp_path)

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Could not read resume: {error}",
        ) from error

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()

    if not resume_text:
        raise HTTPException(
            status_code=422,
            detail="No readable text found in the resume.",
        )

    candidate_skills = extract_skills(resume_text)

    candidate = {
        "candidate_id": "UPLOADED-RESUME",
        "skills": candidate_skills,
        "resume_text": resume_text,
    }

    job = {
        "job_id": "USER-JOB",
        "title": job_title.strip(),
        "required_skills": required,
        "preferred_skills": preferred,
    }

    result = rank_candidate(candidate, job)

    return {
        "message": "Resume analyzed successfully.",
        "candidate_skills": candidate_skills,
        "resume_text_length": len(resume_text),
        "result": result,
        "scoring_note": (
            "Scores are heuristic matching estimates, "
            "not predictions of hiring outcomes."
        ),
    }
