from matcher.matching import (
    normalize_skill,
    calculate_skill_match,
)


def test_skill_normalization():
    assert normalize_skill("PYTHON") == "python"
    assert normalize_skill("ML") == "machine learning"
    assert normalize_skill("Fast API") == "fastapi"


def test_perfect_skill_match():
    candidate = {
        "skills": ["Python", "SQL", "Machine Learning"]
    }

    job = {
        "required_skills": ["Python", "SQL"],
        "preferred_skills": ["Machine Learning"],
    }

    result = calculate_skill_match(candidate, job)

    assert result["match_score"] == 100.0


def test_missing_required_skill():
    candidate = {
        "skills": ["Python"]
    }

    job = {
        "required_skills": ["Python", "SQL"],
        "preferred_skills": [],
    }

    result = calculate_skill_match(candidate, job)

    assert result["match_score"] == 40.0
    assert result["missing_required_skills"] == ["sql"]


def test_no_matching_skills():
    candidate = {
        "skills": ["Excel"]
    }

    job = {
        "required_skills": ["Python", "SQL"],
        "preferred_skills": ["Machine Learning"],
    }

    result = calculate_skill_match(candidate, job)

    assert result["match_score"] == 0.0