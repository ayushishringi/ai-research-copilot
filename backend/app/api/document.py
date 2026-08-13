from fastapi import APIRouter, UploadFile, File
import uuid
import shutil
from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    file_extension = Path(file.filename).suffix

    unique_filename = f"{uuid.uuid4()}{file_extension}"

    file_path = UPLOAD_DIR / unique_filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    text = extract_text_from_pdf(str(file_path))

    return {
    "message": "File uploaded successfully",
    "filename": unique_filename,
    "pages": len(text.split("\f")),
    "characters": len(text),
    "preview": text[:500]
}