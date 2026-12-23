from matcher.matching import rank_candidate, rank_candidates


def test_rank_candidate_returns_expected_fields():
    candidate = {
        "candidate_id": "CAND-001",
        "skills": ["Python", "SQL"],
        "resume_text": "Python developer experienced in SQL."
    }

    job = {
        "title": "Python Developer",
        "required_skills": ["Python", "SQL"],
        "preferred_skills": ["Machine Learning"]
    }

    result = rank_candidate(candidate, job)

    assert result["candidate_id"] == "CAND-001"
    assert 0 <= result["final_score"] <= 100
    assert "skill_score" in result
    assert "text_similarity" in result
    assert "explanations" in result


def test_candidate_ranking_is_descending():
    candidates = [
        {
            "candidate_id": "CAND-001",
            "skills": ["Excel"],
            "resume_text": "Excel spreadsheet user."
        },
        {
            "candidate_id": "CAND-002",
            "skills": ["Python", "SQL"],
            "resume_text": "Python developer with SQL experience."
        }
    ]

    job = {
        "title": "Python Developer",
        "required_skills": ["Python", "SQL"],
        "preferred_skills": []
    }

    results = rank_candidates(candidates, job)

    assert len(results) == 2
    assert results[0]["final_score"] >= results[1]["final_score"]
    assert results[0]["candidate_id"] == "CAND-002"


def test_missing_skills_are_explained():
    candidate = {
        "candidate_id": "CAND-003",
        "skills": ["Python"],
        "resume_text": "Python developer."
    }

    job = {
        "title": "Data Analyst",
        "required_skills": ["Python", "SQL"],
        "preferred_skills": []
    }

    result = rank_candidate(candidate, job)

    assert "sql" in result["missing_required_skills"]
    assert any(
        "Missing required skills" in explanation
        for explanation in result["explanations"]
    )