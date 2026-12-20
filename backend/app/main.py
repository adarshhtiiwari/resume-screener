from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .parser import extract_text, clean_text
from .matcher import match

app = FastAPI(title="AI Resume Screener")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"status": "Resume Screener API is running"}


@app.post("/match")
async def match_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
):
    if not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")

    content = await resume.read()
    resume_text = extract_text(content)

    if len(resume_text) < 50:
        raise HTTPException(
            status_code=422,
            detail="Could not read text from this PDF (it may be a scanned image).",
        )

    return match(resume_text, clean_text(job_description))