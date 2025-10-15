import io
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    res = client.get("/")
    assert res.status_code == 200

def test_check_grammar():
    res = client.post("/check-grammar", json={"text": "this are bad example"})
    assert res.status_code == 200
    assert "corrected_text" in res.json()

def test_rewrite():
    res = client.post("/rewrite", json={"text": "this is to rewrite"})
    assert res.status_code == 200
    assert "rewritten_text" in res.json()

def test_download_invalid():
    res = client.get("/download?filename=nonexistent.txt")
    assert res.status_code == 404
