"""
Logging utilities for SmartHealth Care Coordinator.

Provides structured logging with different handlers for console and file output.
"""

import logging
import sys
from pathlib import Path
from typing import Optional
from datetime import datetime


class ColoredFormatter(logging.Formatter):
    """Custom formatter with colors for different log levels."""
    
    # ANSI color codes
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
    }
    RESET = '\033[0m'
    
    def format(self, record):
        """Format the log record with colors."""
        # Add color to level name
        levelname = record.levelname
        if levelname in self.COLORS:
            record.levelname = f"{self.COLORS[levelname]}{levelname}{self.RESET}"
        
        return super().format(record)


def setup_logger(
    name: str,
    log_level: str = "INFO",
    log_file: Optional[str] = None
) -> logging.Logger:
    """
    Set up a logger with console and optional file handlers.
    
    Args:
        name: Logger name (usually __name__)
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional path to log file
    
    Returns:
        Configured logger instance
    """
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers to avoid duplicates
    logger.handlers.clear()
    
    # Console handler with colors
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_format = ColoredFormatter(
        '%(asctime)s | %(levelname)s | %(name)s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(console_format)
    logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_format = logging.Formatter(
            '%(asctime)s | %(levelname)s | %(name)s | %(funcName)s:%(lineno)d | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_format)
        logger.addHandler(file_handler)
    
    return logger


def log_agent_interaction(
    logger: logging.Logger,
    agent_name: str,
    action: str,
    details: dict,
    level: str = "INFO"
):
    """
    Log an agent interaction with structured data.
    
    Args:
        logger: Logger instance
        agent_name: Name of the agent
        action: Action being performed
        details: Additional details as dictionary
        level: Log level
    """
    log_method = getattr(logger, level.lower())
    log_method(f"[{agent_name}] {action} | {details}")


def log_tool_call(
    logger: logging.Logger,
    tool_name: str,
    parameters: dict,
    result: Optional[str] = None,
    error: Optional[str] = None
):
    """
    Log a tool call with parameters and result.
    
    Args:
        logger: Logger instance
        tool_name: Name of the tool
        parameters: Tool parameters
        result: Tool result (if successful)
        error: Error message (if failed)
    """
    if error:
        logger.error(f"[Tool: {tool_name}] FAILED | Params: {parameters} | Error: {error}")
    else:
        logger.info(f"[Tool: {tool_name}] SUCCESS | Params: {parameters} | Result: {result}")


def create_audit_log(
    action: str,
    user_id: str,
    patient_id: Optional[str] = None,
    details: Optional[dict] = None
) -> dict:
    """
    Create an audit log entry for compliance.
    
    Args:
        action: Action performed
        user_id: User/provider performing the action
        patient_id: Patient ID (if applicable)
        details: Additional details
    
    Returns:
        Audit log entry as dictionary
    """
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "action": action,
        "user_id": user_id,
        "patient_id": patient_id,
        "details": details or {}
    }
