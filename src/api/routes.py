from fastapi import APIRouter, HTTPException,UploadFile, File
from fastapi.responses import FileResponse
from pathlib import Path
import shutil
import logging
from src.config.loader import ConfigLoader
from src.services.grammar_service import GrammarService
from src.services.rewrite_service import RewriteService
from src.utils.exception_handler import handle_exception

logger: logging.Logger = logging.getLogger("app_logger")
router = APIRouter()
#load config
configs = ConfigLoader().configs
#initialize services
grammar_service = GrammarService(configs=configs)
rewrite_service = RewriteService(configs=configs)

paths = configs["app_config"]["paths"]
