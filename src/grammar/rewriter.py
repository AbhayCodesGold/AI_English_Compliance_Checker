from typing import Dict, Any, List
from src.utils.rewriter_utils import clean_text
import logging
import re

logger: logging.Logger = logging.getLogger("app_logger")

class Rewriter:
    """
    Core rewriting engine that applies configurable rewrite rules
    to make text grammatically compliant, professional, and clear.
    """
    def __init__(self,rules: List[Dict[str, Any]]) -> None:
        """
        Initialize the rewriter with a list of rewrite rules.
        Each rule is a dictionary with:
            - pattern: regex or phrase to match
            - replacement: text to replace with
            - description: optional explanation
        """
        self.rules = rules
        logger.info(f"Loaded {len(self.rulesrules)} rewrite rules.")

        def rewrite_text(self, text: str) -> str:
            """
        Apply all configured rewrite rules sequentially.
        Returns the rewritten, cleaned, and normalized text.
        """
            if not text:
                logger.warning("No text provided for rewriting.")
                return ""
            rewritten= text
            for rule in self.rules:
                try:
                    pattern = rule.get("pattern")
                    replacement = rule.get("replacement","")
                    description = rule.get("description","")
                    if not pattern:
                        logger.warning(f"Skipping rule with empty pattern: {rule}")
                        continue
                    before = rewritten
                    # Use regex substitution for pattern matching and replacement
                    rewritten= re.sub(pattern, replacement, rewritten, flags=re.IGNORECASE)

                    if before != rewritten:
                        logger.debug(f"Applied rule: {description} | Pattern: {pattern} | Replacement: {replacement}")

                except Exception as e:
                    logger.error(f"Error applying rule {rule}: {e}")
                    continue
            # Clean and normalize whitespace
            rewritten = clean_text(rewritten)
            logger.info("Rewriting completed.")
            return rewritten