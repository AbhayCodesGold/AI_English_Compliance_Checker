import pytest
from src.services.grammar_service import GrammarService
from pathlib import Path
import yaml

@pytest.fixture
def config(tmp_path):
    return {
        "app_config": {
            "paths": {
                "input_dir": str(tmp_path / "input"),
                "report_dir": str(tmp_path / "reports")
            }
        },
        "nlp_models": {
            "spacy": "en_core_web_sm",
            "language_tool": {"language": "en-US", "use_local": True}
        }
    }

@pytest.fixture
def grammar_service(config):
    service = GrammarService(config)
    return service

def test_analyze_file_creates_report(tmp_path, grammar_service):
    input_dir = Path(grammar_service.config["app_config"]["paths"]["input_dir"])
    input_dir.mkdir(parents=True, exist_ok=True)
    test_file = input_dir / "sample.txt"
    test_file.write_text("This is a simple test sentence.")
    
    report = grammar_service.analyze_file("sample.txt")
    report_path = Path(grammar_service.config["app_config"]["paths"]["report_dir"]) / "sample.txt_report.txt"
    
    assert report_path.exists()
    assert "This is a simple test sentence." in report_path.read_text()
