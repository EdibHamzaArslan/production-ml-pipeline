# logs.py
"""
Centralized logging configuration for the ML pipeline.

Usage:
    from src.logs import setup_logging, get_logger
    
    # At the start of your script
    setup_logging("train")  # Creates logs/train_20251216_001234.txt
    logger = get_logger(__name__)
    
    # Or with custom settings
    setup_logging("data", log_level=logging.DEBUG)
"""

import logging
import sys
from datetime import datetime
from pathlib import Path


# Project root and logs directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = PROJECT_ROOT / "logs"

# Track if logging has been setup
_logging_initialized = False


def setup_logging(
    name: str = "app",
    log_level: int = logging.INFO,
) -> logging.Logger:
    """
    Configure logging with console and file handlers.
    
    Args:
        name: Name prefix for log file (e.g., "train", "predict", "data", "app")
        log_level: Logging level (default: INFO)
        
    Returns:
        Logger instance
        
    Examples:
        setup_logging("train")   -> logs/train_20251216_001234.txt
        setup_logging("predict") -> logs/predict_20251216_001234.txt
        setup_logging("data")    -> logs/data_20251216_001234.txt
        setup_logging("app")     -> logs/app_20251216_001234.txt
    """
    global _logging_initialized
    
    # Create logs directory
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    
    # Generate log filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = f"{name}_{timestamp}.txt"
    log_filepath = LOGS_DIR / log_filename
    
    # Log format
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    formatter = logging.Formatter(log_format, datefmt=date_format)
    
    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    
    # Clear existing handlers to avoid duplicates
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # File handler
    file_handler = logging.FileHandler(log_filepath, mode="a", encoding="utf-8")
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)
    
    _logging_initialized = True
    
    # Log startup message
    root_logger.info(f"Logging initialized. Log file: {log_filepath}")
    
    return root_logger


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance for a module.
    
    Args:
        name: Module name (typically __name__)
        
    Returns:
        Logger instance
    """
    return logging.getLogger(name)