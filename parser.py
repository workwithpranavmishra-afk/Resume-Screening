# parser.py
# Reads the text out of uploaded resume files and cleans it.

import re
import pymupdf as fitz  # PyMuPDF


def extract_text_from_pdf(file_bytes):
    """Open a PDF from raw bytes and return all of its text."""
    text = ""
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        for page in doc:
            text += page.get_text() + "\n"
    return text


def extract_text(file_name, file_bytes):
    """Pick the right reader based on the file extension."""
    name = file_name.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(file_bytes)
    if name.endswith(".txt"):
        return file_bytes.decode("utf-8", errors="ignore")
    raise ValueError("Only PDF and TXT files are supported")


def clean_text(text):
    """Lowercase the text and remove symbols we do not need.
    Characters like + # . / - are kept because skills such as
    C++, C#, Node.js and CI/CD depend on them."""
    text = text.lower()
    text = re.sub(r"\S+@\S+", " ", text)            # e-mail ids
    text = re.sub(r"http\S+|www\.\S+", " ", text)   # links
    text = re.sub(r"[^a-z0-9+#./\-\s]", " ", text)  # other symbols
    text = re.sub(r"\s+", " ", text)                # extra spaces
    return text.strip()
