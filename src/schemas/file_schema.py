# src/schemas/file_schema.py
from pydantic import BaseModel
from typing import Optional

class FileUploadResponse(BaseModel):
    filename: str
    file_type: str
    status: str
    message: Optional[str] = None
