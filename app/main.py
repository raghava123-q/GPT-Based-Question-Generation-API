"""
FastAPI Application Entry Point
================================
Configures and assembles the Question Generation API application:
- CORS middleware
- Rate limiting middleware
- Exception handlers
- Router registration
- Health check endpoint
- Startup/shutdown lifecycle events
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.api.question_routes import router as question_router, limiter
from app.core.config import get_settings
from app.core.exceptions import (
    QuestionAPIException,
    question_api_exception_handler,
    generic_exception_handler,
)
from app.core.logging import setup_logging, get_logger

settings = get_settings()


# ── Lifecycle Events ─────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown lifecycle."""
    # Startup
    setup_logging(settings.LOG_LEVEL)
    logger = get_logger(__name__)
    logger.info("=" * 60)
    logger.info("%s v%s starting up", settings.APP_NAME, settings.APP_VERSION)
    logger.info("Gemini configured: %s", settings.is_gemini_configured)
    logger.info("Rate limit: %s", settings.RATE_LIMIT)
    logger.info("=" * 60)

    yield

    # Shutdown
    logger.info("%s shutting down.", settings.APP_NAME)


# ── Application Factory ─────────────────────────────────────────

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)


# ── Middleware ───────────────────────────────────────────────────

# CORS — allow all origins for development; restrict in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate Limiter State
app.state.limiter = limiter


# ── Request Size Limit Middleware ────────────────────────────────

MAX_REQUEST_SIZE = 1_048_576  # 1 MB


@app.middleware("http")
async def limit_request_size(request: Request, call_next):
    """Reject requests exceeding the maximum body size."""
    content_length = request.headers.get("content-length")
    if content_length and int(content_length) > MAX_REQUEST_SIZE:
        return JSONResponse(
            status_code=413,
            content={
                "success": False,
                "error": "Request body too large. Maximum size is 1 MB.",
                "error_code": "REQUEST_TOO_LARGE"
            }
        )
    return await call_next(request)


# ── Exception Handlers ──────────────────────────────────────────

app.add_exception_handler(QuestionAPIException, question_api_exception_handler)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_exception_handler(Exception, generic_exception_handler)


# ── Routers ──────────────────────────────────────────────────────

app.include_router(question_router)


# ── Health Check ─────────────────────────────────────────────────

@app.get(
    "/health",
    tags=["Health"],
    summary="Health Check",
    description="Returns the health status of the service.",
)
async def health_check():
    """Service health check endpoint."""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "gemini_configured": settings.is_gemini_configured,
    }


# ── Root ─────────────────────────────────────────────────────────

@app.get(
    "/",
    tags=["Root"],
    summary="API Root",
    include_in_schema=False,
)
async def root():
    """API root — provides basic service information."""
    return {
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "health": "/health",
    }
