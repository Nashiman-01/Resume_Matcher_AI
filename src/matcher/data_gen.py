
import argparse
import json
import random
from datetime import date, datetime, time, timedelta
from pathlib import Path


AS_OF_DATE = date(2026, 12, 23)

CITIES = [
    "Islamabad", "Lahore", "Karachi", "Peshawar",
    "Chitral", "Quetta", "Rawalpindi", "Faisalabad",
]

SKILL_VARIANTS = {
    "python": ["Python", "python", "PYTHON", "pyhton"],
    "machine learning": [
        "Machine Learning", "machine learning", "ML"
    ],
    "sql": ["SQL", "sql", "Sql"],
    "pandas": ["Pandas", "pandas"],
    "fastapi": ["FastAPI", "fastapi", "Fast API"],
    "data analysis": ["Data Analysis", "data analysis"],
    "deep learning": ["Deep Learning", "deep learning"],
    "communication": ["Communication", "communication"],
    "git": ["Git", "GIT", "git"],
    "excel": ["Excel", "excel", "MS Excel"],
}

SKILLS = list(SKILL_VARIANTS.keys())


def random_timestamp(rng, start_date, end_date):
    """Generate a random timestamp between two dates."""
    days = (end_date - start_date).days
    random_day = start_date + timedelta(days=rng.randint(0, days))

    random_time = time(
        hour=rng.randint(8, 18),
        minute=rng.randint(0, 59),
    )

    return datetime.combine(random_day, random_time).isoformat()


def messy_skills(skills, rng):
    """Return skills with realistic spelling and capitalization variations."""
    return [
        rng.choice(SKILL_VARIANTS[skill])
        for skill in skills
    ]


def generate_candidates(rng, count=300):
    candidates = []

    for number in range(1, count + 1):
        experience = rng.randint(0, 12)
        skills = rng.sample(SKILLS, k=rng.randint(3, 7))
        raw_skills = messy_skills(skills, rng)

        resume_text = (
            f"Candidate with {experience} years of experience. "
            f"Technical skills include: {', '.join(raw_skills)}. "
            f"Interested in software development and data-related roles."
        )

        candidates.append({
            "candidate_id": f"CAND-{number:04d}",
            "city": rng.choice(CITIES),
            "years_experience": experience,
            "skills": raw_skills,
            "resume_text": resume_text,
        })

    return candidates


def generate_jobs(rng, count=60):
    jobs = []
    start_date = AS_OF_DATE - timedelta(days=182)

    for number in range(1, count + 1):
        required = rng.sample(SKILLS, k=rng.randint(2, 4))
        remaining = [skill for skill in SKILLS if skill not in required]
        preferred = rng.sample(
            remaining,
            k=min(rng.randint(1, 3), len(remaining)),
        )

        created_at = random_timestamp(
            rng, start_date, AS_OF_DATE
        )

        jobs.append({
            "job_id": f"JOB-{number:04d}",
            "title": rng.choice([
                "Junior Python Developer",
                "Data Analyst",
                "Machine Learning Engineer",
                "Backend Developer",
                "AI Engineer",
                "Software Engineer",
            ]),
            "required_skills": messy_skills(required, rng),
            "preferred_skills": messy_skills(preferred, rng),
            "created_at": created_at,
        })

    return jobs

def normalize_skill(skill):
    """Normalize common skill spelling and capitalization variations."""
    aliases = {
        "pyhton": "python",
        "py": "python",
        "ml": "machine learning",
        "ms excel": "excel",
        "fast api": "fastapi",
    }

    normalized = skill.strip().lower()
    return aliases.get(normalized, normalized)


def calculate_match_score(candidate, job):
    """Calculate candidate suitability based on job skills."""

    candidate_skills = {
        normalize_skill(skill)
        for skill in candidate["skills"]
    }

    required_skills = {
        normalize_skill(skill)
        for skill in job["required_skills"]
    }

    preferred_skills = {
        normalize_skill(skill)
        for skill in job["preferred_skills"]
    }

    required_score = (
        len(candidate_skills & required_skills) / len(required_skills)
        if required_skills else 0
    )

    preferred_score = (
        len(candidate_skills & preferred_skills) / len(preferred_skills)
        if preferred_skills else 0
    )

    return 0.8 * required_score + 0.2 * preferred_score


def shortlist_probability(score):
    """Convert a matching score into a shortlisting probability."""
    import math

    return 1 / (1 + math.exp(-10 * (score - 0.65))) 

def generate_application_outcomes(
    rng, candidates, jobs, count=1200
):
    applications = []
    used_pairs = set()

    start_date = AS_OF_DATE - timedelta(days=182)

    # Only create applications after the relevant job was posted.
    while len(applications) < count:
        candidate = rng.choice(candidates)
        job = rng.choice(jobs)

        pair = (candidate["candidate_id"], job["job_id"])

        if pair in used_pairs:
            continue

        job_date = datetime.fromisoformat(
            job["created_at"]
        ).date()

        application_date = random_timestamp(
            rng,
            max(start_date, job_date),
            AS_OF_DATE,
        )

        used_pairs.add(pair)

        match_score = calculate_match_score(candidate, job)
        probability = shortlist_probability(match_score)
        shortlisted = int(rng.random() < probability)
        
        applications.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": application_date,
            "shortlisted": shortlisted,
        })

    return applications


def generate_datasets(seed=42):
    rng = random.Random(seed)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)
    applications = generate_application_outcomes(
        rng, candidates, jobs
    )

    return candidates, jobs, applications


def save_jsonl(records, filepath):
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with filepath.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record) + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Generate synthetic resume matching data."
    )
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    candidates, jobs, applications = generate_datasets(args.seed)

    output_dir = Path("data") / "synthetic"

    save_jsonl(candidates, output_dir / "candidates.jsonl")
    save_jsonl(jobs, output_dir / "jobs.jsonl")
    save_jsonl(
        applications,
        output_dir / "application_outcomes.jsonl",
    )

    print(f"Generated {len(candidates)} candidates.")
    print(f"Generated {len(jobs)} jobs.")
    print(f"Generated {len(applications)} application outcomes.")
    print(f"Files saved in: {output_dir}")


if __name__ == "__main__":
    main()
