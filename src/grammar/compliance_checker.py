# src/grammar/compliance_checker.py
from typing import List, Dict, Any
import logging

logger: logging.Logger = logging.getLogger("app_logger")


class ComplianceChecker:
    """
    Aggregates issues (from LanguageTool and RuleEngine) and produces a report.
    Basic scoring: start at 100, subtract weighted penalties for issues.
    """

    DEFAULT_SEVERITY_WEIGHT = {"high": 10, "medium": 5, "low": 2}

    def __init__(self, severity_map: Dict[str, int] = None) -> None:
        self.severity_map = severity_map or self.DEFAULT_SEVERITY_WEIGHT

    def generate_report(self, text: str, issues: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        issues: list of dicts. Each dict should have at least 'count' and optional 'severity'.
        Returns a report dict:
        {
            "total_issues": int,
            "compliant": bool,
            "compliance_score": float,
            "details": [ ... ],
            "summary": str
        }
        """
        total_issues = 0
        score = 100.0
        details = []

        for it in issues:
            count = int(it.get("count", 1))
            severity = it.get("severity", it.get("severity_level", None)) or "medium"
            weight = self.severity_map.get(severity, self.severity_map["medium"])
            penalty = weight * count
            score -= penalty
            total_issues += count

            details.append({
                "rule_id": it.get("rule_id", it.get("rule", "unknown")),
                "description": it.get("description", it.get("message", "")),
                "count": count,
                "severity": severity,
                "suggestion": it.get("suggestion", it.get("replacements", []))
            })

        # Bound score
        if score < 0:
            score = 0.0

        compliant = total_issues == 0 or score >= 95.0  # tiny threshold for near-perfect
        summary = f"Found {total_issues} issues; compliance score: {score:.1f}"

        report = {
            "total_issues": total_issues,
            "compliant": compliant,
            "compliance_score": round(score, 1),
            "details": details,
            "summary": summary
        }

        logger.info(f"Compliance report generated: {summary}")
        return report
