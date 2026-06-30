from modules.candidate_scorer import CandidateScorer
import json


# Load candidate summary
with open("candidate_summary.json", "r") as f:
    candidate = json.load(f)


scorer = CandidateScorer()

score = scorer.score(candidate)


print("Candidate:")
print(candidate["name"])

print("Experience Score:")
print(score)