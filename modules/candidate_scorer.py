class CandidateScorer:

    def score(self, candidate):

        score = 0

        # Experience Score
        experience = candidate.get("experience")

        if experience is not None:

            if experience >= 5:
                score += 30

            elif experience >= 3:
                score += 20

            else:
                score += 10

        return score