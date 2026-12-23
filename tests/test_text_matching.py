from matcher.matching import calculate_text_similarity


def test_text_similarity_returns_valid_score():
    candidate = {
        "resume_text": "Python developer with experience in machine learning and SQL."
    }

    job = {
        "title": "Python Developer",
        "required_skills": ["Python", "SQL"],
        "preferred_skills": ["Machine Learning"],
    }

    score = calculate_text_similarity(candidate, job)

    assert 0 <= score <= 100


def test_similar_text_has_positive_score():
    candidate = {
        "resume_text": "Python developer with SQL and machine learning experience."
    }

    job = {
        "title": "Python Developer",
        "required_skills": ["Python", "SQL"],
        "preferred_skills": ["Machine Learning"],
    }

    score = calculate_text_similarity(candidate, job)

    assert score > 0


def test_empty_resume_returns_zero():
    candidate = {
        "resume_text": ""
    }

    job = {
        "title": "Python Developer",
        "required_skills": ["Python"],
        "preferred_skills": [],
    }

    assert calculate_text_similarity(candidate, job) == 0.0