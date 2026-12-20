import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .skills import SKILLS

_model = None
_model_failed = False


def _get_model():
    """Load the embedding model once, only when first needed."""
    global _model, _model_failed
    if _model is None and not _model_failed:
        try:
            from sentence_transformers import SentenceTransformer
            _model = SentenceTransformer("all-MiniLM-L6-v2")
        except Exception:
            _model_failed = True
    return _model


def extract_skills(text: str) -> set:
    found = set()
    lowered = text.lower()
    for skill in SKILLS:
        pattern = r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])"
        if re.search(pattern, lowered):
            found.add(skill)
    return found


def tfidf_similarity(resume: str, job: str) -> float:
    vec = TfidfVectorizer(stop_words="english")
    matrix = vec.fit_transform([resume, job])
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])


def semantic_similarity(resume: str, job: str):
    model = _get_model()
    if model is None:
        return None
    emb = model.encode([resume, job])
    return float(cosine_similarity([emb[0]], [emb[1]])[0][0])


def match(resume: str, job: str) -> dict:
    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)

    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    skill_score = len(matched) / len(job_skills) if job_skills else 0.0

    tfidf_score = tfidf_similarity(resume, job)
    semantic_score = semantic_similarity(resume, job)

    if semantic_score is not None:
        final = 0.2 * tfidf_score + 0.4 * semantic_score + 0.4 * skill_score
    else:
        final = 0.4 * tfidf_score + 0.6 * skill_score

    return {
        "match_score": round(max(0.0, min(final, 1.0)) * 100, 1),
        "tfidf_score": round(tfidf_score * 100, 1),
        "semantic_score": None if semantic_score is None else round(semantic_score * 100, 1),
        "skill_score": round(skill_score * 100, 1),
        "matched_skills": matched,
        "missing_skills": missing,
        "resume_skills": sorted(resume_skills),
    }