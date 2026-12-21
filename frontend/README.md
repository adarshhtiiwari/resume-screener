# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some Oxlint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the Oxlint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and Oxlint's TypeScript related rules in your project.
# AI Resume Screener

A full-stack web app that compares a resume (PDF) with a job description and returns a **match score**, **matched skills** and **missing skills**.

Built with **React + FastAPI** and a hybrid NLP approach: rule-based skill matching, TF-IDF with cosine similarity, and Sentence-Transformer embeddings.

---

## Features

- Upload a resume in PDF format and paste any job description
- Extracts text from the PDF automatically
- Detects technical skills in both the resume and the job description
- Shows which skills match and which are missing (skill-gap analysis)
- Calculates three scores and combines them into one overall match percentage:
  - Skill match
  - TF-IDF similarity
  - Semantic similarity (embeddings)
- Clean, responsive React interface with score bars and skill tags
- Falls back to TF-IDF and skill matching if the embedding model is not installed

---

## Tech Stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python, FastAPI, Uvicorn |
| NLP / ML | scikit-learn (TF-IDF, cosine similarity), sentence-transformers (`all-MiniLM-L6-v2`) |
| PDF parsing | pypdf |
| Tools | Git, GitHub, VS Code |

---

## How It Works

```
React UI  ──(PDF + job description)──►  FastAPI backend
                                            │
                                  1. parser.py   : PDF → clean text
                                  2. matcher.py  : skills + similarity scores
                                  3. return JSON result
                                            │
React UI  ◄────────(match result)───────────┘
```

### Scoring

1. **Skill score** = matched skills ÷ skills required in the job description
2. **TF-IDF score** = cosine similarity of TF-IDF vectors (exact word overlap)
3. **Semantic score** = cosine similarity of sentence embeddings (meaning-based)

**Final score**

- With embeddings: `0.2 × TF-IDF + 0.4 × Semantic + 0.4 × Skill`
- Without embeddings: `0.4 × TF-IDF + 0.6 × Skill`

---

## Project Structure

```
resume-screener/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py        # FastAPI app and /match endpoint
│   │   ├── parser.py      # PDF text extraction and cleaning
│   │   ├── matcher.py     # Skill extraction and similarity scoring
│   │   └── skills.py      # List of known skills
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx        # Main UI
│   │   ├── App.css
│   │   └── index.css
│   ├── index.html
│   └── package.json
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Node.js (LTS)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/adarshhtiiwari/resume-screener.git
cd resume-screener
```

### 2. Run the backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# Mac / Linux
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API runs at **http://127.0.0.1:8000**. Interactive docs are at **http://127.0.0.1:8000/docs**.

> The first request downloads the embedding model, so it can take a minute. If `sentence-transformers` fails to install, remove it from `requirements.txt`. The app still works using TF-IDF and skill matching.

### 3. Run the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173** in your browser.

### Windows PowerShell note

If `npm` or the venv activation is blocked, run this once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

---

## Usage

1. Open the app at `http://localhost:5173`
2. Click **Choose file** and select a text-based PDF resume
3. Paste a job description
4. Click **Check match**
5. View the overall score, score breakdown, matched skills and missing skills

---

## API Reference

### `POST /match`

Accepts `multipart/form-data`.

| Field | Type | Description |
|---|---|---|
| `resume` | file (PDF) | The resume to analyse |
| `job_description` | text | The job description |

**Example response**

```json
{
  "match_score": 68.4,
  "tfidf_score": 31.2,
  "semantic_score": 72.5,
  "skill_score": 81.3,
  "matched_skills": ["docker", "git", "pandas", "python", "sql"],
  "missing_skills": ["aws", "kubernetes", "pytorch"],
  "resume_skills": ["docker", "git", "pandas", "python", "sql"]
}
```

### `GET /`

Health check. Returns `{"status": "Resume Screener API is running"}`.

---

## Screenshots

Add your screenshots to a `screenshots/` folder and link them here:

```markdown
![Home page](screenshots/home.png)
![Results](screenshots/results.png)
```

---

## Limitations

- Only text-based PDFs are supported. Scanned images would need OCR.
- Skills come from a fixed list in `skills.py`, so unlisted skills are not detected.
- Score weights are set manually and are not learned from data.
- Results are not stored (no database yet).

---

## Future Improvements

- [ ] Jupyter notebook comparing TF-IDF vs. embeddings with evaluation metrics
- [ ] SQLite database and a history page for past results
- [ ] LLM-generated suggestions for improving the resume
- [ ] Rank multiple resumes against one job (recruiter view)
- [ ] OCR support for scanned resumes
- [ ] Deployment (Vercel for the frontend, Render for the backend)

---

## Author

**Adarsh Tiwari**
GitHub: [@adarshhtiiwari](https://github.com/adarshhtiiwari)

---

## License

This project is for educational purposes.
