from docx import Document

class JobLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load_job_description(self):

        document = Document(self.file_path)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text