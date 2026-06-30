class SkillScorer:

    def __init__(self):
        self.required_skills = [
            "python",
            "embeddings",
            "retrieval",
            "ranking",
            "search",
            "vector",
            "milvus",
            "pinecone",
            "weaviate",
            "faiss",
            "elasticsearch",
            "machine learning",
            "ml",
            "nlp",
            "llm",
            "fine-tuning",
            "lora",
            "qlora",
            "pytorch",
            "tensorflow"
        ]

        self.high_priority = [
            "embeddings",
            "retrieval",
            "ranking",
            "vector database",
            "milvus",
            "faiss",
            "search"
        ]


    def score(self, candidate):

        score = 0

        text = ""

        profile = candidate.get("profile", {})
        text += profile.get("headline", "")
        text += profile.get("summary", "")

        for item in candidate.get("skills", []):
            text += item.get("name", "")

        for job in candidate.get("career_history", []):
            text += job.get("description", "")
            text += job.get("title", "")

        text = text.lower()


        # normal skill matches
        for skill in self.required_skills:
            if skill in text:
                score += 2


        # important JD skills
        for skill in self.high_priority:
            if skill in text:
                score += 5


        # cap score
        if score > 35:
            score = 35


        return score