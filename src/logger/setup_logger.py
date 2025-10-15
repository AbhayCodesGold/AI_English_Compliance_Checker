import logging
import logging.config
import yaml
from pathlib import Path

CONFIG_FILE = Path("config/logging_config.yaml")


def setup_logger(name: str = "app_logger") -> logging.Logger:
    """
    Sets up a rotating file logger and console logger based on YAML config.
    Returns a ready-to-use logger.
    """
    logger = logging.getLogger(name)

    if logger.hasHandlers():
        # Avoid adding multiple handlers if already configured
        return logger

    try:
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, "r") as f:
                config = yaml.safe_load(f)
                logging.config.dictConfig(config)
        else:
            # fallback minimal configuration
            logging.basicConfig(
                level=logging.INFO,
                format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )

        logger.debug("Logger configured successfully.")
        return logger

    except Exception as e:
        # fallback logger
        logging.basicConfig(level=logging.INFO)
        logger = logging.getLogger(name)
        logger.error(f"Failed to load logger config: {e}")
        return logger
