import pytest
from src.services.rewrite_service import RewriteService
from pathlib import Path
import yaml

@pytest.fixture
def config(tmp_path):
    return {
        "app_config": {
            "paths": {
                "input_dir": str(tmp_path / "input"),
                "output_dir": str(tmp_path / "output")
            }
        },
        "rules_file": None  # Optional since you have no rules yaml
    }

@pytest.fixture
def rewrite_service(config):
    service = RewriteService(config)
    return service

def test_rewrite_file_txt(tmp_path, rewrite_service):
    input_dir = Path(rewrite_service.config["app_config"]["paths"]["input_dir"])
    input_dir.mkdir(parents=True, exist_ok=True)
    test_file = input_dir / "sample.txt"
    test_file.write_text("Hello world")

    rewritten_file = rewrite_service.rewrite_file("sample.txt")
    output_path = Path(rewritten_file)

    assert output_path.exists()
    content = output_path.read_text()
    assert "Hello world" in content
