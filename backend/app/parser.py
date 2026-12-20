import io
import re
from pypdf import PdfReader


def extract_text(file_bytes: bytes) -> str:
    reader = PdfReader(io.BytesIO(file_bytes))
    pages = [(page.extract_text() or "") for page in reader.pages]
    return clean_text("\n".join(pages))


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()