"""
Pydantic Schemas for Question Generation API
=============================================
Defines request/response models with full validation,
field descriptions, and OpenAPI examples.
"""

from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


# ── Enums ────────────────────────────────────────────────────────

class DomainEnum(str, Enum):
    """
    Supported interview question domains.
    
    Each domain represents a technical area for which
    the AI can generate interview questions.
    """
    JAVA = "Java"
    PYTHON = "Python"
    JAVASCRIPT = "JavaScript"
    REACT = "React"
    NODEJS = "Node.js"
    SPRING_BOOT = "Spring Boot"
    DATABASE = "Database"
    SQL = "SQL"
    MACHINE_LEARNING = "Machine Learning"
    DEEP_LEARNING = "Deep Learning"
    DEVOPS = "DevOps"
    SYSTEM_DESIGN = "System Design"
    OPERATING_SYSTEMS = "Operating Systems"
    COMPUTER_NETWORKS = "Computer Networks"
    DATA_STRUCTURES = "Data Structures"
    ALGORITHMS = "Algorithms"


class DifficultyEnum(str, Enum):
    """Difficulty levels for generated questions."""
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"


# ── Lookup Maps (case-insensitive) ──────────────────────────────

DOMAIN_LOOKUP: dict[str, DomainEnum] = {
    member.value.lower(): member for member in DomainEnum
}

DIFFICULTY_LOOKUP: dict[str, DifficultyEnum] = {
    member.value.lower(): member for member in DifficultyEnum
}


# ── Request Schema ──────────────────────────────────────────────

class QuestionRequest(BaseModel):
    """
    Request body for generating an interview question.
    
    The `domain` field is required and must be one of the 16 supported domains.
    The `difficulty` field is optional and defaults to Medium.
    """

    domain: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Technical domain for the interview question",
        examples=["Java", "Python", "System Design"]
    )
    difficulty: Optional[str] = Field(
        default="Medium",
        max_length=20,
        description="Difficulty level of the question",
        examples=["Easy", "Medium", "Hard"]
    )

    @field_validator("domain")
    @classmethod
    def validate_domain_not_blank(cls, v: str) -> str:
        """Ensure domain is not blank or whitespace-only."""
        stripped = v.strip()
        if not stripped:
            raise ValueError("Domain cannot be empty or whitespace")
        return stripped

    @field_validator("difficulty")
    @classmethod
    def validate_difficulty_not_blank(cls, v: Optional[str]) -> Optional[str]:
        """Ensure difficulty is not blank if provided."""
        if v is not None:
            stripped = v.strip()
            if not stripped:
                return "Medium"
            return stripped
        return "Medium"

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "domain": "Java",
                    "difficulty": "Medium"
                },
                {
                    "domain": "Python",
                    "difficulty": "Hard"
                },
                {
                    "domain": "System Design"
                }
            ]
        }
    }


# ── Response Schema ─────────────────────────────────────────────

class QuestionResponse(BaseModel):
    """
    Successful response containing a generated interview question.
    
    Returned by POST /api/v1/questions/generate on success.
    """

    success: bool = Field(
        default=True,
        description="Indicates whether the request was successful"
    )
    question: str = Field(
        ...,
        description="The generated interview question"
    )
    domain: str = Field(
        ...,
        description="The domain the question belongs to"
    )
    difficulty: str = Field(
        ...,
        description="The difficulty level of the question"
    )
    source: str = Field(
        default="fallback",
        description="Source of the question: 'gemini' or 'fallback'"
    )
    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp of when the question was generated"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "success": True,
                    "question": "Explain JVM architecture and the role of each component.",
                    "domain": "Java",
                    "difficulty": "Medium",
                    "source": "gemini",
                    "generated_at": "2026-01-01T12:00:00Z"
                }
            ]
        }
    }


# ── Error Response Schema ───────────────────────────────────────

class ErrorResponse(BaseModel):
    """
    Error response returned on validation or service failures.
    """

    success: bool = Field(
        default=False,
        description="Always false for error responses"
    )
    error: str = Field(
        ...,
        description="Human-readable error message"
    )
    error_code: str = Field(
        default="UNKNOWN_ERROR",
        description="Machine-readable error code for programmatic handling"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "success": False,
                    "error": "Unsupported domain: 'Rust'",
                    "error_code": "INVALID_DOMAIN"
                }
            ]
        }
    }


# ── Fallback Response Schema ────────────────────────────────────

class FallbackResponse(BaseModel):
    """Response containing all fallback questions for a domain+difficulty."""

    success: bool = Field(default=True)
    domain: str = Field(..., description="The domain")
    difficulty: str = Field(..., description="The difficulty level")
    questions: list[str] = Field(..., description="List of fallback questions")
    count: int = Field(..., description="Number of questions returned")


# ── Domains List Response ────────────────────────────────────────

class DomainsResponse(BaseModel):
    """Response containing all supported domains and difficulties."""

    domains: list[str] = Field(..., description="List of supported domains")
    difficulties: list[str] = Field(..., description="List of supported difficulties")
