import json

class CandidateLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load_candidates(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    yield json.loads(line)