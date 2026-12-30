# File Format Validation API

## Project Overview

The File Format Validation API is a simple REST API developed using **FastAPI**. It allows users to upload PDF and DOCX files and rejects unsupported file formats such as PNG and JPG.

The main objective of this project is to validate uploaded file extensions and ensure that only permitted document formats are accepted.

## Features

- Upload PDF files.
- Upload DOCX files.
- Reject unsupported file formats such as PNG and JPG.
- Return appropriate HTTP status codes.
- Provide error messages for invalid file formats.
- Automated API testing using Pytest.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pytest
- HTTPX
- Python Multipart

## Project Structure

```text
File_Format_Validation_API/
│
├── main.py
├── test_upload.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd File_Format_Validation_API
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation.

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

### API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload and validate a file |

### Supported File Formats

| File Format | Result |
|---|---|
| PDF | Accepted |
| DOCX | Accepted |
| PNG | Rejected |
| JPG | Rejected |

### Example Success Response

```json
{
  "message": "File uploaded successfully",
  "filename": "document.pdf",
  "format": "pdf"
}
```

### Example Error Response

```json
{
  "detail": "Unsupported file format. Only PDF and DOCX files are allowed."
}
```

## Run Automated Tests

Execute the following command:

```bash
pytest -v
```

### Test Cases

1. Verify that PNG files are rejected.
2. Verify that JPG files are rejected.
3. Verify that PDF files are accepted.
4. Verify that DOCX files are accepted.

## Expected Test Results

All four test cases should pass.

## Learning Outcomes

- Understanding FastAPI application development.
- Creating REST API endpoints.
- Handling file uploads.
- Validating file extensions.
- Handling HTTP exceptions.
- Writing automated API tests using Pytest.

## Author

**Muthu Raj**

GitHub: https://github.com/muthuraj9345

---

## Conclusion

This project demonstrates how to build a basic file format validation API using FastAPI. It ensures that only PDF and DOCX file extensions are accepted and uses automated testing to verify the API functionality.
