# app.py
# Streamlit front end for the AI-Based Resume Screening and Skill Matching System
# Run with:  streamlit run app.py

import pandas as pd
import streamlit as st

from parser import extract_text
from matcher import screen
import database as db

st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")
db.init_db()


def chips(skills, colour):
    """Show a list of skills as small coloured tags."""
    if not skills:
        return "<i>None</i>"
    return " ".join(
        f"<span style='background:{colour};color:white;padding:3px 9px;"
        f"border-radius:12px;margin:2px;display:inline-block;font-size:13px'>{s}</span>"
        for s in skills)


st.sidebar.title("📄 Resume Screener")
page = st.sidebar.radio("Go to", ["Screen Resumes", "Screening History", "About"])
st.sidebar.markdown("---")
st.sidebar.caption("AI-Based Resume Screening and Skill Matching System")

# ------------------------------------------------------------------ #
if page == "Screen Resumes":
    st.title("AI-Based Resume Screening and Skill Matching")
    st.write("Paste a job description, upload the resumes and the system will "
             "rank the candidates by how well they match.")

    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("1. Job Description")
        job_title = st.text_input("Job title", placeholder="e.g. Python Developer")
        jd_text = st.text_area("Job description", height=260,
                               placeholder="Paste the full job description here...")
    with col2:
        st.subheader("2. Upload Resumes")
        files = st.file_uploader("Resumes (PDF or TXT)", type=["pdf", "txt"],
                                 accept_multiple_files=True)
        skill_weight = st.slider("Weight given to skill match (%)", 0, 100, 70, step=5,
                                 help="The remaining weight goes to overall text similarity")
        if files:
            st.success(f"{len(files)} resume(s) uploaded")

    if st.button("Screen Candidates", type="primary"):
        if not jd_text.strip():
            st.error("Please enter a job description first.")
        elif not files:
            st.error("Please upload at least one resume.")
        else:
            resumes, failed = [], []
            for f in files:
                try:
                    resumes.append((f.name, extract_text(f.name, f.getvalue())))
                except Exception:
                    failed.append(f.name)
            for name in failed:
                st.warning(f"Could not read {name}, skipping it.")

            if resumes:
                with st.spinner("Analysing resumes..."):
                    jd_skills, results = screen(jd_text, resumes, skill_weight / 100)
                db.save_run(job_title or "Untitled Job", jd_text, jd_skills, results)
                st.session_state["jd_skills"] = jd_skills
                st.session_state["results"] = results

    if "results" in st.session_state:
        jd_skills = st.session_state["jd_skills"]
        results = st.session_state["results"]

        st.markdown("---")
        st.subheader("3. Results")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Resumes screened", len(results))
        m2.metric("Job requirements found", len(jd_skills))
        m3.metric("Top score", f"{results[0]['final_score']:.1f}%")
        m4.metric("Average score",
                  f"{sum(r['final_score'] for r in results) / len(results):.1f}%")

        st.markdown("**Skills required by the job:** " + chips(jd_skills, "#4a6fa5"),
                    unsafe_allow_html=True)

        table = pd.DataFrame([{
            "Rank": r["rank"], "Candidate": r["name"],
            "Final Score (%)": r["final_score"], "Skill Match (%)": r["skill_score"],
            "Text Similarity (%)": r["text_score"],
            "Matched": f"{len(r['matched'])}/{len(jd_skills)}",
            "Experience (yrs)": r["experience"], "Verdict": r["verdict"],
        } for r in results])
        st.markdown("#### Candidate Ranking")
        st.dataframe(table, hide_index=True, use_container_width=True)

        st.markdown("#### Score Comparison")
        st.bar_chart(table.set_index("Candidate")[["Skill Match (%)", "Text Similarity (%)",
                                                   "Final Score (%)"]],
                     stack=False, height=380)

        st.markdown("#### Candidate Details")
        for r in results:
            with st.expander(f"#{r['rank']}  {r['name']}  —  {r['final_score']}%  ({r['verdict']})"):
                c1, c2 = st.columns(2)
                c1.write(f"**Email:** {r['email'] or '-'}")
                c1.write(f"**Phone:** {r['phone'] or '-'}")
                c2.write(f"**Degree:** {', '.join(r['degrees']) or '-'}")
                c2.write(f"**Experience:** {r['experience']} years")
                st.markdown("**Matching skills:** " + chips(r["matched"], "#2e8b57"),
                            unsafe_allow_html=True)
                st.markdown("**Missing skills:** " + chips(r["missing"], "#c0392b"),
                            unsafe_allow_html=True)
                st.markdown("**Other skills:** " + chips(r["extra"], "#7f8c8d"),
                            unsafe_allow_html=True)

        csv = table.to_csv(index=False).encode("utf-8")
        st.download_button("Download results as CSV", csv, "screening_results.csv", "text/csv")

# ------------------------------------------------------------------ #
elif page == "Screening History":
    st.title("Screening History")
    jobs = db.get_jobs()
    if not jobs:
        st.info("No screenings saved yet.")
    else:
        options = {f"#{j[0]}  {j[1]}  ({j[2]}, {j[3]} candidates)": j[0] for j in jobs}
        choice = st.selectbox("Select a previous screening", list(options.keys()))
        rows = db.get_candidates(options[choice])
        hist = pd.DataFrame(rows, columns=["Rank", "Candidate", "Email", "Final Score (%)",
                                           "Skill Match (%)", "Text Similarity (%)",
                                           "Verdict", "Matched Skills", "Missing Skills"])
        st.dataframe(hist, hide_index=True, use_container_width=True)

# ------------------------------------------------------------------ #
else:
    st.title("About this project")
    st.write("""
This system reads resumes, finds the skills in them and compares them with a job
description. Each candidate gets two scores:

* **Skill Match** – the share of the job's required skills found in the resume.
* **Text Similarity** – TF-IDF cosine similarity between the resume and the job description.

The final score is a weighted mix of the two (70 : 30 by default). Results are stored
in a local SQLite database.

**Built with:** Python, PyMuPDF, scikit-learn, SQLite and Streamlit.
""")
