"""
Custom Exception Classes
========================
Defines domain-specific exceptions for the Question Generation API.
Each exception maps to a specific HTTP status code and error response.
"""

from fastapi import Request
from fastapi.responses import JSONResponse


# ── Base Exception ───────────────────────────────────────────────

class QuestionAPIException(Exception):
    """Base exception for all Question Generation API errors."""

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        error_code: str = "INTERNAL_ERROR"
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(self.message)


# ── Validation Exceptions ───────────────────────────────────────

class InvalidDomainError(QuestionAPIException):
    """Raised when an unsupported or invalid domain is provided."""

    def __init__(self, domain: str):
        super().__init__(
            message=f"Unsupported domain: '{domain}'. Please provide a valid domain.",
            status_code=400,
            error_code="INVALID_DOMAIN"
        )


class InvalidDifficultyError(QuestionAPIException):
    """Raised when an invalid difficulty level is provided."""

    def __init__(self, difficulty: str):
        super().__init__(
            message=f"Invalid difficulty: '{difficulty}'. Must be one of: Easy, Medium, Hard.",
            status_code=400,
            error_code="INVALID_DIFFICULTY"
        )


# ── AI Service Exceptions ───────────────────────────────────────

class AIServiceError(QuestionAPIException):
    """Raised when the AI service encounters a general error."""

    def __init__(self, message: str = "AI service encountered an error."):
        super().__init__(
            message=message,
            status_code=503,
            error_code="AI_SERVICE_ERROR"
        )


class AITimeoutError(QuestionAPIException):
    """Raised when the AI service request times out."""

    def __init__(self):
        super().__init__(
            message="AI service request timed out. Please try again.",
            status_code=504,
            error_code="AI_TIMEOUT"
        )


class EmptyResponseError(QuestionAPIException):
    """Raised when the AI returns an empty or unparseable response."""

    def __init__(self):
        super().__init__(
            message="AI service returned an empty response. Using fallback.",
            status_code=503,
            error_code="EMPTY_AI_RESPONSE"
        )


class RateLimitExceededError(QuestionAPIException):
    """Raised when the client exceeds the rate limit."""

    def __init__(self):
        super().__init__(
            message="Rate limit exceeded. Please slow down your requests.",
            status_code=429,
            error_code="RATE_LIMIT_EXCEEDED"
        )


# ── Global Exception Handlers ───────────────────────────────────

async def question_api_exception_handler(
    request: Request,
    exc: QuestionAPIException
) -> JSONResponse:
    """
    Global handler for all QuestionAPIException subclasses.
    Returns a consistent JSON error response.
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.message,
            "error_code": exc.error_code
        }
    )


async def generic_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    """
    Catch-all handler for unhandled exceptions.
    Prevents internal details from leaking to clients.
    """
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "An unexpected internal error occurred.",
            "error_code": "INTERNAL_ERROR"
        }
    )
