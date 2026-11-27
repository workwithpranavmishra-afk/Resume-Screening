# matcher.py
# Compares every resume with the job description and gives a score.

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from parser import clean_text
from extractor import (extract_skills, group_alternatives, extract_degrees, extract_experience,
                       extract_email, extract_phone, extract_name)


def text_similarity(jd_clean, resume_cleans):
    """TF-IDF + cosine similarity between the JD and each resume.
    Returns one value between 0 and 1 for every resume."""
    docs = [jd_clean] + resume_cleans
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2),
                                 sublinear_tf=True)
    matrix = vectorizer.fit_transform(docs)
    sims = cosine_similarity(matrix[0:1], matrix[1:])
    return sims[0].tolist()


def skill_match(jd_groups, resume_skills):
    """A requirement (group) is satisfied if the resume has any skill in it."""
    matched, missing = [], []
    for group in jd_groups:
        label = " / ".join(group)
        if any(s in resume_skills for s in group):
            matched.append(label)
        else:
            missing.append(label)
    jd_all = {s for g in jd_groups for s in g}
    extra = [s for s in resume_skills if s not in jd_all]
    score = len(matched) / len(jd_groups) * 100 if jd_groups else 0
    return matched, missing, extra, score


def verdict(score):
    # TF-IDF similarity between a full resume and a short JD is usually
    # low (0.05 - 0.30), so the cut-offs are set a little lower than 75/50
    if score >= 60:
        return "Strong Match"
    if score >= 35:
        return "Moderate Match"
    return "Weak Match"


def screen(jd_text, resumes, skill_weight=0.7):
    """resumes is a list of (file_name, raw_text).
    Returns the job requirements and a list of result dictionaries
    sorted from best to worst match."""
    jd_clean = clean_text(jd_text)
    jd_skills = extract_skills(jd_clean)
    jd_groups = group_alternatives(jd_clean, jd_skills)

    cleans = [clean_text(raw) for _, raw in resumes]
    sims = text_similarity(jd_clean, cleans)

    results = []
    for (file_name, raw), clean, sim in zip(resumes, cleans, sims):
        r_skills = extract_skills(clean)
        matched, missing, extra, s_score = skill_match(jd_groups, r_skills)
        t_score = sim * 100
        final = skill_weight * s_score + (1 - skill_weight) * t_score
        results.append({
            "file": file_name,
            "name": extract_name(raw),
            "email": extract_email(raw),
            "phone": extract_phone(raw),
            "degrees": extract_degrees(clean),
            "experience": extract_experience(clean),
            "skills": r_skills,
            "matched": matched,
            "missing": missing,
            "extra": extra,
            "skill_score": round(s_score, 2),
            "text_score": round(t_score, 2),
            "final_score": round(final, 2),
            "verdict": verdict(final),
        })

    results.sort(key=lambda r: r["final_score"], reverse=True)
    for rank, r in enumerate(results, start=1):
        r["rank"] = rank
    jd_requirements = [" / ".join(g) for g in jd_groups]
    return jd_requirements, results
