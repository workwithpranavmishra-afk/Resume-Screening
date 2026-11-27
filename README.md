# Resume-Screening
Upload resumes, paste a job description, and get candidates ranked by how well they fit. Shows matching and missing skills for each person, so you know why they scored the way they did. Built with Python, Streamlit, Scikit-learn and SQLite.
# AI Resume Screening and Skill Matching System

Going through a stack of resumes by hand takes forever, and it's easy to miss a good candidate when you're on resume number 40. This project does the first pass for you.

Paste in a job description, upload a batch of resumes as PDFs, and the app reads them all, scores each candidate against the role, and ranks them from best fit to weakest. For every candidate you can see which required skills they have and which ones they're missing, so you know why they scored the way they did.

## What it does

- Reads text out of PDF resumes
- Pulls out skills, education, experience, and contact details
- Scores each resume against the job description using TF-IDF and cosine similarity, combined with a skill match score
- Ranks candidates and gives a simple verdict on how suitable they are
- Shows matched skills, missing skills, and extra skills for each person
- Saves every screening run in a local SQLite database so results aren't lost

## Built with

Python, Streamlit, Scikit-learn, PyMuPDF, SQLite, Pandas, and basic NLP techniques.

## How to run it

    pip install -r requirements.txt
    streamlit run app.py

Then open http://localhost:8501 in your browser, paste the job description from `sample_data/job_description.txt`, upload the sample PDFs from the same folder, and click **Screen Candidates**.

The `screening.db` file is created automatically the first time you run it.

## Project structure

- `app.py` is the Streamlit interface
- `parser.py` handles PDF reading and text cleaning
- `extractor.py` pulls out skills, degrees, experience, and contact info
- `matcher.py` does the scoring and ranking
- `skills_db.py` holds the skills list used for matching
- `database.py` handles saving results to SQLite
- `sample_data/` has eight sample resumes and a sample job description to try it with

## Why I built it

I wanted to show a practical use of AI in hiring, where the boring first screening step can be automated while a human still makes the final call. The tool is meant to help recruiters save time, not replace their judgment.
