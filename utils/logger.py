import logging
from logging.handlers import RotatingFileHandler

from utils.data_reader import ROOT

logger = logging.getLogger("automation_qa")
logger.setLevel(logging.INFO)


def configure_file_logging():
    directory = ROOT / "logs"
    directory.mkdir(exist_ok=True)
    handler = RotatingFileHandler(
        directory / "automation.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8"
    )
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    return handler
