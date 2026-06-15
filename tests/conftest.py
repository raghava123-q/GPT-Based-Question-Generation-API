"""
Pytest Configuration & Shared Fixtures
========================================
Provides test client, mock services, and sample data
for all test modules.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi.testclient import TestClient

from app.main import app
from app.schemas.question_schema import DomainEnum, DifficultyEnum
from app.services.question_generator_service import QuestionGeneratorService


# ── Test Client ──────────────────────────────────────────────────

@pytest.fixture
def client():
    """FastAPI test client for integration tests."""
    with TestClient(app) as c:
        yield c


# ── Sample Request Data ─────────────────────────────────────────

@pytest.fixture
def valid_request():
    """Valid question generation request body."""
    return {"domain": "Java", "difficulty": "Medium"}


@pytest.fixture
def valid_request_easy():
    """Valid request with Easy difficulty."""
    return {"domain": "Python", "difficulty": "Easy"}


@pytest.fixture
def valid_request_hard():
    """Valid request with Hard difficulty."""
    return {"domain": "System Design", "difficulty": "Hard"}


@pytest.fixture
def valid_request_no_difficulty():
    """Valid request without difficulty (should default to Medium)."""
    return {"domain": "JavaScript"}


# ── Invalid Request Data ────────────────────────────────────────

@pytest.fixture
def empty_request():
    """Empty request body."""
    return {}


@pytest.fixture
def missing_domain_request():
    """Request with missing domain."""
    return {"difficulty": "Medium"}


@pytest.fixture
def unsupported_domain_request():
    """Request with unsupported domain."""
    return {"domain": "Rust", "difficulty": "Medium"}


@pytest.fixture
def invalid_difficulty_request():
    """Request with invalid difficulty."""
    return {"domain": "Java", "difficulty": "Expert"}


# ── Mock Gemini Responses ───────────────────────────────────────

@pytest.fixture
def mock_gemini_response():
    """Mock a successful Gemini API response."""
    mock_response = MagicMock()
    mock_response.text = "Explain the difference between JDK, JRE, and JVM."
    return mock_response


@pytest.fixture
def mock_empty_gemini_response():
    """Mock an empty Gemini API response."""
    mock_response = MagicMock()
    mock_response.text = ""
    return mock_response


@pytest.fixture
def mock_none_gemini_response():
    """Mock a None Gemini API response."""
    mock_response = MagicMock()
    mock_response.text = None
    return mock_response


# ── Service Fixtures ────────────────────────────────────────────

@pytest.fixture
def mock_service():
    """Mock QuestionGeneratorService for route testing."""
    service = MagicMock(spec=QuestionGeneratorService)
    service.generate_question = AsyncMock()
    return service


# ── All Domains Fixture ─────────────────────────────────────────

@pytest.fixture(params=[d.value for d in DomainEnum])
def each_domain(request):
    """Parametrized fixture yielding each supported domain."""
    return request.param


@pytest.fixture(params=[d.value for d in DifficultyEnum])
def each_difficulty(request):
    """Parametrized fixture yielding each supported difficulty."""
    return request.param
