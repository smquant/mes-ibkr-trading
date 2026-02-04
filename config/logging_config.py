import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime


def setup_logger(
    name: str = "mes", log_dir: str = "logs", level: int = logging.INFO
) -> logging.Logger:
    Path(log_dir).mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False  # avoid duplicate logs

    if (
        logger.handlers
    ):  # don't add handlers twice (important in notebooks/VSCode reruns)
        return logger

    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    logfile = Path(log_dir) / f"{name}_{run_id}.log"

    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

    # Console
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # File (rotating)
    fh = RotatingFileHandler(logfile, maxBytes=5_000_000, backupCount=3)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    logger.info(f"Logging to: {logfile}")
    return logger
