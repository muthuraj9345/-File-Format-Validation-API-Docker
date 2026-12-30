
from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI(
    title="File Format Validation API",
    description="API to accept PDF and DOCX files and reject unsupported formats.",
    version="1.0.0"
)

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # Get the uploaded file extension
    filename = file.filename
    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    # Validate file extension
    if f".{extension}" not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Only PDF and DOCX files are allowed."
        )

    return {
        "message": "File uploaded successfully",
        "filename": filename,
        "format": extension
    }
