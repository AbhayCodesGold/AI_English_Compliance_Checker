# src/config/loader.py
import yaml
from pathlib import Path
import logging
from typing import Dict, Any

logger: logging.Logger = logging.getLogger("app_logger")

class ConfigLoader:
    """
    Load all YAML configuration files from the root-level config folder.
    """
    def __init__(self):
        # Point to root-level config folder
        self.config_dir = Path(__file__).parent.parent.parent / "config"
        self.configs: Dict[str, Dict[str, Any]] = self.load_configs()

    def load_file(self, filename: str) -> Dict[str, Any]:
        file_path = self.config_dir / filename
        if not file_path.exists():
            logger.error(f"Error loading {filename}: File does not exist at {file_path}")
            return {}
        try:
            with open(file_path, "r") as f:
                data = yaml.safe_load(f)
            return data if data else {}
        except Exception as e:
            logger.error(f"Error loading {filename}: {e}")
            return {}

    def load_configs(self) -> Dict[str, Dict[str, Any]]:
        """
        Load all YAML files in the config directory into a dict
        with keys as filename without extension.
        """
        all_configs = {}
        for file in self.config_dir.glob("*.yaml"):
            key = file.stem  # filename without extension
            all_configs[key] = self.load_file(file.name)
        return all_configs
