class LocationScorer:

    def score(self, candidate):

        score = 0

        profile = candidate.get("profile", {})

        location = profile.get("location", "").lower()
        country = profile.get("country", "").lower()


        # Preferred cities from JD
        if any(city in location for city in [
            "pune",
            "noida",
            "delhi",
            "delhi ncr",
            "hyderabad",
            "mumbai"
        ]):
            score += 10


        # India preference
        elif country == "india":
            score += 7


        # Outside India
        else:
            score += 3


        # Relocation signal
        redrob = candidate.get("redrob_signals", {})

        if redrob.get("willing_to_relocate") is True:
            score += 2


        if score > 10:
            score = 10


        return score