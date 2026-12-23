
import json

from matcher.data_gen import generate_datasets


def test_dataset_record_counts():
    candidates, jobs, applications = generate_datasets(seed=42)

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200


def test_candidate_ids_are_unique():
    candidates, _, _ = generate_datasets(seed=42)

    candidate_ids = [
        candidate["candidate_id"]
        for candidate in candidates
    ]

    assert len(candidate_ids) == len(set(candidate_ids))


def test_job_ids_are_unique():
    _, jobs, _ = generate_datasets(seed=42)

    job_ids = [job["job_id"] for job in jobs]

    assert len(job_ids) == len(set(job_ids))


def test_application_references_are_valid():
    candidates, jobs, applications = generate_datasets(seed=42)

    candidate_ids = {
        candidate["candidate_id"] for candidate in candidates
    }
    job_ids = {job["job_id"] for job in jobs}

    for application in applications:
        assert application["candidate_id"] in candidate_ids
        assert application["job_id"] in job_ids


def test_application_pairs_are_unique():
    _, _, applications = generate_datasets(seed=42)

    pairs = [
        (app["candidate_id"], app["job_id"])
        for app in applications
    ]

    assert len(pairs) == len(set(pairs))


def test_generated_data_is_reproducible():
    first = generate_datasets(seed=42)
    second = generate_datasets(seed=42)

    assert first == second


def test_generated_records_are_valid_json():
    candidates, jobs, applications = generate_datasets(seed=42)

    for record in candidates + jobs + applications:
        assert isinstance(json.loads(json.dumps(record)), dict)
