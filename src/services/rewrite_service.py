import logging
from pathlib import Path
import yaml
from src.utils.file_handler import FileHandler

logger = logging.getLogger("app_logger")


class RewriteService:
    """
    Handles rewriting documents based on YAML rules.
    Supports .pdf, .docx, .txt formats.
    """

    def __init__(self, config: dict):
        self.config = config
        self.file_handler = FileHandler()

        # Load grammar rules safely (no config_dir)
        rules_path = Path("config") / "grammar_rules.yaml"
        try:
            with open(rules_path, "r", encoding="utf-8") as f:
                self.rules = yaml.safe_load(f) or {}
            logger.info(f"Loaded grammar rules from {rules_path}")
        except Exception as e:
            logger.error(f"Failed to load grammar rules: {e}")
            self.rules = {}

    def rewrite_file(self, filename: str) -> dict:
        """
        Reads file, applies rewrite rules, and writes rewritten version
        to the output directory using the same file format.
        """
        input_dir = Path(self.config["app_config"]["paths"]["input_dir"])
        output_dir = Path(self.config["app_config"]["paths"]["output_dir"])
        input_path = input_dir / filename
        output_path = output_dir / filename

        try:
            text = self.file_handler.read_text(input_path)
        except Exception as e:
            logger.error(f"Failed to read {filename}: {e}")
            return {"error": str(e)}

        # Apply rule-based rewriting
        rewritten_text = text
        changes = 0
        for rule_name, rule_def in self.rules.items():
            if "replace" in rule_def and "with" in rule_def:
                old_text, new_text = rule_def["replace"], rule_def["with"]
                if old_text in rewritten_text:
                    rewritten_text = rewritten_text.replace(old_text, new_text)
                    changes += 1
                    logger.debug(f"Applied rule '{rule_name}': '{old_text}' → '{new_text}'")

        # Save rewritten file (preserve same format)
        try:
            suffix = Path(filename).suffix.lower()
            if suffix == ".pdf":
                self.file_handler.write_pdf(output_path, rewritten_text)
            elif suffix == ".docx":
                self.file_handler.write_docx(output_path, rewritten_text)
            else:
                self.file_handler.write_text(output_path, rewritten_text)
            logger.info(f"Rewritten file saved at {output_path}")
        except Exception as e:
            logger.error(f"Failed to write rewritten file {filename}: {e}")
            return {"error": str(e)}

        return {
            "rewritten_file": str(output_path),
            "rules_applied": changes
        }
