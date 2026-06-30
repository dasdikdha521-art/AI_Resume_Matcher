import json
import csv
import os

from modules.candidate_parser import CandidateParser
from modules.scorers.final_scorer import FinalScorer


# -----------------------------
# PATHS
# -----------------------------

CANDIDATE_FILE = (
    "dataset/[PUB] India_runs_data_and_ai_challenge/"
    "[PUB] India_runs_data_and_ai_challenge/"
    "India_runs_data_and_ai_challenge/candidates.jsonl"
)


OUTPUT_FILE = "output/submission.csv"



# -----------------------------
# LOAD CANDIDATES
# -----------------------------

def load_candidates():

    candidates = []

    with open(
        CANDIDATE_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        for line in f:

            if line.strip():

                candidates.append(
                    json.loads(line)
                )

    return candidates



# -----------------------------
# REASON GENERATOR
# -----------------------------

def generate_reason(candidate, score):

    profile = candidate.get(
        "profile",
        {}
    )

    skills = [
        x.get("name","")
        for x in candidate.get("skills",[])
    ]

    skills_text = ", ".join(skills[:5])


    return (
        f"{profile.get('current_title','Candidate')} "
        f"with {profile.get('years_of_experience',0)} years "
        f"of experience. "
        f"Relevant skills include {skills_text}. "
        f"Final matching score: {round(score,2)}."
    )



# -----------------------------
# MAIN RANKING
# -----------------------------

def main():

    print("Loading candidates...")

    candidates = load_candidates()

    print(
        "Candidates loaded:",
        len(candidates)
    )


    parser = CandidateParser()

    scorer = FinalScorer()


    ranked = []


    print("Scoring candidates...")


    for candidate in candidates:


        parsed = parser.parse(candidate)


        score = scorer.score(candidate)


        ranked.append(
            (
                candidate,
                score
            )
        )



    print("Sorting...")


    ranked.sort(
        key=lambda x:x[1],
        reverse=True
    )


    top100 = ranked[:100]


    os.makedirs(
        "output",
        exist_ok=True
    )


    print(
        "Creating submission..."
    )


    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as f:


        writer = csv.writer(f)


        writer.writerow(
            [
                "candidate_id",
                "rank",
                "score",
                "reasoning"
            ]
        )


        rank = 1


        for candidate, score in top100:

            writer.writerow(
                [
                    candidate.get(
                        "candidate_id"
                    ),

                    rank,

                    round(score,4),

                    generate_reason(
                        candidate,
                        score
                    )
                ]
            )

            rank += 1



    print(
        "DONE!"
    )

    print(
        "Saved:",
        OUTPUT_FILE
    )



if __name__ == "__main__":

    main()