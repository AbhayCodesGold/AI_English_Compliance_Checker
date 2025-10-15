# src/utils/report_generator.py
import logging
from pathlib import Path

logger: logging.Logger = logging.getLogger("app_logger")

class ReportGenerator:
    """
    Generates compliance report files from analysis dicts.
    """

    def __init__(self, reports_dir: str):
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def generate_report(self, filename: str, analysis: dict) -> str:
        """
        Saves the analysis dict to a text file.
        Returns the report file path.
        """
        safe_name = Path(filename).stem
        report_file = self.reports_dir / f"{safe_name}_report.txt"

        try:
            with open(report_file, "w", encoding="utf-8") as f:
                f.write(f"Compliance Report for: {filename}\n")
                f.write("="*50 + "\n\n")
                f.write(f"Number of sentences: {analysis.get('num_sentences', 0)}\n")
                f.write(f"Number of matches: {analysis.get('num_matches', 0)}\n\n")
                matches = analysis.get("matches", [])
                for i, match in enumerate(matches, 1):
                    f.write(f"{i}. {match}\n")
            logger.info(f"Generated compliance report: {report_file}")
        except Exception as e:
            logger.error(f"Failed to generate report for {filename}: {e}")
            raise

        return str(report_file)
