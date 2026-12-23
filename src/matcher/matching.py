ALIASES = {
    "pyhton": "python",
    "py": "python",
    "ml": "machine learning",
    "ms excel": "excel",
    "fast api": "fastapi",
}


def normalize_skill(skill):
    """Normalize spelling and capitalization variations."""
    normalized = skill.strip().lower()
    return ALIASES.get(normalized, normalized)


def calculate_skill_match(candidate, job):
    """Calculate compatibility between candidate and job skills."""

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

    matched_required = candidate_skills & required_skills
    missing_required = required_skills - candidate_skills
    matched_preferred = candidate_skills & preferred_skills

    required_score = (
        len(matched_required) / len(required_skills)
        if required_skills else 0
    )

    preferred_score = (
        len(matched_preferred) / len(preferred_skills)
        if preferred_skills else 0
    )

    final_score = 0.8 * required_score + 0.2 * preferred_score

    return {
        "match_score": round(final_score * 100, 2),
        "required_match_percentage": round(required_score * 100, 2),
        "preferred_match_percentage": round(preferred_score * 100, 2),
        "matched_required_skills": sorted(matched_required),
        "missing_required_skills": sorted(missing_required),
        "matched_preferred_skills": sorted(matched_preferred),
    }
import math
import re
from collections import Counter


def tokenize(text):
    """Convert text into lowercase word tokens."""
    return re.findall(r"\b[a-zA-Z0-9+#.]+\b", text.lower())


def calculate_text_similarity(candidate, job):
    """
    Calculate TF-IDF cosine similarity between resume text
    and job information. Returns a score from 0 to 100.
    """

    resume_text = candidate.get("resume_text", "").strip()

    if not resume_text:
        resume_text = " ".join(candidate.get("skills", []))

    job_text = " ".join([
        job.get("title", ""),
        " ".join(job.get("required_skills", [])),
        " ".join(job.get("preferred_skills", [])),
    ]).strip()

    if not resume_text or not job_text:
        return 0.0

    documents = [
        tokenize(resume_text),
        tokenize(job_text),
    ]

    if not documents[0] or not documents[1]:
        return 0.0

    document_count = len(documents)

    vocabulary = set(documents[0]) | set(documents[1])

    idf = {}

    for word in vocabulary:
        containing_documents = sum(
            1 for document in documents if word in document
        )

        idf[word] = math.log(
            (1 + document_count) / (1 + containing_documents)
        ) + 1

    vectors = []

    for document in documents:
        frequencies = Counter(document)
        total_words = len(document)

        vector = {}

        for word, frequency in frequencies.items():
            tf = frequency / total_words
            vector[word] = tf * idf[word]

        vectors.append(vector)

    dot_product = sum(
        vectors[0].get(word, 0) * vectors[1].get(word, 0)
        for word in vocabulary
    )

    norm_a = math.sqrt(sum(value ** 2 for value in vectors[0].values()))
    norm_b = math.sqrt(sum(value ** 2 for value in vectors[1].values()))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    similarity = dot_product / (norm_a * norm_b)

    return round(similarity * 100, 2)
def rank_candidate(candidate, job):
    """
    Combine skill matching and text similarity
    to produce an explainable candidate ranking.
    """

    skill_result = calculate_skill_match(candidate, job)

    text_score = calculate_text_similarity(candidate, job)

    final_score = (
        0.70 * skill_result["match_score"]
        + 0.30 * text_score
    )

    explanations = []

    if skill_result["matched_required_skills"]:
        explanations.append(
            "Matched required skills: "
            + ", ".join(skill_result["matched_required_skills"])
        )

    if skill_result["missing_required_skills"]:
        explanations.append(
            "Missing required skills: "
            + ", ".join(skill_result["missing_required_skills"])
        )

    if skill_result["matched_preferred_skills"]:
        explanations.append(
            "Matched preferred skills: "
            + ", ".join(skill_result["matched_preferred_skills"])
        )

    if not explanations:
        explanations.append("No matching skills identified.")

    return {
        "candidate_id": candidate.get("candidate_id"),
        "final_score": round(final_score, 2),
        "skill_score": skill_result["match_score"],
        "text_similarity": text_score,
        "matched_required_skills": skill_result[
            "matched_required_skills"
        ],
        "missing_required_skills": skill_result[
            "missing_required_skills"
        ],
        "matched_preferred_skills": skill_result[
            "matched_preferred_skills"
        ],
        "explanations": explanations,
    }


def rank_candidates(candidates, job):
    """
    Rank multiple candidates against one job,
    from highest to lowest matching score.
    """

    results = [
        rank_candidate(candidate, job)
        for candidate in candidates
    ]

    return sorted(
        results,
        key=lambda result: result["final_score"],
        reverse=True,
    )