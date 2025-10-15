import logging
from fastapi import FastAPI, UploadFile, File
from src.config.loader import ConfigLoader
from src.logger.setup_logger import setup_logger
from src.services.grammar_service import GrammarService
from src.services.rewrite_service import RewriteService
from pathlib import Path
import shutil

# Initialize logging
setup_logger()
logger = logging.getLogger("app_logger")

# Load configs
config_loader = ConfigLoader()
config = config_loader.configs  # loads app_config.yaml, model_config.yaml, logging_config.yaml

app_config = config["app_config"]["app"]
paths_config = config["app_config"]["paths"]

# Ensure folders exist
for key, path_str in paths_config.items():
    Path(path_str).mkdir(parents=True, exist_ok=True)

# Initialize FastAPI app
app = FastAPI(
    title=app_config["name"],
    version=app_config["version"],
    debug=app_config["debug"]
)

# Initialize Services
try:
    grammar_service = GrammarService(config)  # uses model_config.yaml for language tool & spacy
except Exception as e:
    logger.error(f"Failed to initialize GrammarService: {e}")
    grammar_service = None

try:
    rewrite_service = RewriteService(config)  # uses in-code rules, no YAML dependency
except Exception as e:
    logger.error(f"Failed to initialize RewriteService: {e}")
    rewrite_service = None

# ====================
# Endpoints
# ====================

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    input_dir = Path(paths_config["input_dir"])
    file_path = input_dir / file.filename
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {"filename": file.filename, "status": "uploaded"}

@app.post("/analyze")
async def analyze_file(filename: str):
    if not grammar_service:
        return {"error": "GrammarService not initialized"}
    report = grammar_service.analyze_file(filename)
    return report

@app.post("/rewrite")
async def rewrite_file(filename: str):
    if not rewrite_service:
        return {"error": "RewriteService not initialized"}
    rewritten_path = rewrite_service.rewrite_file(filename)
    return {"rewritten_file": rewritten_path}

@app.get("/download")
async def download_file(filename: str):
    """
    Allows user to download the rewritten document
    """
    from fastapi.responses import FileResponse
    output_dir = Path(paths_config["output_dir"])
    file_path = output_dir / filename
    if not file_path.exists():
        return {"error": "File not found"}
    return FileResponse(file_path, filename=filename)
