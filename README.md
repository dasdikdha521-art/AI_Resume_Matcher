# AI Resume Matcher

## 📌 Project Overview

AI Resume Matcher is a Python-based candidate recommendation system developed for the **India Runs Data & AI Challenge**. The project analyzes candidate profiles against a job description, computes relevance scores, ranks candidates based on their suitability, and generates a submission file in the required format.

---

## 🎯 Objective

The objective of this project is to automate the candidate shortlisting process by evaluating resumes against job requirements and producing a ranked list of the most suitable candidates.

---

## ✨ Features

- Reads candidate information from the provided dataset.
- Processes job descriptions and candidate data.
- Scores candidates using predefined matching criteria.
- Generates ranked recommendations.
- Produces the final submission file for evaluation.

---

## 🛠️ Technologies Used

- Python 3
- JSON
- File Handling
- Lists
- Dictionaries
- String Processing
- Modular Programming

---

## 📁 Project Structure

```
AI_Resume_Matcher/
│
├── dataset/                 # Challenge dataset
├── models/                  # Data models
├── modules/                 # Core project modules
├── output/                  # Generated submission file
├── utils/                   # Utility functions
├── main.py                  # Main program
├── rank.py                  # Candidate ranking logic
├── score_test.py            # Score testing
├── job_test.py              # Job testing
├── test_data.py             # Dataset testing
├── README.md                # Project documentation
└── .gitignore
```

---

## ⚙️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/dasdikdha521-art/AI_Resume_Matcher.git
```

### 2. Move into the project directory

```bash
cd AI_Resume_Matcher
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

*(Install the required libraries manually if a requirements.txt file is not available.)*

### 4. Run the project

```bash
python main.py
```

---

## 📤 Output

The program generates the ranked candidate list in the **output** folder as:

```
output/submission.csv
```

---

## 📊 Workflow

1. Load candidate dataset
2. Read job description
3. Extract relevant information
4. Compute matching scores
5. Rank candidates
6. Generate submission file

---

## 🚀 Future Improvements

- Resume parsing using NLP
- Semantic similarity using transformer models
- Web-based dashboard
- Interactive candidate filtering
- Visualization of ranking scores

---

## 👩‍💻 Author

**Ankita Das**

Developed as part of the **India Runs Data & AI Challenge**.

---

