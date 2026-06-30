from modules.job_loader import JobLoader


file_path = r"C:\Users\dasdi\OneDrive\Documents\AI_Resume_Matcher\dataset\[PUB] India_runs_data_and_ai_challenge\[PUB] India_runs_data_and_ai_challenge\India_runs_data_and_ai_challenge\job_description.docx"


loader = JobLoader(file_path)

job_text = loader.load_job_description()

print("Job description loaded successfully")
print(job_text)