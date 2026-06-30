class ExperienceScorer:

    def score(self, candidate):

        score = 0

        profile = candidate.get("profile", {})

        experience = profile.get("years_of_experience", 0)


        # JD prefers 5-9 years
        if 5 <= experience <= 9:
            score += 20

        elif 3 <= experience < 5:
            score += 14

        elif 9 < experience <= 12:
            score += 12

        elif experience > 12:
            score += 8

        else:
            score += 5


        return score