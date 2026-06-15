"""
Structured Logging Module
=========================
Configures structured JSON logging with request correlation IDs
for production observability and debugging.
"""

import logging
import sys
import uuid
from contextvars import ContextVar
from datetime import datetime, timezone

# Context variable for request correlation ID
correlation_id_ctx: ContextVar[str] = ContextVar("correlation_id", default="")


class StructuredFormatter(logging.Formatter):
    """
    Custom formatter that outputs structured JSON-like log entries.
    
    Each log entry includes:
    - timestamp (ISO 8601 UTC)
    - level
    - correlation_id (for request tracing)
    - module
    - message
    """

    def format(self, record: logging.LogRecord) -> str:
        correlation_id = correlation_id_ctx.get("")
        timestamp = datetime.now(timezone.utc).isoformat()

        log_entry = (
            f'{{"timestamp": "{timestamp}", '
            f'"level": "{record.levelname}", '
            f'"correlation_id": "{correlation_id}", '
            f'"module": "{record.module}", '
            f'"function": "{record.funcName}", '
            f'"line": {record.lineno}, '
            f'"message": "{self._escape(record.getMessage())}"}}'
        )
        return log_entry

    @staticmethod
    def _escape(message: str) -> str:
        """Escape special characters for JSON safety."""
        return (
            message
            .replace("\\", "\\\\")
            .replace('"', '\\"')
            .replace("\n", "\\n")
            .replace("\r", "\\r")
            .replace("\t", "\\t")
        )


def setup_logging(log_level: str = "INFO") -> None:
    """
    Configure application-wide structured logging.
    
    Args:
        log_level: Logging level string (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    # Get numeric level
    numeric_level = getattr(logging, log_level.upper(), logging.INFO)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(numeric_level)

    # Remove existing handlers to avoid duplicates
    root_logger.handlers.clear()

    # Console handler with structured formatter
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(numeric_level)
    console_handler.setFormatter(StructuredFormatter())
    root_logger.addHandler(console_handler)

    # Suppress noisy third-party loggers
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)


def get_logger(name: str) -> logging.Logger:
    """
    Get a named logger instance.
    
    Args:
        name: Logger name (typically __name__ of the calling module)
    
    Returns:
        Configured Logger instance
    """
    return logging.getLogger(name)


def generate_correlation_id() -> str:
    """Generate a unique correlation ID for request tracing."""
    return str(uuid.uuid4())
