import logging
from pathlib import Path
import spacy
import language_tool_python
from src.utils.file_handler import FileHandler

logger = logging.getLogger("app_logger")


class GrammarService:
    """
    Performs grammar and compliance analysis using SpaCy and LanguageTool.
    Generates a simple plain-text compliance report in data/reports/.
    """

    def __init__(self, config: dict):
        self.config = config
        self.file_handler = FileHandler()

        # Load SpaCy model
        nlp_model_name = config["model_config"]["nlp_models"]["spacy"]["model"]
        try:
            self.nlp = spacy.load(nlp_model_name)
            logger.info(f"Loaded SpaCy model: {nlp_model_name}")
        except Exception as e:
            logger.error(f"Failed to load SpaCy model '{nlp_model_name}': {e}")
            raise

        # Initialize LanguageTool (local Java or fallback to API)
        try:
            lang = config["model_config"]["nlp_models"]["language_tool"]["language"]
            self.tool = language_tool_python.LanguageTool(lang)
            logger.info(f"Initialized LanguageTool with language: {lang}")
        except Exception as e:
            logger.error(f"Failed to initialize LanguageTool: {e}")
            self.tool = None

    def analyze_file(self, filename: str) -> dict:
        """
        Analyzes the uploaded document and writes a compliance report (.txt)
        to the reports directory.
        """
        paths = self.config["app_config"]["paths"]
        input_path = Path(paths["input_dir"]) / filename
        report_dir = Path(paths["report_dir"])
        report_dir.mkdir(parents=True, exist_ok=True)

        try:
            text = self.file_handler.read_text(input_path)
        except Exception as e:
            logger.error(f"Error reading {filename}: {e}")
            return {"error": str(e)}

        # Run grammar checks
        matches = []
        try:
            if self.tool:
                matches = self.tool.check(text)
        except Exception as e:
            logger.warning(f"LanguageTool analysis failed: {e}")

        # Simple SpaCy analysis for sentence count
        doc = self.nlp(text)
        num_sentences = len(list(doc.sents))

        # Prepare report content
        report_content = [
            f"Compliance Report for: {filename}",
            "=" * 50,
            f"Total Sentences: {num_sentences}",
            f"Total Grammar Issues Found: {len(matches)}",
            "",
        ]

        for i, match in enumerate(matches, start=1):
            rule_id = match.ruleId if hasattr(match, "ruleId") else "N/A"
            rule_desc = match.message if hasattr(match, "message") else "No description"
            sentence = match.context if hasattr(match, "context") else ""
            replacements = ", ".join(match.replacements) if match.replacements else "None"

            report_content.append(f"Issue #{i}")
            report_content.append(f"Rule: {rule_id}")
            report_content.append(f"Message: {rule_desc}")
            report_content.append(f"Sentence: {sentence}")
            report_content.append(f"Suggestions: {replacements}")
            report_content.append("-" * 40)

        # Save compliance report as plain text
        report_path = report_dir / f"{Path(filename).stem}_report.txt"
        try:
            with open(report_path, "w", encoding="utf-8") as f:
                f.write("\n".join(report_content))
            logger.info(f"Compliance report written to {report_path}")
        except Exception as e:
            logger.error(f"Failed to write compliance report: {e}")
            return {"error": str(e)}

        # Return metadata
        return {
            "filename": filename,
            "num_sentences": num_sentences,
            "num_issues": len(matches),
            "report_path": str(report_path)
        }
