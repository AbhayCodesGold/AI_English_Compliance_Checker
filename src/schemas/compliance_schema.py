# src/schemas/compliance_schema.py
from pydantic import BaseModel
from typing import List, Any, Optional

class Violation(BaseModel):
    rule_id: str
    description: str
    count: int
    severity: Optional[str] = None
    suggestion: Optional[Any] = None

class ComplianceReport(BaseModel):
    filename: Optional[str]
    total_issues: int
    compliant: bool
    compliance_score: float
    details: List[Violation]
    summary: str
