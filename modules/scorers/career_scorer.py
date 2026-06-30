class CareerScorer:

    def score(self, candidate):

        score = 0

        profile = candidate.get("profile", {})
        history = candidate.get("career_history", [])


        text = ""

        for job in history:
            text += job.get("description", "")
            text += job.get("title", "")

        text = text.lower()


        # Product engineering / AI system experience
        keywords = [
            "production",
            "retrieval",
            "ranking",
            "recommendation",
            "search",
            "machine learning",
            "ml",
            "ai",
            "pipeline",
            "model",
            "deployment",
            "inference",
            "embedding"
        ]


        for word in keywords:
            if word in text:
                score += 1


        # Avoid pure consulting-only profile
        company = profile.get(
            "current_company",
            ""
        ).lower()

        consulting = [
            "tcs",
            "infosys",
            "wipro",
            "accenture",
            "cognizant",
            "capgemini"
        ]

        if any(x in company for x in consulting):
            score -= 3


        if score < 0:
            score = 0

        if score > 20:
            score = 20


        return score