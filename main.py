from modules.candidate_loader import CandidateLoader
import json

file_path = "dataset/[PUB] India_runs_data_and_ai_challenge/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

loader = CandidateLoader(file_path)

all_candidates = list(loader.load_candidates())

candidate = all_candidates[0]


candidate_summary = {
    "candidate_id": candidate["candidate_id"],
    "name": candidate["profile"]["anonymized_name"],
    "title": candidate["profile"]["current_title"],
    "experience": candidate["profile"]["years_of_experience"],
    "location": candidate["profile"]["location"],
    "skills": [
        skill["name"] 
        for skill in candidate["skills"]
    ]
}


with open("candidate_summary.json", "w", encoding="utf-8") as f:
    json.dump(candidate_summary, f, indent=4)


print("Candidate summary created successfully")
print(candidate_summary)