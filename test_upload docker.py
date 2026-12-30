
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_reject_png_file():
    response = client.post(
        "/upload",
        files={"file": ("photo.png", b"fake image content", "image/png")}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Unsupported file format. Only PDF and DOCX files are allowed."
    )


def test_reject_jpg_file():
    response = client.post(
        "/upload",
        files={"file": ("photo.jpg", b"fake image content", "image/jpeg")}
    )

    assert response.status_code == 400


def test_accept_pdf_file():
    response = client.post(
        "/upload",
        files={"file": ("document.pdf", b"fake pdf content", "application/pdf")}
    )

    assert response.status_code == 200


def test_accept_docx_file():
    response = client.post(
        "/upload",
        files={
            "file": (
                "report.docx",
                b"fake docx content",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
        }
    )

    assert response.status_code == 200
