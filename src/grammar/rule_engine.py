# src/grammar/rule_engine.py
from typing import List, Dict, Any
import re
import logging

logger: logging.Logger = logging.getLogger("app_logger")


class RuleEngine:
    """
    Simple rule engine that applies regex-based rules loaded from config.
    Each rule is expected to be a dict with keys: id, description, pattern, suggestion (optional).
    """

    def __init__(self, rules: List[Dict[str, Any]]):
        self.rules = rules or []
        logger.info(f"RuleEngine initialized with {len(self.rules)} rules.")

    def apply_rules(self, text: str) -> List[Dict[str, Any]]:
        """
        Apply all configured regex rules to the given text.
        Returns a list of violation dicts:
        {
            "rule_id": str,
            "description": str,
            "matches": [matched_texts],
            "suggestion": str,
            "count": int
        }
        """
        violations: List[Dict[str, Any]] = []
        if not text:
            return violations

        for rule in self.rules:
            rule_id = rule.get("id", "unknown")
            desc = rule.get("description", "")
            pattern = rule.get("pattern")
            suggestion = rule.get("suggestion", "")

            if not pattern:
                continue

            try:
                prog = re.compile(pattern, flags=re.IGNORECASE | re.MULTILINE)
                matches = [m.group(0) for m in prog.finditer(text)]
                if matches:
                    violation = {
                        "rule_id": rule_id,
                        "description": desc,
                        "matches": matches,
                        "suggestion": suggestion,
                        "count": len(matches),
                    }
                    violations.append(violation)
                    logger.debug(f"Rule matched: {rule_id} -> {len(matches)} occurrences")
            except re.error as e:
                logger.error(f"Invalid regex for rule {rule_id}: {e}")

        return violations
