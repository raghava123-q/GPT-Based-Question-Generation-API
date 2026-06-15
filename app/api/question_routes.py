"""
Question Generation API Routes
================================
Defines endpoints for question generation, fallback retrieval,
and domain listing.
"""

from fastapi import APIRouter, Request, Query
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.core.config import get_settings
from app.core.logging import get_logger, generate_correlation_id, correlation_id_ctx
from app.schemas.question_schema import (
    QuestionRequest,
    QuestionResponse,
    ErrorResponse,
    FallbackResponse,
    DomainsResponse,
    DomainEnum,
    DifficultyEnum,
)
from app.services.question_generator_service import QuestionGeneratorService
from app.validators.domain_validator import (
    validate_domain,
    validate_difficulty,
    get_supported_domains,
    get_supported_difficulties,
)

logger = get_logger(__name__)
settings = get_settings()

# ── Rate Limiter ─────────────────────────────────────────────────
limiter = Limiter(key_func=get_remote_address)

# ── Router ───────────────────────────────────────────────────────
router = APIRouter(
    prefix="/api/v1/questions",
    tags=["Question Generation"],
    responses={
        400: {"model": ErrorResponse, "description": "Validation Error"},
        429: {"model": ErrorResponse, "description": "Rate Limit Exceeded"},
        503: {"model": ErrorResponse, "description": "AI Service Unavailable"},
    },
)

# ── Service Instance ─────────────────────────────────────────────
_service: QuestionGeneratorService | None = None


def get_service() -> QuestionGeneratorService:
    """Lazy singleton for the question generator service."""
    global _service
    if _service is None:
        _service = QuestionGeneratorService()
    return _service


# ── POST /generate ───────────────────────────────────────────────

@router.post(
    "/generate",
    response_model=QuestionResponse,
    summary="Generate Interview Question",
    description=(
        "Generate an AI-powered technical interview question for the specified domain "
        "and difficulty level. Uses Google Gemini for generation with curated fallback questions."
    ),
    responses={
        200: {
            "description": "Successfully generated question",
            "model": QuestionResponse,
        },
    },
)
@limiter.limit(settings.RATE_LIMIT)
async def generate_question(
    request: Request,
    body: QuestionRequest,
) -> QuestionResponse:
    """
    Generate an interview question based on domain and difficulty.
    
    - **domain**: Technical domain (e.g., Java, Python, System Design)
    - **difficulty**: Question difficulty (Easy, Medium, Hard). Defaults to Medium.
    
    Returns a unique interview question appropriate for the specified
    domain and difficulty level.
    """
    # Set correlation ID for request tracing
    cid = generate_correlation_id()
    correlation_id_ctx.set(cid)

    logger.info(
        "Question generation request — domain=%s, difficulty=%s",
        body.domain, body.difficulty
    )

    # Validate and normalize inputs
    validated_domain = validate_domain(body.domain)
    validated_difficulty = validate_difficulty(body.difficulty)

    # Generate question via service
    service = get_service()
    response = await service.generate_question(validated_domain, validated_difficulty)

    logger.info(
        "Question generated successfully — domain=%s, difficulty=%s",
        validated_domain.value, validated_difficulty.value
    )

    return response


# ── GET /fallback ────────────────────────────────────────────────

@router.get(
    "/fallback",
    response_model=FallbackResponse,
    summary="Get Fallback Questions",
    description="Returns all curated fallback questions for a given domain and difficulty.",
)
async def get_fallback_questions(
    domain: str = Query(..., description="Technical domain"),
    difficulty: str = Query(default="Medium", description="Difficulty level"),
) -> FallbackResponse:
    """Get all fallback questions for the specified domain and difficulty."""
    validated_domain = validate_domain(domain)
    validated_difficulty = validate_difficulty(difficulty)

    service = get_service()
    questions = service.get_all_fallback_questions(validated_domain, validated_difficulty)

    return FallbackResponse(
        success=True,
        domain=validated_domain.value,
        difficulty=validated_difficulty.value,
        questions=questions,
        count=len(questions),
    )


# ── GET /domains ─────────────────────────────────────────────────

@router.get(
    "/domains",
    response_model=DomainsResponse,
    summary="List Supported Domains",
    description="Returns all supported domains and difficulty levels.",
)
async def list_domains() -> DomainsResponse:
    """Return all supported domains and difficulty levels."""
    return DomainsResponse(
        domains=get_supported_domains(),
        difficulties=get_supported_difficulties(),
    )

