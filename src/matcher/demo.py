import json
from pathlib import Path

from matcher.matching import rank_candidates


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "synthetic"


def load_jsonl(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def main():
    candidates = load_jsonl(DATA_DIR / "candidates.jsonl")
    jobs = load_jsonl(DATA_DIR / "jobs.jsonl")

    job = jobs[0]

    results = rank_candidates(candidates, job)

    print("\nRESUME MATCHER AI")
    print("=" * 55)
    print(f"Job: {job['title']}")
    print(f"Job ID: {job['job_id']}")
    print(f"Candidates evaluated: {len(candidates)}")
    print("\nTOP 5 MATCHING CANDIDATES")
    print("=" * 55)

    for position, result in enumerate(results[:5], start=1):
        print(f"\nRank: {position}")
        print(f"Candidate: {result['candidate_id']}")
        print(f"Final Score: {result['final_score']}%")
        print(f"Skill Score: {result['skill_score']}%")
        print(f"Text Similarity: {result['text_similarity']}%")

        print(
            "Matched Skills:",
            ", ".join(result["matched_required_skills"]) or "None"
        )

        print(
            "Missing Skills:",
            ", ".join(result["missing_required_skills"]) or "None"
        )


if __name__ == "__main__":
    main()