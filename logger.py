import logging
import os
from datetime import datetime

# Configure dev-toolkit-83 logging infrastructure
LOG_FILE = "dev-toolkit.log"

def setup_logger():
    """Initializes application logger with basic error handling."""
    logger = logging.getLogger("dev-toolkit")
    logger.setLevel(logging.DEBUG)

    try:
        # Ensure log directory is writable
        handler = logging.FileHandler(LOG_FILE)
    except (PermissionError, IOError) as e:
        # Fallback to stdout if file system access fails
        print(f"Critical: Log file access error: {e}. Defaulting to console.")
        handler = logging.StreamHandler()

    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

def log_exception(logger, exc):
    """Standardized exception logging for autoclicker failures."""
    if not isinstance(exc, Exception):
        return
    
    error_msg = f"Caught exception: {type(exc).__name__} - {str(exc)}"
    logger.error(error_msg)

# Instantiate shared logger for the toolkit
dev_logger = setup_logger()