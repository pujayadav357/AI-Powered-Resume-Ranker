from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from werkzeug.utils import secure_filename
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pdfplumber
import pandas as pd
import os
import uuid

app = Flask(__name__)
app.secret_key = "secret"

UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

TECH_SKILLS = [
    "java",
    "python",
    "react",
    "ai",
    "machine learning",
    "sql",
    "spring boot",
    "javascript",
    "html",
    "css",
    "mongodb",
    "flask",
    "django",
    "nodejs",
    "aws",
    "docker"
]


def extract_text_from_pdf(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text


def keyword_score(resume_text, keywords):

    resume_text = resume_text.lower()

    matched = 0

    for keyword in keywords:
        if keyword.lower() in resume_text:
            matched += 1

    if len(keywords) == 0:
        return 0

    return matched / len(keywords)


def extract_skills(text):

    found = []

    text = text.lower()

    for skill in TECH_SKILLS:
        if skill in text:
            found.append(skill)

    return ", ".join(found)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/rank", methods=["POST"])
def rank():

    jd_text = request.form.get("jd_text")

    extra_keywords = request.form.get("extra_keywords", "")

    alpha = float(request.form.get("alpha", 0.7))

    uploaded_files = request.files.getlist("resumes")

    if not uploaded_files:
        flash("Please upload resumes.")
        return redirect(url_for("index"))

    keywords = [k.strip() for k in extra_keywords.split(",") if k.strip()]

    resume_texts = []
    filenames = []

    for file in uploaded_files:

        if file.filename == "":
            continue

        filename = secure_filename(file.filename)

        file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

        file.save(file_path)

        text = extract_text_from_pdf(file_path)

        resume_texts.append(text)

        filenames.append(filename)

    if len(resume_texts) == 0:
        flash("No valid resumes uploaded.")
        return redirect(url_for("index"))

    documents = [jd_text] + resume_texts

    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    results = []

    for i in range(len(resume_texts)):

        cosine_score = similarities[i]

        key_score = keyword_score(resume_texts[i], keywords)

        final_score = (
            alpha * cosine_score
            + (1 - alpha) * key_score
        )

        skills = extract_skills(resume_texts[i])

        results.append({
            "filename": filenames[i],
            "skills": skills,
            "cosine_similarity": cosine_score,
            "keyword_score": key_score,
            "final_score": final_score
        })

    results = sorted(
        results,
        key=lambda x: x["final_score"],
        reverse=True
    )

    for idx, r in enumerate(results):
        r["rank"] = idx + 1

    token = str(uuid.uuid4())

    report_path = os.path.join(REPORT_FOLDER, f"{token}.csv")

    df = pd.DataFrame(results)

    df.to_csv(report_path, index=False)

    return render_template(
        "results.html",
        results=results,
        token=token,
        alpha=alpha
    )


@app.route("/download/<token>")
def download(token):

    report_path = os.path.join(REPORT_FOLDER, f"{token}.csv")

    return send_file(
        report_path,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)