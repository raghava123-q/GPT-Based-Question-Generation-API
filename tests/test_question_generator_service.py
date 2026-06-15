"""
Question Generator Service Unit Tests
=======================================
Tests for GeminiQuestionProvider and QuestionGeneratorService
including mock Gemini responses, retry logic, timeout handling,
and fallback behavior.
"""

import asyncio
import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from app.schemas.question_schema import DomainEnum, DifficultyEnum, QuestionResponse
from app.services.question_generator_service import (
    GeminiQuestionProvider,
    QuestionGeneratorService,
    FALLBACK_QUESTIONS,
)
from app.core.exceptions import AIServiceError, AITimeoutError, EmptyResponseError


# ══════════════════════════════════════════════════════════════════
# Fallback Questions Tests
# ══════════════════════════════════════════════════════════════════

class TestFallbackQuestions:
    """Tests for the curated fallback question templates."""

    def test_all_domains_have_fallback_questions(self):
        """Every domain should have fallback questions."""
        for domain in DomainEnum:
            assert domain in FALLBACK_QUESTIONS, f"No fallback for {domain.value}"

    def test_all_difficulties_have_fallback_questions(self):
        """Every domain × difficulty should have at least one fallback."""
        for domain in DomainEnum:
            for difficulty in DifficultyEnum:
                questions = FALLBACK_QUESTIONS[domain][difficulty]
                assert len(questions) >= 1, (
                    f"No fallback for {domain.value}/{difficulty.value}"
                )

    def test_fallback_questions_are_non_empty_strings(self):
        """All fallback questions should be non-empty strings."""
        for domain in DomainEnum:
            for difficulty in DifficultyEnum:
                for q in FALLBACK_QUESTIONS[domain][difficulty]:
                    assert isinstance(q, str)
                    assert len(q.strip()) > 10


# ══════════════════════════════════════════════════════════════════
# GeminiQuestionProvider Tests
# ══════════════════════════════════════════════════════════════════

class TestGeminiQuestionProvider:
    """Tests for the Gemini API provider."""

    def test_provider_without_key_is_unavailable(self):
        """Provider should be unavailable when no API key is set."""
        with patch("app.services.question_generator_service.get_settings") as mock_settings:
            mock_settings.return_value.is_gemini_configured = False
            mock_settings.return_value.GEMINI_API_KEY = ""
            provider = GeminiQuestionProvider()
            assert not provider.is_available

    def test_parse_response_valid(self):
        """Should correctly parse a valid response."""
        mock_response = MagicMock()
        mock_response.text = "What is the JVM?"
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == "What is the JVM?"

    def test_parse_response_strips_whitespace(self):
        """Should strip leading/trailing whitespace."""
        mock_response = MagicMock()
        mock_response.text = "  What is the JVM?  \n"
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == "What is the JVM?"

    def test_parse_response_strips_quotes(self):
        """Should remove surrounding quotes."""
        mock_response = MagicMock()
        mock_response.text = '"What is the JVM?"'
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == "What is the JVM?"

    def test_parse_response_removes_numbering(self):
        """Should remove '1. ' prefix from response."""
        mock_response = MagicMock()
        mock_response.text = "1. What is the JVM?"
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == "What is the JVM?"

    def test_parse_response_removes_q_prefix(self):
        """Should remove 'Q: ' prefix."""
        mock_response = MagicMock()
        mock_response.text = "Q: What is the JVM?"
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == "What is the JVM?"

    def test_parse_response_empty(self):
        """Should return empty string for empty response."""
        mock_response = MagicMock()
        mock_response.text = ""
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == ""

    def test_parse_response_none_text(self):
        """Should handle None text gracefully."""
        mock_response = MagicMock()
        mock_response.text = None
        result = GeminiQuestionProvider._parse_response(mock_response)
        assert result == ""

    def test_parse_response_none_response(self):
        """Should handle None response object."""
        result = GeminiQuestionProvider._parse_response(None)
        assert result == ""


# ══════════════════════════════════════════════════════════════════
# QuestionGeneratorService Tests
# ══════════════════════════════════════════════════════════════════

class TestQuestionGeneratorService:
    """Tests for the main question generation orchestrator."""

    @pytest.mark.asyncio
    async def test_generates_question_with_fallback_when_no_api_key(self):
        """Should use fallback when Gemini is not configured."""
        with patch("app.services.question_generator_service.get_settings") as mock_settings:
            mock_settings.return_value.is_gemini_configured = False
            mock_settings.return_value.GEMINI_API_KEY = ""
            mock_settings.return_value.GEMINI_MODEL = "gemini-2.0-flash"
            mock_settings.return_value.API_TIMEOUT_SECONDS = 10
            mock_settings.return_value.MAX_RETRIES = 3
            mock_settings.return_value.RETRY_BASE_DELAY = 0.01

            service = QuestionGeneratorService()
            response = await service.generate_question(
                DomainEnum.JAVA, DifficultyEnum.MEDIUM
            )

            assert isinstance(response, QuestionResponse)
            assert response.success is True
            assert response.domain == "Java"
            assert response.difficulty == "Medium"
            assert len(response.question) > 0

    @pytest.mark.asyncio
    async def test_generates_question_for_all_domains_via_fallback(self):
        """Should produce a fallback question for every domain."""
        with patch("app.services.question_generator_service.get_settings") as mock_settings:
            mock_settings.return_value.is_gemini_configured = False
            mock_settings.return_value.GEMINI_API_KEY = ""
            mock_settings.return_value.GEMINI_MODEL = "gemini-2.0-flash"
            mock_settings.return_value.API_TIMEOUT_SECONDS = 10
            mock_settings.return_value.MAX_RETRIES = 3
            mock_settings.return_value.RETRY_BASE_DELAY = 0.01

            service = QuestionGeneratorService()

            for domain in DomainEnum:
                for difficulty in DifficultyEnum:
                    response = await service.generate_question(domain, difficulty)
                    assert response.success is True
                    assert response.domain == domain.value
                    assert response.difficulty == difficulty.value
                    assert len(response.question) > 0

    @pytest.mark.asyncio
    async def test_fallback_on_ai_failure(self):
        """Should fall back to template when AI provider raises an error."""
        with patch("app.services.question_generator_service.get_settings") as mock_settings:
            mock_settings.return_value.is_gemini_configured = True
            mock_settings.return_value.GEMINI_API_KEY = "test-key"
            mock_settings.return_value.GEMINI_MODEL = "gemini-2.0-flash"
            mock_settings.return_value.API_TIMEOUT_SECONDS = 1
            mock_settings.return_value.MAX_RETRIES = 1
            mock_settings.return_value.RETRY_BASE_DELAY = 0.01

            service = QuestionGeneratorService()
            # Force the provider to raise an error
            service.provider.generate_question = AsyncMock(
                side_effect=AIServiceError("Test failure")
            )

            response = await service.generate_question(
                DomainEnum.PYTHON, DifficultyEnum.EASY
            )

            assert response.success is True
            assert response.domain == "Python"
            assert len(response.question) > 0

    @pytest.mark.asyncio
    async def test_response_has_timestamp(self):
        """Response should include a generated_at timestamp."""
        with patch("app.services.question_generator_service.get_settings") as mock_settings:
            mock_settings.return_value.is_gemini_configured = False
            mock_settings.return_value.GEMINI_API_KEY = ""
            mock_settings.return_value.GEMINI_MODEL = "gemini-2.0-flash"
            mock_settings.return_value.API_TIMEOUT_SECONDS = 10
            mock_settings.return_value.MAX_RETRIES = 3
            mock_settings.return_value.RETRY_BASE_DELAY = 0.01

            service = QuestionGeneratorService()
            response = await service.generate_question(
                DomainEnum.JAVA, DifficultyEnum.EASY
            )

            assert response.generated_at is not None

    @pytest.mark.asyncio
    async def test_successful_ai_generation(self):
        """Should use AI-generated question when provider succeeds."""
        with patch("app.services.question_generator_service.get_settings") as mock_settings:
            mock_settings.return_value.is_gemini_configured = True
            mock_settings.return_value.GEMINI_API_KEY = "test-key"
            mock_settings.return_value.GEMINI_MODEL = "gemini-2.0-flash"
            mock_settings.return_value.API_TIMEOUT_SECONDS = 10
            mock_settings.return_value.MAX_RETRIES = 3
            mock_settings.return_value.RETRY_BASE_DELAY = 0.01

            service = QuestionGeneratorService()
            expected_question = "Explain the JVM architecture in detail."
            service.provider.generate_question = AsyncMock(return_value=expected_question)

            response = await service.generate_question(
                DomainEnum.JAVA, DifficultyEnum.MEDIUM
            )

            assert response.success is True
            assert response.question == expected_question
