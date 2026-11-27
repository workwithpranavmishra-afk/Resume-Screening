# extractor.py
# Pulls useful information (skills, degree, experience, contact details)
# out of the resume text.

import re
from skills_db import SKILLS, DEGREES


def _pattern(alias):
    # (?<![a-z0-9]) and (?![a-z0-9]) make sure we match whole words only,
    # so "java" does not match inside "javascript"
    return r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])"


def extract_skills(clean):
    """Return a sorted list of skills found in the cleaned text."""
    found = set()
    for skill, aliases in SKILLS.items():
        for alias in aliases:
            if re.search(_pattern(alias), clean):
                found.add(skill)
                break
    return sorted(found)


def group_alternatives(clean, skills):
    """Job descriptions often say things like 'Flask or FastAPI' or
    'TensorFlow / PyTorch'. In such cases the candidate needs only one of
    them, so the two skills are joined into one requirement (a group).
    Returns a list of tuples, e.g. [("Python",), ("FastAPI", "Flask")]."""
    groups = [{s} for s in skills]
    for a in skills:
        for b in skills:
            if a == b:
                continue
            for alias_a in SKILLS[a]:
                for alias_b in SKILLS[b]:
                    pat = _pattern(alias_a) + r"\s*(?:or|/)\s*" + _pattern(alias_b)
                    if re.search(pat, clean):
                        ga = next(g for g in groups if a in g)
                        gb = next(g for g in groups if b in g)
                        if ga is not gb:
                            ga |= gb
                            groups.remove(gb)
    return sorted(tuple(sorted(g)) for g in groups)


def extract_degrees(clean):
    found = []
    for degree, aliases in DEGREES.items():
        if any(re.search(_pattern(a), clean) for a in aliases):
            found.append(degree)
    return found


def extract_experience(clean):
    """Look for phrases like '2 years', '1.5 yrs' or '3+ years'
    and return the largest number found (0 if nothing is found)."""
    matches = re.findall(r"(\d+(?:\.\d+)?)\s*\+?\s*(?:years|year|yrs|yr)", clean)
    values = [float(m) for m in matches if float(m) < 40]
    return max(values) if values else 0.0


def extract_email(raw):
    m = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", raw)
    return m.group(0) if m else ""


def extract_phone(raw):
    m = re.search(r"(\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}", raw)
    return m.group(0) if m else ""


def extract_name(raw):
    """Most resumes start with the candidate's name, so we take the
    first short line that is not an e-mail or phone number."""
    for line in raw.splitlines():
        line = line.strip()
        if 2 < len(line) < 40 and "@" not in line and not any(c.isdigit() for c in line):
            return line.title()
    return "Unknown"
