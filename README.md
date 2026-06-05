# AI-Powered Resume Ranker

An intelligent resume screening and ranking system that automatically evaluates resumes against a given job description using Natural Language Processing (NLP) techniques.

The application helps recruiters and hiring managers quickly identify the most relevant candidates by calculating similarity scores between resumes and job requirements.

## Features

* Upload multiple resumes in PDF format
* Enter a job description for candidate evaluation
* Automatic resume text extraction
* Resume preprocessing and cleaning
* AI-based similarity scoring
* Candidate ranking based on relevance
* Downloadable ranking reports
* Simple and responsive web interface

## Tech Stack

### Backend

* Python
* Flask

### Machine Learning & NLP

* Scikit-learn
* TF-IDF Vectorization
* Cosine Similarity

### Frontend

* HTML
* CSS
* Jinja2 Templates

### File Processing

* PDF Text Extraction

## Project Structure

```text
AI-Powered-Resume-Ranker/
│
├── app.py                  # Main Flask application
├── scorer.py               # Resume scoring logic
├── preprocess.py           # Text preprocessing
├── utils_pdf.py            # PDF extraction utilities
├── requirements.txt        # Project dependencies
│
├── templates/
│   ├── index.html
│   └── results.html
│
├── static/
│   └── styles.css
│
├── uploads/                # Uploaded resumes
├── reports/                # Generated ranking reports
├── sample_outputs/         # Sample outputs
│
└── README.md
```

## How It Works

1. Upload one or more resumes in PDF format.
2. Enter the job description.
3. The system extracts text from resumes.
4. Resume content is cleaned and preprocessed.
5. TF-IDF vectorization converts text into numerical representations.
6. Cosine Similarity calculates the match between each resume and the job description.
7. Candidates are ranked based on their relevance score.
8. Results are displayed and can be exported as reports.

## Installation

### Clone Repository

```bash
git clone https://github.com/Victor-143/AI-Powered-Resume-Ranker.git
cd AI-Powered-Resume-Ranker
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Sample Workflow

* Upload candidate resumes
* Paste job description
* Click "Rank Resumes"
* View ranked candidates
* Download generated report

## Future Enhancements

* Deep Learning based ranking
* Skill extraction and analysis
* Candidate recommendation engine
* Resume summarization
* ATS compatibility scoring
* Dashboard analytics
* Authentication and recruiter accounts

## Applications

* Recruitment agencies
* HR departments
* Campus hiring
* Internship screening
* Talent acquisition platforms

## Author

**Sanjay Patil**

Computer Science & Engineering
Nitte Meenakshi Institute of Technology (NMIT)

## License

This project is developed for educational and research purposes.
