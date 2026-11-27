# database.py
# Saves every screening run in a local SQLite file so it can be seen later.

import sqlite3
from datetime import datetime

DB_FILE = "screening.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def init_db():
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            job_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT NOT NULL,
            description TEXT NOT NULL,
            skills      TEXT,
            created_at  TEXT
        )""")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            cand_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id      INTEGER,
            name        TEXT,
            email       TEXT,
            file_name   TEXT,
            skill_score REAL,
            text_score  REAL,
            final_score REAL,
            matched     TEXT,
            missing     TEXT,
            verdict     TEXT,
            rank        INTEGER,
            FOREIGN KEY (job_id) REFERENCES jobs (job_id)
        )""")
    con.commit()
    con.close()


def save_run(title, jd_text, jd_skills, results):
    con = get_connection()
    cur = con.cursor()
    cur.execute("INSERT INTO jobs (title, description, skills, created_at) VALUES (?, ?, ?, ?)",
                (title, jd_text, ", ".join(jd_skills),
                 datetime.now().strftime("%Y-%m-%d %H:%M")))
    job_id = cur.lastrowid
    for r in results:
        cur.execute("""INSERT INTO candidates (job_id, name, email, file_name, skill_score,
                       text_score, final_score, matched, missing, verdict, rank)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (job_id, r["name"], r["email"], r["file"], r["skill_score"],
                     r["text_score"], r["final_score"], ", ".join(r["matched"]),
                     ", ".join(r["missing"]), r["verdict"], r["rank"]))
    con.commit()
    con.close()
    return job_id


def get_jobs():
    con = get_connection()
    rows = con.execute("""SELECT j.job_id, j.title, j.created_at, COUNT(c.cand_id)
                          FROM jobs j LEFT JOIN candidates c ON j.job_id = c.job_id
                          GROUP BY j.job_id ORDER BY j.job_id DESC""").fetchall()
    con.close()
    return rows


def get_candidates(job_id):
    con = get_connection()
    rows = con.execute("""SELECT rank, name, email, final_score, skill_score, text_score,
                          verdict, matched, missing FROM candidates
                          WHERE job_id = ? ORDER BY rank""", (job_id,)).fetchall()
    con.close()
    return rows
