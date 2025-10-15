# src/utils/exception_handler.py
import logging
import traceback
from typing import Any

logger: logging.Logger = logging.getLogger("app_logger")


def handle_exception(exc: Exception) -> None:
    """
    Centralized exception logging for services.
    This function logs the exception with traceback and returns None.
    Services decide whether to re-raise or return an error response.
    """
    logger.error(f"Exception: {exc}")
    tb = traceback.format_exc()
    logger.debug(f"Traceback:\n{tb}")
