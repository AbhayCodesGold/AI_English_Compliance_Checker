# src/schemas/rewrite_schema.py
from pydantic import BaseModel
from typing import Optional

class RewriteRequest(BaseModel):
    filename: str
    tone: Optional[str] = "formal"
    style: Optional[str] = "concise"

class RewriteResponse(BaseModel):
    original_filename: str
    new_filename: str
    status: str
    download_path: Optional[str] = None
