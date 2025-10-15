# src/utils/file_handler.py
import logging
from pathlib import Path
from typing import Optional
from docx import Document
from PyPDF2 import PdfReader
import reportlab
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from docx import Document

logger: logging.Logger = logging.getLogger("app_logger")


class FileHandler:
    """
    Utility to read/write documents.
    Supports: .pdf, .docx, .txt
    """

    def read_text(self, file_path: str) -> str:
        path = Path(file_path)
        if not path.exists():
            logger.error(f"File not found: {file_path}")
            raise FileNotFoundError(file_path)

        suffix = path.suffix.lower()
        if suffix == ".pdf":
            return self._read_pdf(file_path)
        elif suffix == ".docx":
            return self._read_docx(file_path)
        elif suffix in {".txt", ".md"}:
            return self._read_txt(file_path)
        else:
            logger.error(f"Unsupported file type: {suffix}")
            raise ValueError(f"Unsupported file type: {suffix}")

    def write_text(self, output_path: Path, text: str) -> None:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
        logger.info(f"Wrote text to {output_path}")

    def _read_pdf(self, file_path: str) -> str:
        text_parts = []
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
        except Exception as e:
            logger.error(f"Error reading PDF {file_path}: {e}")
            raise
        return "\n".join(text_parts).strip()

    def _read_docx(self, file_path: str) -> str:
        try:
            doc = Document(file_path)
            paragraphs = [p.text for p in doc.paragraphs if p.text]
            return "\n\n".join(paragraphs).strip()
        except Exception as e:
            logger.error(f"Error reading DOCX {file_path}: {e}")
            raise

    def _read_txt(self, file_path: str) -> str:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading text file {file_path}: {e}")
            raise
    def write_pdf(self, output_path: Path, text: str) -> None:
        """
        Write text into a PDF file using reportlab.
        Keeps layout simple (text-only).
        """
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.pdfgen import canvas

            output_path.parent.mkdir(parents=True, exist_ok=True)
            c = canvas.Canvas(str(output_path), pagesize=letter)
            width, height = letter

            y = height - 50
            for line in text.split("\n"):
                c.drawString(50, y, line[:1000])  # safe truncation
                y -= 15
                if y < 50:
                    c.showPage()
                    y = height - 50
            c.save()
            logger.info(f"Wrote PDF: {output_path}")
        except Exception as e:
            logger.error(f"Error writing PDF {output_path}: {e}")
            raise

    def write_docx(self, output_path: Path, text: str) -> None:
        """
        Write text into a DOCX file.
        """
        try:
            from docx import Document
            output_path.parent.mkdir(parents=True, exist_ok=True)
            doc = Document()
            for line in text.split("\n"):
                doc.add_paragraph(line)
            doc.save(output_path)
            logger.info(f"Wrote DOCX: {output_path}")
        except Exception as e:
            logger.error(f"Error writing DOCX {output_path}: {e}")
            raise

    def write_report(self, output_path: Path, report_text: str) -> None:
        """
        Write compliance report in plain text format.
        """
        try:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(report_text)
            logger.info(f"Compliance report written to {output_path}")
        except Exception as e:
            logger.error(f"Failed to write report: {e}")
            raise

    def write_pdf(self, output_path: Path, text: str) -> None:
        """
        Writes rewritten text to a PDF file.
        """
        output_path.parent.mkdir(parents=True, exist_ok=True)
        c = canvas.Canvas(str(output_path), pagesize=letter)
        width, height = letter
        y = height - 50
        for line in text.split("\n"):
            c.drawString(50, y, line[:110])  # limit line length
            y -= 15
            if y < 50:
                c.showPage()
                y = height - 50
        c.save()
        logger.info(f"Wrote PDF: {output_path}")

    def write_docx(self, output_path: Path, text: str) -> None:
        """
        Writes rewritten text to a DOCX file.
        """
        output_path.parent.mkdir(parents=True, exist_ok=True)
        doc = Document()
        for line in text.split("\n"):
            doc.add_paragraph(line)
        doc.save(output_path)
        logger.info(f"Wrote DOCX: {output_path}")
