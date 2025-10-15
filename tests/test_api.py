import pytest
from fastapi.testclient import TestClient
from main import app
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent))  # Adds project root to path


client = TestClient(app)

def test_upload_and_download(tmp_path):
    # Create a temporary file to upload
    file_path = tmp_path / "sample.txt"
    file_path.write_text("This is a test file for upload.")

    # Upload
    with open(file_path, "rb") as f:
        response = client.post("/upload", files={"file": ("sample.txt", f, "text/plain")})
    assert response.status_code == 200
    assert response.json()["filename"] == "sample.txt"

    # Download
    response = client.get("/download", params={"filename": "sample.txt"})
    assert response.status_code == 200
    assert response.content == b"This is a test file for upload."

def test_analyze_and_rewrite(tmp_path):
    # Prepare input
    input_dir = Path("data/upload")
    input_dir.mkdir(parents=True, exist_ok=True)
    test_file = input_dir / "sample.txt"
    test_file.write_text("This is a simple test.")

    # Analyze
    response = client.post("/analyze", params={"filename": "sample.txt"})
    assert response.status_code == 200
    assert "num_sentences" in response.json()

    # Rewrite
    response = client.post("/rewrite", params={"filename": "sample.txt"})
    assert response.status_code == 200
    rewritten_path = response.json()["rewritten_file"]
    assert Path(rewritten_path).exists()
