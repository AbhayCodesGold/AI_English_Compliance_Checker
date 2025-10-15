import pytest
from src.utils.file_handler import FileHandler
from pathlib import Path

@pytest.fixture
def file_handler():
    return FileHandler()

def test_write_and_read_txt(tmp_path, file_handler):
    file_path = tmp_path / "sample.txt"
    text = "Hello world"
    file_handler.write_text(file_path, text)
    assert file_handler.read_text(file_path) == text

def test_read_docx(tmp_path, file_handler):
    from docx import Document
    file_path = tmp_path / "sample.docx"
    doc = Document()
    doc.add_paragraph("Hello DOCX")
    doc.save(file_path)
    content = file_handler.read_text(file_path)
    assert "Hello DOCX" in content

def test_read_pdf(tmp_path, file_handler):
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    file_path = tmp_path / "sample.pdf"
    c = canvas.Canvas(str(file_path), pagesize=letter)
    c.drawString(100, 750, "Hello PDF")
    c.save()
    content = file_handler.read_text(file_path)
    assert "Hello PDF" in content
