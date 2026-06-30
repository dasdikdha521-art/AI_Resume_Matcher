class CandidateParser:

    def parse(self, candidate):

        profile = candidate.get("profile", {})

        return {
            "candidate_id": candidate.get("candidate_id"),
            "name": profile.get("anonymized_name"),
            "headline": profile.get("headline"),
            "summary": profile.get("summary"),
            "experience": profile.get("years_of_experience"),
            "current_title": profile.get("current_title"),
            "industry": profile.get("current_industry")
        }