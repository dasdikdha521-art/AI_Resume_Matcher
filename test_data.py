import json

file_path = "dataset/[PUB] India_runs_data_and_ai_challenge/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

with open(file_path, "r", encoding="utf-8") as file:
    first_candidate = json.loads(file.readline())

print("Candidate ID:", first_candidate["candidate_id"])
print("Name:", first_candidate["profile"]["anonymized_name"])
print("Headline:", first_candidate["profile"]["headline"])
print("Experience:", first_candidate["profile"]["years_of_experience"])