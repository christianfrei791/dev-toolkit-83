import logging
import sys
from pathlib import Path

# Configure centralized logging for dev-toolkit-83
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

def get_logger(name: str) -> logging.Logger:
    """Initializes and returns a configured logger instance."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        )

        # Console output for real-time monitoring
        stdout_handler = logging.StreamHandler(sys.stdout)
        stdout_handler.setFormatter(formatter)
        logger.addHandler(stdout_handler)

        # File output for persistent audit logs
        file_handler = logging.FileHandler(LOG_DIR / "toolkit.log")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger